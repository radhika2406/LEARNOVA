import math
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.course import Course
from app.models.course_enrollment import CourseEnrollment
from app.models.targeted_revision_attempt import TargetedRevisionAttempt
from app.models.targeted_revision_answer import TargetedRevisionAnswer
from app.models.topic import Topic

from app.services.ai_learner_analysis_service import get_ai_learner_analysis
from app.services.topic_mastery_service import acquire_mastery_transaction_lock

from app.schemas.targeted_revision import TargetedRevisionResponse
from app.schemas.targeted_revision_attempt import (
    TargetedRevisionStartResponse,
    TargetedRevisionSubmitRequest,
    TargetedRevisionSubmitResponse,
)

from assessment.scoring.targeted_revision import generate_targeted_revision


SNAPSHOT_VERSION = 1

PUBLIC_QUESTION_FIELDS = (
    "question_id",
    "question",
    "option_a",
    "option_b",
    "option_c",
    "option_d",
    "difficulty",
)

PRIVATE_SNAPSHOT_FIELDS = frozenset(
    PUBLIC_QUESTION_FIELDS
    + (
        "snapshot_version",
        "source_topic_id",
        "topic_id",
        "correct",
        "explanation",
    )
)


class RevisionEnrollmentError(PermissionError):
    """The authenticated learner is not enrolled in this course."""


def _require_revision_enrollment(db, user_id, course_id):
    enrollment = (
        db.query(CourseEnrollment.id)
        .filter(
            CourseEnrollment.user_id == user_id,
            CourseEnrollment.course_id == course_id,
        )
        .first()
    )

    if enrollment is None:
        raise RevisionEnrollmentError(
            "Learner is not enrolled in this course."
        )


def _validate_identifier(value):
    if (
        not isinstance(value, str)
        or not value
        or value != value.strip()
        or len(value) > 100
    ):
        raise ValueError("Invalid revision identifier.")

    return value


def _require_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Invalid revision question text.")

    return value


def _normalize_answer_option(value):
    if (
        not isinstance(value, str)
        or len(value) != 1
        or value.lower() not in ("a", "b", "c", "d")
    ):
        raise ValueError("Invalid revision answer option.")

    return value.lower()


def _build_question_snapshot(
    question,
    source_topic_id,
    database_topic_id,
    seen_question_ids,
):
    """Validate one assignment and capture its scoring evidence."""

    if not isinstance(question, dict):
        raise ValueError("Invalid revision question.")

    source_topic_id = _validate_identifier(
        source_topic_id
    )

    if (
        type(database_topic_id) is not int
        or database_topic_id <= 0
    ):
        raise ValueError("Invalid database topic mapping.")

    question_id = _validate_identifier(
        question.get("question_id")
    )

    if question_id in seen_question_ids:
        raise ValueError(
            "Duplicate assigned revision question."
        )

    if question.get("topic_id") != source_topic_id:
        raise ValueError("Revision question topic mismatch.")

    if (
        "topic" in question
        and question["topic"] != source_topic_id
    ):
        raise ValueError("Revision question topic alias mismatch.")

    snapshot = {
        "snapshot_version": SNAPSHOT_VERSION,
        "question_id": question_id,
        "source_topic_id": source_topic_id,
        "topic_id": database_topic_id,
        "question": _require_text(question.get("question")),
        "option_a": _require_text(question.get("option_a")),
        "option_b": _require_text(question.get("option_b")),
        "option_c": _require_text(question.get("option_c")),
        "option_d": _require_text(question.get("option_d")),
        "difficulty": _require_text(question.get("difficulty")),
        "correct": _normalize_answer_option(question.get("correct")),
        "explanation": _require_text(question.get("explanation")),
    }

    if snapshot["difficulty"].strip().lower() not in (
        "easy", "medium", "hard"
    ):
        raise ValueError("Invalid revision question difficulty.")

    seen_question_ids.add(question_id)

    return snapshot


def _public_question(snapshot):
    """Use an explicit allowlist for all pre-submission responses."""

    return {
        field: snapshot[field]
        for field in PUBLIC_QUESTION_FIELDS
    }


