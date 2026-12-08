from collections import defaultdict
from datetime import datetime, timezone
import math
import logging

from sqlalchemy.orm import Session

from app.models.quiz_attempt import QuizAttempt
from app.models.quiz import Quiz
from app.models.topic import Topic
from app.models.course import Course
from app.models.topic_mastery import TopicMastery
from app.models.targeted_revision_attempt import TargetedRevisionAttempt
from app.models.targeted_revision_answer import TargetedRevisionAnswer
from app.services.topic_mastery_service import acquire_mastery_transaction_lock

from ai_engine.learner_analysis.analysis_pipeline import analyze_learner
from ai_engine.learner_analysis.knowledge_gap import identify_knowledge_gaps


def get_learner_quiz_results(
    db: Session,
    user_id: int,
    course_id: int
):
    """Fetch course quiz history and convert it to the AI input format."""

    course = (
        db.query(Course)
        .filter(Course.id == course_id)
        .first()
    )

    if not course:
        raise LookupError("Course not found")

    attempts = (
        db.query(QuizAttempt, Quiz, Topic)
        .join(Quiz, QuizAttempt.quiz_id == Quiz.id)
        .join(Topic, Quiz.topic_id == Topic.id)
        .filter(
            QuizAttempt.user_id == user_id,
            Topic.course_id == course_id,
            QuizAttempt.submitted_at.isnot(None)
        )
        .order_by(
            QuizAttempt.submitted_at.asc(),
            QuizAttempt.id.asc(),
        )
        .all()
    )

    quiz_results = []
    topic_attempt_counts = defaultdict(int)

    for attempt, quiz, topic in attempts:

        if not topic.source_topic_id:
            continue

        if not attempt.total_questions:
            continue

        topic_attempt_counts[topic.source_topic_id] += 1

        correct = attempt.score
        total = attempt.total_questions
        score_pct = round((correct / total) * 100)

        quiz_results.append({
            "topic": str(topic.source_topic_id),
            "course": course.course_code,
            "score_pct": score_pct,
            "correct": correct,
            "total": total,
            "attempt": topic_attempt_counts[topic.source_topic_id]
        })

    return course, quiz_results


def get_combined_topic_mastery(
    db: Session,
    user_id: int,
    course_id: int
):
    """
    Fetch current database mastery for every topic in the course.

    This includes diagnostic and quiz-derived mastery without
    treating diagnostic assessments as quiz attempts.
    """

    topics = (
        db.query(Topic)
        .filter(Topic.course_id == course_id)
        .order_by(Topic.sequence_number.asc())
        .all()
    )

    mastery = {
        str(topic.source_topic_id): None
        for topic in topics
        if topic.source_topic_id
    }

    mastery_records = (
        db.query(TopicMastery, Topic)
        .join(Topic, TopicMastery.topic_id == Topic.id)
        .filter(
            TopicMastery.user_id == user_id,
            Topic.course_id == course_id
        )
        .all()
    )

    for mastery_record, topic in mastery_records:
        if topic.source_topic_id:
            mastery[str(topic.source_topic_id)] = float(
                mastery_record.mastery_score
            )

    return mastery


def get_ai_learner_analysis(
    db: Session,
    user_id: int,
    course_id: int
):
    """
    Generate AI learner analysis using quiz history
    and combined database topic mastery.
    """

    acquire_mastery_transaction_lock(db, user_id)

    course, quiz_results = get_learner_quiz_results(
        db=db,
        user_id=user_id,
        course_id=course_id
    )

    # Keep quiz analytics independent from diagnostic scores.
    analysis = analyze_learner(
        quiz_results=quiz_results,
        course_id=course.course_code,
        learner_id=str(user_id)
    )

    # Read the actual current mastery stored in the database.
    combined_mastery = get_combined_topic_mastery(
        db=db,
        user_id=user_id,
        course_id=course_id
    )

    # Reuse the existing AI Engine knowledge-gap classifier.
    knowledge_gaps = identify_knowledge_gaps(combined_mastery)

    # Preserve quiz performance while returning combined mastery.
    analysis["mastery"] = combined_mastery
    analysis.update(knowledge_gaps)

    planning = get_revision_adjusted_planning_mastery(
        db=db,
        user_id=user_id,
        course_id=course_id,
    )

    planning_mastery = dict(combined_mastery)

    for topic_id, score in planning["planning_by_topic"].items():

        source_id = planning["topic_map"][topic_id]

        planning_mastery[source_id] = score

    analysis["planning_mastery"] = planning_mastery

    analysis["planning_knowledge_gaps"] = (
        identify_knowledge_gaps(planning_mastery)
    )

    analysis["revision_evidence"] = {
        planning["topic_map"][topic_id]: evidence
        for topic_id, evidence
        in planning["revision_evidence"].items()
    }

    return analysis



