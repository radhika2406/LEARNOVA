"""Authenticated adaptive practice lifecycle."""

from datetime import datetime, timezone

from ai_engine.llm import ai_explainer

from app.models.ai_practice_attempt import AIPracticeAttempt

from app.models.course import Course
from app.models.course_enrollment import CourseEnrollment
from app.models.topic import Topic

from app.services.topic_mastery_service import (
    acquire_mastery_transaction_lock,
)

from app.services.ai_learner_analysis_service import (
    get_ai_learner_analysis,
)

from app.services.ai_practice_quiz_engine import (
    build_practice_assignment,
    validate_practice_assignment,
    public_practice_assignment,
    evaluate_practice_assignment,
)


class PracticeNotFound(LookupError):
    pass


class PracticeForbidden(PermissionError):
    pass


class PracticeConflict(RuntimeError):
    pass


def _require_enrollment(db, user_id, course_id):

    exists = (
        db.query(CourseEnrollment.id)
        .filter(
            CourseEnrollment.user_id == user_id,
            CourseEnrollment.course_id == course_id,
        )
        .first()
    )

    if exists is None:

        raise PracticeForbidden(
            "Learner is not enrolled in this course."
        )


def _course(db, course_id):

    course = (
        db.query(Course)
        .filter(Course.id == course_id)
        .populate_existing()
        .first()
    )

    if course is None:

        raise PracticeNotFound(
            "Course not found."
        )

    return course


def _owned_attempt(db, user_id, attempt_id):

    attempt = (
        db.query(AIPracticeAttempt)
        .filter(
            AIPracticeAttempt.id == attempt_id,
            AIPracticeAttempt.user_id == user_id,
        )
        .populate_existing()
        .first()
    )

    if attempt is None:

        raise PracticeNotFound(
            "Practice attempt not found."
        )

    return attempt


def _validate_scope(db, attempt, user_id):

    course = _course(db, attempt.course_id)

    assignment = attempt.assignment

    try:

        validate_practice_assignment(assignment)

    except (ValueError, TypeError, KeyError) as error:

        raise PracticeConflict(
            "Stored practice assignment is invalid."
        ) from error

    if (
        assignment["learner_id"] != str(user_id)
        or assignment["course_id"] != course.course_code
        or assignment["total_questions"]
            != attempt.total_questions
    ):

        raise PracticeConflict(
            "Stored practice assignment scope mismatch."
        )

    return assignment


def _public_attempt(attempt, assignment):

    return {
        "attempt_id": attempt.id,
        "database_course_id": attempt.course_id,
        "status": attempt.status,
        "created_at": attempt.created_at,
        **public_practice_assignment(assignment),
    }


def start_practice(db, user_id, course_id, request):

    try:

        acquire_mastery_transaction_lock(
            db, user_id
        )

        course = _course(db, course_id)

        _require_enrollment(
            db, user_id, course_id
        )

        topic_ids = request.topic_ids

        if len(topic_ids) != len(set(topic_ids)):

            raise ValueError(
                "Duplicate practice topics."
            )

        actual_topics = {
            row.source_topic_id
            for row in db.query(Topic).filter(
                Topic.course_id == course_id
            ).all()
        }

        if not set(topic_ids) <= actual_topics:

            raise ValueError(
                "Topic is outside selected course."
            )

        analysis = get_ai_learner_analysis(
            db=db,
            user_id=user_id,
            course_id=course_id,
        )

        planning = analysis.get("planning_mastery")

        if not isinstance(planning, dict):

            raise PracticeConflict(
                "Learner planning evidence is unavailable."
            )

        assignment = build_practice_assignment(
            learner_id=str(user_id),
            course_id=course.course_code,
            topic_ids=topic_ids,
            planning_mastery={
                topic_id: planning.get(topic_id)
                for topic_id in topic_ids
            },
            questions_per_topic=request.questions_per_topic,
            difficulty=request.difficulty,
        )

        attempt = AIPracticeAttempt(
            user_id=user_id,
            course_id=course_id,
            assignment=assignment,
            total_questions=assignment["total_questions"],
            status="pending",
        )

        db.add(attempt)
        db.flush()
        db.refresh(attempt)

        response = _public_attempt(
            attempt, assignment
        )

        db.commit()

        return response

    except Exception:

        db.rollback()
        raise


def get_practice(db, user_id, attempt_id):

    attempt = _owned_attempt(
        db, user_id, attempt_id
    )

    _require_enrollment(
        db, user_id, attempt.course_id
    )

    assignment = _validate_scope(
        db, attempt, user_id
    )

    return _public_attempt(
        attempt, assignment
    )