def _prepare_targeted_revision(
    db: Session,
    user_id: int,
    course_id: int,
    questions_per_topic: int = 3,
):
    """Generate once and separate public from private evidence."""

    if (
        type(questions_per_topic) is not int
        or questions_per_topic < 1
    ):
        raise ValueError(
            "questions_per_topic must be a positive integer."
        )

    course = (
        db.query(Course)
        .filter(Course.id == course_id)
        .first()
    )

    if course is None:
        raise LookupError("Course not found.")

    _require_revision_enrollment(
        db, user_id, course_id
    )

    analysis = get_ai_learner_analysis(
        db=db,
        user_id=user_id,
        course_id=course_id,
    )

    mastery = analysis.get("planning_mastery", analysis.get("mastery"))

    if not isinstance(mastery, dict):
        raise ValueError(
            "Learner mastery data is unavailable."
        )

    # Preserve the original AI generator input and algorithm.
    revision_analysis = {
        "learner_id": str(user_id),
        "course": course.course_code,
        "mastery": mastery,
    }

    revision_data = generate_targeted_revision(
        analysis=revision_analysis,
        questions_per_topic=questions_per_topic,
    )

    if not isinstance(revision_data, dict):
        raise ValueError("Invalid revision generator result.")

    if (
        revision_data.get("learner_id") != str(user_id)
        or revision_data.get("course_id") != course.course_code
    ):
        raise ValueError("Revision generator scope mismatch.")

    revision_topics = revision_data.get("revision_topics")

    if not isinstance(revision_topics, list):
        raise ValueError("Invalid revision topic assignment.")

    database_topics = {}

    for topic in (
        db.query(Topic)
        .filter(Topic.course_id == course_id)
        .all()
    ):

        source_id = _validate_identifier(
            topic.source_topic_id
        )

        if source_id in database_topics:
            raise ValueError(
                "Ambiguous database topic mapping."
            )

        database_topics[source_id] = topic.id

    seen_question_ids = set()
    seen_topic_ids = set()

    snapshots = []
    safe_revision_topics = []

    for revision_topic in revision_topics:

        if not isinstance(revision_topic, dict):
            raise ValueError("Invalid revision topic.")

        source_id = _validate_identifier(
            revision_topic.get("topic_id")
        )

        if source_id in seen_topic_ids:
            raise ValueError("Duplicate revision topic.")

        if source_id not in database_topics:
            raise ValueError(
                "Database topic mapping not found."
            )

        seen_topic_ids.add(source_id)

        questions = revision_topic.get("questions")

        if (
            not isinstance(questions, list)
            or not questions
            or len(questions) > questions_per_topic
        ):
            raise ValueError(
                "Invalid revision question assignment."
            )

        if (
            type(revision_topic.get("total_questions")) is not int
            or revision_topic["total_questions"] != len(questions)
        ):
            raise ValueError("Revision topic count mismatch.")

        mastery_score = revision_topic.get("mastery_score")

        if (
            type(mastery_score) not in (int, float)
            or not math.isfinite(mastery_score)
            or not 0 <= mastery_score < 60
        ):
            raise ValueError("Invalid revision mastery score.")

        if mastery.get(source_id) != mastery_score:
            raise ValueError("Revision mastery evidence mismatch.")

        difficulty = _require_text(
            revision_topic.get("difficulty")
        )

        if difficulty not in ("easy", "medium", "hard"):
            raise ValueError("Invalid revision topic difficulty.")

        public_questions = []

        for question in questions:

            snapshot = _build_question_snapshot(
                question=question,
                source_topic_id=source_id,
                database_topic_id=database_topics[source_id],
                seen_question_ids=seen_question_ids,
            )

            snapshots.append(snapshot)

            public_questions.append(
                _public_question(snapshot)
            )

        safe_revision_topics.append({
            "topic_id": source_id,
            "mastery_score": mastery_score,
            "difficulty": difficulty,
            "reason": _require_text(revision_topic.get("reason")),
            "total_questions": len(public_questions),
            "questions": public_questions,
        })

    if (
        type(revision_data.get("total_questions")) is not int
        or revision_data["total_questions"] != len(snapshots)
        or type(revision_data.get("total_topics")) is not int
        or revision_data["total_topics"] != len(safe_revision_topics)
        or revision_data.get("revision_required") is not bool(snapshots)
    ):
        raise ValueError("Revision assignment denominator mismatch.")

    public_result = {
        "learner_id": str(user_id),
        "course_id": course.course_code,
        "revision_required": bool(snapshots),
        "total_questions": len(snapshots),
        "total_topics": len(safe_revision_topics),
        "revision_topics": safe_revision_topics,
        "message": _require_text(revision_data.get("message")),
    }

    # Validate the public contract before any attempt is written.
    TargetedRevisionResponse.model_validate(public_result)

    return public_result, snapshots