# Revision performance is independent planning evidence.
# It must never modify authoritative diagnostic/quiz mastery.
REVISION_PLANNING_WEIGHT = 0.5


def _evidence_timestamp(value):
    """Accept only timezone-aware assessment timestamps."""

    if (
        not isinstance(value, datetime)
        or value.tzinfo is None
        or value.utcoffset() is None
    ):
        return None

    return value.astimezone(timezone.utc)


def _validated_revision_topic_scores(
    attempt,
    answer_rows,
    database_topics,
    *,
    user_id,
    course_id,
    validate_snapshot,
):
    """Reconstruct scores from immutable assignments and actual choices."""

    if (
        attempt.user_id != user_id
        or attempt.course_id != course_id
        or attempt.status != "submitted"
    ):
        return None

    submitted_at = _evidence_timestamp(
        attempt.submitted_at
    )

    started_at = _evidence_timestamp(
        attempt.started_at
    )

    if (
        submitted_at is None
        or started_at is None
        or submitted_at < started_at
    ):
        return None

    if (
        type(attempt.id) is not int
        or attempt.id <= 0
        or type(attempt.score) is not int
        or attempt.score < 0
    ):
        return None

    try:

        snapshots = validate_snapshot(
            question_set=attempt.question_set,
            total_questions=attempt.total_questions,
            database_topics=database_topics,
        )

    except (ValueError, TypeError, KeyError):
        return None

    assigned = {
        question["question_id"]: question
        for question in snapshots
    }

    if (
        not assigned
        or len(assigned) != len(snapshots)
    ):
        return None

    selected = {}

    for answer in answer_rows:

        question_id = answer.question_id

        if (
            not isinstance(question_id, str)
            or question_id not in assigned
            or question_id in selected
            or answer.attempt_id != attempt.id
        ):
            return None

        question = assigned[question_id]

        if (
            answer.topic_id != question["topic_id"]
            or answer.source_topic_id
                != question["source_topic_id"]
        ):
            return None

        option = answer.selected_option

        if (
            not isinstance(option, str)
            or option not in ("a", "b", "c", "d")
        ):
            return None

        correct = option == question["correct"]

        if (
            type(answer.is_correct) is not bool
            or answer.is_correct != correct
        ):
            return None

        if (
            _evidence_timestamp(answer.submitted_at)
            != submitted_at
        ):
            return None

        selected[question_id] = option

    results = {}

    for question in snapshots:

        topic_id = question["topic_id"]
        question_id = question["question_id"]

        topic = results.setdefault(
            topic_id,
            {
                "correct": 0,
                "total": 0,
                "answered": 0,
            },
        )

        topic["total"] += 1

        if question_id in selected:

            topic["answered"] += 1

            topic["correct"] += int(
                selected[question_id]
                == question["correct"]
            )

    if (
        sum(item["correct"] for item in results.values())
        != attempt.score
    ):
        return None

    evidence = {}

    for topic_id, values in results.items():

        evidence[topic_id] = {
            "attempt_id": attempt.id,
            "score": round(
                values["correct"] * 100.0
                / values["total"],
                2,
            ),
            "correct": values["correct"],
            "total": values["total"],
            "answered": values["answered"],
            "submitted_at": submitted_at,
        }

    return evidence


def _latest_revision_evidence(
    attempts_with_answers,
    database_topics,
    *,
    user_id,
    course_id,
    validate_snapshot,
):
    """Choose the latest valid submitted revision per topic."""

    latest = {}

    for attempt, answers in attempts_with_answers:

        evidence = _validated_revision_topic_scores(
            attempt,
            answers,
            database_topics,
            user_id=user_id,
            course_id=course_id,
            validate_snapshot=validate_snapshot,
        )

        if evidence is None:

            logging.getLogger(__name__).warning(
                "Ignoring invalid targeted revision evidence."
            )

            continue

        for topic_id, item in evidence.items():

            previous = latest.get(topic_id)

            current_key = (
                item["submitted_at"],
                item["attempt_id"],
            )

            if previous is not None:

                previous_key = (
                    previous["submitted_at"],
                    previous["attempt_id"],
                )

                if current_key <= previous_key:
                    continue

            latest[topic_id] = item

    return latest