def submit_practice(db, user_id, attempt_id, request):

    try:

        acquire_mastery_transaction_lock(
            db, user_id
        )

        attempt = _owned_attempt(
            db, user_id, attempt_id
        )

        _require_enrollment(
            db, user_id, attempt.course_id
        )

        if attempt.status != "pending":

            raise PracticeConflict(
                "Practice attempt has already been submitted."
            )

        if (
            attempt.answers is not None
            or attempt.result is not None
            or attempt.submitted_at is not None
            or attempt.score is not None
            or attempt.percentage is not None
        ):

            raise PracticeConflict(
                "Invalid pending practice state."
            )

        assignment = _validate_scope(
            db, attempt, user_id
        )

        answers = {}

        for answer in request.answers:

            if answer.question_id in answers:

                raise ValueError(
                    "Duplicate practice answer."
                )

            answers[answer.question_id] = (
                answer.selected_option.lower()
            )

        result = evaluate_practice_assignment(
            assignment,
            answers,
        )

        attempt.answers = answers
        attempt.result = result
        attempt.score = result["score"]
        attempt.percentage = result["percentage"]
        attempt.status = "submitted"

        attempt.submitted_at = datetime.now(
            timezone.utc
        )

        db.flush()

        response = {
            "attempt_id": attempt.id,
            "database_course_id": attempt.course_id,
            "status": attempt.status,
            "submitted_at": attempt.submitted_at,
            **result,
        }

        db.commit()

        return response

    except Exception:

        db.rollback()
        raise


def review_practice(db, user_id, attempt_id):

    attempt = _owned_attempt(
        db, user_id, attempt_id
    )

    _require_enrollment(
        db, user_id, attempt.course_id
    )

    if attempt.status != "submitted":

        raise PracticeConflict(
            "Submit the practice attempt before review."
        )

    assignment = _validate_scope(
        db, attempt, user_id
    )

    try:

        expected = evaluate_practice_assignment(
            assignment,
            attempt.answers,
        )

    except (ValueError, TypeError, KeyError) as error:

        raise PracticeConflict(
            "Stored practice result is invalid."
        ) from error

    if (
        attempt.result != expected
        or attempt.score != expected["score"]
        or attempt.percentage != expected["percentage"]
        or attempt.submitted_at is None
    ):

        raise PracticeConflict(
            "Stored practice result is inconsistent."
        )

    return {
        "attempt_id": attempt.id,
        "database_course_id": attempt.course_id,
        "status": attempt.status,
        "submitted_at": attempt.submitted_at,
        **expected,
    }


def explain_practice_answer(
    db,
    user_id,
    attempt_id,
    question_id,
):
    """Explain one incorrect answer from an owned submitted attempt."""

    # Reuse the established review boundary. This verifies ownership,
    # enrollment, submitted status, snapshot scope and stored score.

    reviewed = review_practice(
        db,
        user_id,
        attempt_id,
    )

    matches = [
        item
        for item in reviewed["review"]
        if item["question_id"] == question_id
    ]

    if len(matches) != 1:

        raise PracticeNotFound(
            "Question not found in this practice attempt."
        )

    item = matches[0]

    if item["is_correct"] is not False:

        raise ValueError(
            "AI explanations are available for incorrect answers only."
        )

    selected = item["selected_option"]
    correct = item["correct_option"]

    if (
        selected not in ("a", "b", "c", "d")
        or correct not in ("a", "b", "c", "d")
        or selected == correct
    ):

        raise PracticeConflict(
            "Stored practice answer is inconsistent."
        )

    # Use trusted snapshot text rather than accepting question
    # content, answer keys or explanations from the client.

    question_text = item["question"]

    selected_text = (
        f"{selected.upper()}. "
        f"{item['option_' + selected]}"
    )

    correct_text = (
        f"{correct.upper()}. "
        f"{item['option_' + correct]}"
    )

    key_concept = item["explanation"]

    if not all(
        isinstance(value, str) and bool(value.strip())
        for value in (
            question_text,
            item["option_" + selected],
            item["option_" + correct],
            key_concept,
        )
    ):

        raise PracticeConflict(
            "Stored practice explanation data is invalid."
        )

    # All required information has been copied from the review.
    # End the read transaction before waiting for an external provider.
    # This endpoint performs no application data writes.

    db.rollback()

    explanation = ai_explainer.explain_wrong_answer(
        question=question_text,
        chosen_answer=selected_text,
        correct_answer=correct_text,
        explanation=key_concept,
    )

    if (
        not isinstance(explanation, str)
        or not explanation.strip()
    ):

        raise PracticeConflict(
            "AI explanation is unavailable."
        )

    return {
        "attempt_id": attempt_id,
        "question_id": question_id,
        "explanation": explanation.strip(),
    }