def get_targeted_revision(
    db: Session,
    user_id: int,
    course_id: int,
    questions_per_topic: int = 3,
) -> dict:
    """Generate a public revision preview without persisting an attempt."""

    public_result, _ = _prepare_targeted_revision(
        db=db,
        user_id=user_id,
        course_id=course_id,
        questions_per_topic=questions_per_topic,
    )

    return public_result


def start_targeted_revision(
    db: Session,
    user_id: int,
    course_id: int,
    questions_per_topic: int = 3,
) -> dict:
    """Persist complete private question snapshots atomically."""

    try:

        acquire_mastery_transaction_lock(
            db, user_id
        )

        public_result, snapshots = _prepare_targeted_revision(
            db=db,
            user_id=user_id,
            course_id=course_id,
            questions_per_topic=questions_per_topic,
        )

        if not snapshots:

            result = {
                "attempt_id": None,
                "course_id": public_result["course_id"],
                "total_questions": 0,
                "revision_topics": [],
                "message": "No targeted revision is currently required.",
            }

            TargetedRevisionStartResponse.model_validate(result)

            db.rollback()

            return result

        attempt = TargetedRevisionAttempt(
            user_id=user_id,
            course_id=course_id,
            question_set=snapshots,
            total_questions=len(snapshots),
            status="in_progress",
        )

        db.add(attempt)

        # Obtain the ID before commit so the complete
        # response can also be validated before commit.
        db.flush()

        result = {
            "attempt_id": attempt.id,
            "course_id": public_result["course_id"],
            "total_questions": len(snapshots),
            "revision_topics": public_result["revision_topics"],
            "message": "Targeted revision session started successfully.",
        }

        TargetedRevisionStartResponse.model_validate(result)

        db.commit()

        return result

    except Exception:

        db.rollback()

        raise



class RevisionAttemptConflict(ValueError):
    """The revision attempt cannot be submitted in its current state."""


def _validate_stored_revision_snapshot(
    question_set,
    total_questions,
    database_topics,
):
    """Validate complete versioned evidence without reloading the question bank."""

    if (
        not isinstance(question_set, list)
        or not question_set
        or type(total_questions) is not int
        or total_questions <= 0
        or len(question_set) != total_questions
    ):
        raise RevisionAttemptConflict(
            "Revision snapshot is incomplete. Start a new revision attempt."
        )

    seen_question_ids = set()
    validated = []

    for item in question_set:

        if (
            not isinstance(item, dict)
            or set(item) != PRIVATE_SNAPSHOT_FIELDS
            or type(item.get("snapshot_version")) is not int
            or item["snapshot_version"] != SNAPSHOT_VERSION
        ):
            raise RevisionAttemptConflict(
                "Revision snapshot is unsupported. Start a new revision attempt."
            )

        try:

            source_id = _validate_identifier(
                item["source_topic_id"]
            )

            database_id = item["topic_id"]

            if (
                type(database_id) is not int
                or database_id <= 0
                or database_topics.get(database_id) != source_id
            ):
                raise ValueError("Invalid stored topic mapping.")

            # Reuse the exact validated snapshot contract.
            # The helper expects the source question topic ID.
            raw_question = dict(item)
            raw_question["topic_id"] = source_id

            rebuilt = _build_question_snapshot(
                question=raw_question,
                source_topic_id=source_id,
                database_topic_id=database_id,
                seen_question_ids=seen_question_ids,
            )

            if rebuilt != item:
                raise ValueError(
                    "Noncanonical stored snapshot values."
                )

        except (ValueError, TypeError, KeyError) as error:

            raise RevisionAttemptConflict(
                "Revision snapshot is invalid. Start a new revision attempt."
            ) from error

        validated.append(rebuilt)

    return validated