def _combine_revision_planning_scores(
    academic_scores,
    assessed_at,
    revision_evidence,
    allowed_topic_ids,
):
    """Blend eligible revision scores without altering academic evidence."""

    planning = {
        topic_id: score
        for topic_id, score in academic_scores.items()
        if topic_id in allowed_topic_ids
    }

    eligible = {}

    for topic_id, evidence in revision_evidence.items():

        if topic_id not in allowed_topic_ids:
            continue

        revision_score = evidence.get("score")

        if (
            type(revision_score) not in (int, float)
            or not math.isfinite(revision_score)
            or not 0 <= revision_score <= 100
        ):
            continue

        revision_time = _evidence_timestamp(
            evidence.get("submitted_at")
        )

        if revision_time is None:
            continue

        academic_score = planning.get(topic_id)

        if academic_score is not None:

            academic_time = _evidence_timestamp(
                assessed_at.get(topic_id)
            )

            # Unknown academic assessment dates are
            # handled conservatively.
            if academic_time is None:
                continue

            # Newer or equally recent academic evidence
            # takes precedence over revision evidence.
            if revision_time <= academic_time:
                continue

            if (
                type(academic_score) not in (int, float)
                or not math.isfinite(academic_score)
                or not 0 <= academic_score <= 100
            ):
                continue

            planning[topic_id] = round(
                academic_score
                * (1.0 - REVISION_PLANNING_WEIGHT)
                + revision_score
                * REVISION_PLANNING_WEIGHT,
                2,
            )

        else:

            planning[topic_id] = float(
                revision_score
            )

        eligible[topic_id] = {
            "attempt_id": evidence["attempt_id"],
            "score": revision_score,
            "correct": evidence["correct"],
            "total": evidence["total"],
            "answered": evidence["answered"],
            "submitted_at": revision_time.isoformat(),
            "academic_mastery": academic_score,
            "planning_score": planning[topic_id],
        }

    return planning, eligible


def get_revision_adjusted_planning_mastery(
    db: Session,
    user_id: int,
    course_id: int,
):
    """
    Read independent, scoped revision evidence.

    The caller owns transaction completion. No academic
    mastery or revision rows are written by this service.
    """

    # Local import avoids the existing learner-analysis
    # dependency in targeted_revision_service.
    from app.services.targeted_revision_service import (
        _validate_stored_revision_snapshot,
    )

    acquire_mastery_transaction_lock(
        db, user_id
    )

    database_topics = {
        topic.id: str(topic.source_topic_id)
        for topic in (
            db.query(Topic)
            .filter(Topic.course_id == course_id)
            .populate_existing()
            .all()
        )
        if topic.source_topic_id
    }

    academic_scores = {}

    assessed_at = {}

    mastery_rows = (
        db.query(TopicMastery)
        .join(
            Topic,
            TopicMastery.topic_id == Topic.id,
        )
        .filter(
            TopicMastery.user_id == user_id,
            Topic.course_id == course_id,
        )
        .populate_existing()
        .all()
    )

    for record in mastery_rows:

        if record.topic_id not in database_topics:
            continue

        academic_scores[record.topic_id] = float(
            record.mastery_score
        )

        assessed_at[record.topic_id] = (
            record.last_assessed_at
        )

    attempts = (
        db.query(TargetedRevisionAttempt)
        .filter(
            TargetedRevisionAttempt.user_id == user_id,
            TargetedRevisionAttempt.course_id == course_id,
            TargetedRevisionAttempt.status == "submitted",
            TargetedRevisionAttempt.submitted_at.isnot(None),
        )
        .populate_existing()
        .all()
    )

    answers_by_attempt = defaultdict(list)

    if attempts:

        attempt_ids = [
            attempt.id
            for attempt in attempts
        ]

        answers = (
            db.query(TargetedRevisionAnswer)
            .filter(
                TargetedRevisionAnswer.attempt_id.in_(
                    attempt_ids
                )
            )
            .populate_existing()
            .all()
        )

        for answer in answers:

            answers_by_attempt[
                answer.attempt_id
            ].append(answer)

    latest = _latest_revision_evidence(
        [
            (
                attempt,
                answers_by_attempt.get(
                    attempt.id, []
                ),
            )
            for attempt in attempts
        ],
        database_topics,
        user_id=user_id,
        course_id=course_id,
        validate_snapshot=_validate_stored_revision_snapshot,
    )

    planning, eligible = (
        _combine_revision_planning_scores(
            academic_scores,
            assessed_at,
            latest,
            set(database_topics),
        )
    )

    return {
        "planning_by_topic": planning,
        "revision_evidence": eligible,
        "topic_map": database_topics,
    }