def _evaluate_revision_submission(
    snapshots,
    answers,
):
    """Evaluate assigned evidence using the complete question denominator."""

    payload = TargetedRevisionSubmitRequest.model_validate({
        "answers": answers,
    })

    assigned = {
        item["question_id"]: item
        for item in snapshots
    }

    if (
        not snapshots
        or len(assigned) != len(snapshots)
    ):
        raise RevisionAttemptConflict(
            "Invalid stored revision assignment."
        )

    selected = {
        answer.question_id: answer.selected_option
        for answer in payload.answers
    }

    if not set(selected) <= set(assigned):
        raise ValueError(
            "Submission contains an unassigned question."
        )

    answer_rows = []
    topic_results = {}

    total_correct = 0

    for snapshot in snapshots:

        question_id = snapshot["question_id"]
        source_topic_id = snapshot["source_topic_id"]
        topic_id = snapshot["topic_id"]

        option = selected.get(question_id)

        is_correct = (
            option is not None
            and option == snapshot["correct"]
        )

        total_correct += int(is_correct)

        if topic_id not in topic_results:

            topic_results[topic_id] = {
                "source_topic_id": source_topic_id,
                "topic_id": topic_id,
                "score": 0,
                "total_questions": 0,
                "answered_questions": 0,
                "skipped_questions": 0,
                "questions": [],
            }

        topic = topic_results[topic_id]

        topic["total_questions"] += 1
        topic["score"] += int(is_correct)

        if option is None:

            topic["skipped_questions"] += 1

        else:

            topic["answered_questions"] += 1

            # The database selected_option column is non-nullable.
            # Persist only choices actually submitted by the learner.
            answer_rows.append({
                "question_id": question_id,
                "source_topic_id": source_topic_id,
                "topic_id": topic_id,
                "selected_option": option,
                "is_correct": is_correct,
            })

        feedback = _public_question(snapshot)

        feedback.update({
            "source_topic_id": source_topic_id,
            "topic_id": topic_id,
            "selected_option": option,
            "correct_option": snapshot["correct"],
            "is_correct": is_correct,
            "explanation": snapshot["explanation"],
        })

        topic["questions"].append(feedback)

    for topic in topic_results.values():

        topic["percentage"] = round(
            topic["score"] * 100.0
            / topic["total_questions"],
            2,
        )

    result = {
        "score": total_correct,
        "total_questions": len(snapshots),
        "percentage": round(
            total_correct * 100.0 / len(snapshots),
            2,
        ),
        "topic_results": list(
            topic_results.values()
        ),
        "message": "Targeted revision submitted successfully.",
    }

    return result, answer_rows


def submit_targeted_revision(
    db: Session,
    user_id: int,
    attempt_id: int,
    answers: list[dict],
) -> dict:
    """Submit one owned revision attempt in a single transaction."""

    try:

        acquire_mastery_transaction_lock(
            db, user_id
        )

        # Refresh state after obtaining the learner lock.
        # The row lock additionally protects this attempt row.
        attempt = (
            db.query(TargetedRevisionAttempt)
            .filter(
                TargetedRevisionAttempt.id == attempt_id,
                TargetedRevisionAttempt.user_id == user_id,
            )
            .populate_existing()
            .with_for_update()
            .first()
        )

        if attempt is None:
            raise LookupError(
                "Revision attempt not found."
            )

        _require_revision_enrollment(
            db,
            user_id,
            attempt.course_id,
        )

        if (
            attempt.status != "in_progress"
            or attempt.submitted_at is not None
        ):
            raise RevisionAttemptConflict(
                "Revision attempt is no longer available for submission."
            )

        if attempt.score != 0:
            raise RevisionAttemptConflict(
                "Revision attempt contains inconsistent prior scoring."
            )

        existing_answer = (
            db.query(TargetedRevisionAnswer.id)
            .filter(
                TargetedRevisionAnswer.attempt_id == attempt.id
            )
            .first()
        )

        if existing_answer is not None:
            raise RevisionAttemptConflict(
                "Revision attempt already contains submitted answers."
            )

        database_topics = {
            topic.id: topic.source_topic_id
            for topic in (
                db.query(Topic)
                .filter(
                    Topic.course_id == attempt.course_id
                )
                .all()
            )
        }

        snapshots = _validate_stored_revision_snapshot(
            question_set=attempt.question_set,
            total_questions=attempt.total_questions,
            database_topics=database_topics,
        )

        result, answer_rows = _evaluate_revision_submission(
            snapshots,
            answers,
        )

        result["attempt_id"] = attempt.id

        # Validate every response field before persisting.
        response = TargetedRevisionSubmitResponse.model_validate(
            result
        ).model_dump()

        submitted_at = datetime.now(timezone.utc)

        for item in answer_rows:

            db.add(
                TargetedRevisionAnswer(
                    attempt_id=attempt.id,
                    submitted_at=submitted_at,
                    **item,
                )
            )

        attempt.score = result["score"]
        attempt.status = "submitted"
        attempt.submitted_at = submitted_at

        # The original question_set remains untouched.
        # Revision evidence is persisted separately from quiz mastery.
        db.flush()

        db.commit()

        return response

    except Exception:

        db.rollback()

        raise
