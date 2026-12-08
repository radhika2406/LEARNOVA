from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models.topic_mastery import TopicMastery


MASTERY_LOCK_NAMESPACE = 1279607117


def acquire_mastery_transaction_lock(
    db: Session,
    user_id: int
) -> None:
    """Serialize mastery writes for one learner until transaction end."""
    if type(user_id) is not int or not 1 <= user_id <= 2147483647:
        raise ValueError("Invalid learner identifier for mastery lock.")

    db.execute(
        text(
            "SELECT pg_advisory_xact_lock("
            "CAST(:namespace AS integer), "
            "CAST(:user_id AS integer))"
        ),
        {
            "namespace": MASTERY_LOCK_NAMESPACE,
            "user_id": user_id,
        },
    )


def update_topic_mastery(db: Session, user_id: int, topic_id: int, quiz_percentage: float, *, commit: bool=True):
    try:
        quiz_percentage = float(quiz_percentage)

        if not 0 <= quiz_percentage <= 100:
            raise ValueError('Quiz percentage must be between 0 and 100.')

        acquire_mastery_transaction_lock(db, user_id)

        mastery = (
            db.query(TopicMastery)
            .filter(
                TopicMastery.user_id == user_id,
                TopicMastery.topic_id == topic_id,
            )
            .populate_existing()
            .first()
        )

        if not mastery:
            mastery = TopicMastery(
                user_id=user_id,
                topic_id=topic_id,
                mastery_score=round(quiz_percentage, 2),
                diagnostic_score=None,
                quiz_score_sum=quiz_percentage,
                quizzes_attempted=1,
                last_assessed_at=datetime.now(timezone.utc),
            )
            db.add(mastery)

        else:
            mastery.quiz_score_sum = float(mastery.quiz_score_sum or 0.0) + quiz_percentage
            mastery.quizzes_attempted += 1

            mastery.last_assessed_at = datetime.now(timezone.utc)

        recalculate_weighted_topic_mastery(db, mastery)

        if commit:
            db.commit()
            db.refresh(mastery)
        else:
            db.flush()

        return mastery

    except Exception:
        if commit:
            db.rollback()
        raise


def get_user_topic_mastery(
    db: Session,
    user_id: int,
    topic_id: int
):
    return db.query(TopicMastery).filter(
        TopicMastery.user_id == user_id,
        TopicMastery.topic_id == topic_id
    ).first()


def get_all_user_masteries(
    db: Session,
    user_id: int
):
    return db.query(TopicMastery).filter(
        TopicMastery.user_id == user_id
    ).all()


def calculate_weighted_academic_mastery(
    quiz_results,
    course_code,
    source_topic_id,
    diagnostic_score=None,
):
    """Combine original weighted quiz mastery and diagnostic evidence."""

    import math
    from ai_engine.learner_analysis import mastery as original_mastery

    if not isinstance(quiz_results, list):
        raise ValueError("Quiz evidence must be a list.")

    if diagnostic_score is not None and (
        type(diagnostic_score) not in (int, float)
        or not math.isfinite(diagnostic_score)
        or not 0 <= diagnostic_score <= 100
    ):
        raise ValueError("Invalid diagnostic score.")

    for index, result in enumerate(quiz_results, 1):
        if not isinstance(result, dict):
            raise ValueError("Invalid quiz evidence record.")

        if (
            result.get("course") != course_code
            or result.get("topic") != source_topic_id
            or type(result.get("attempt")) is not int
            or result["attempt"] != index
        ):
            raise ValueError(
                "Quiz evidence scope or chronology is invalid."
            )

    quiz_mastery = original_mastery.build_mastery(
        quiz_results,
        course_id=course_code,
        strategy="weighted",
    )

    if source_topic_id not in quiz_mastery:
        raise ValueError("Unknown source topic.")

    weighted_score = quiz_mastery[source_topic_id]

    if weighted_score is None:
        if diagnostic_score is None:
            return None

        return round(float(diagnostic_score), 2)

    if diagnostic_score is None:
        return float(weighted_score)

    return round(
        (float(weighted_score) + float(diagnostic_score)) / 2,
        2,
    )


def get_weighted_topic_evidence(db, user_id, topic_id):
    """Recover submitted ordinary quiz evidence for one learner/topic."""

    from app.models.course import Course
    from app.models.topic import Topic
    from app.models.quiz import Quiz
    from app.models.quiz_attempt import QuizAttempt

    topic = (
        db.query(Topic)
        .filter(Topic.id == topic_id)
        .first()
    )

    if topic is None or not topic.source_topic_id:
        raise ValueError("Invalid topic mapping for mastery.")

    course = (
        db.query(Course)
        .filter(Course.id == topic.course_id)
        .first()
    )

    if course is None or not course.course_code:
        raise ValueError("Invalid course mapping for mastery.")

    # Important: the caller may have assigned submitted_at
    # to a newly created attempt in the current transaction.
    db.flush()

    attempts = (
        db.query(QuizAttempt)
        .join(Quiz, QuizAttempt.quiz_id == Quiz.id)
        .filter(
            QuizAttempt.user_id == user_id,
            Quiz.topic_id == topic_id,
            QuizAttempt.submitted_at.isnot(None),
        )
        .order_by(
            QuizAttempt.submitted_at.asc(),
            QuizAttempt.id.asc(),
        )
        .populate_existing()
        .all()
    )

    records = []

    for number, attempt in enumerate(attempts, 1):

        if (
            type(attempt.score) is not int
            or type(attempt.total_questions) is not int
            or attempt.total_questions <= 0
            or not 0 <= attempt.score <= attempt.total_questions
            or attempt.started_at is None
            or attempt.started_at.tzinfo is None
            or attempt.started_at.utcoffset() is None
            or attempt.submitted_at.tzinfo is None
            or attempt.submitted_at.utcoffset() is None
            or attempt.submitted_at < attempt.started_at
        ):
            raise ValueError("Invalid stored quiz mastery evidence.")

        records.append({
            "course": course.course_code,
            "topic": topic.source_topic_id,
            "score_pct": round(
                attempt.score / attempt.total_questions * 100,
                2,
            ),
            "attempt": number,
        })

    return course.course_code, topic.source_topic_id, records


def recalculate_weighted_topic_mastery(db, mastery):
    """Recalculate a mastery row from verified persisted quiz evidence."""

    import math

    course_code, source_topic_id, records = (
        get_weighted_topic_evidence(
            db,
            mastery.user_id,
            mastery.topic_id,
        )
    )

    reconstructed_sum = sum(
        record["score_pct"]
        for record in records
    )

    if (
        mastery.quizzes_attempted != len(records)
        or not math.isclose(
            float(mastery.quiz_score_sum or 0.0),
            reconstructed_sum,
            rel_tol=0,
            abs_tol=0.000001,
        )
    ):
        raise ValueError(
            "Stored mastery counters do not match submitted quiz evidence."
        )

    score = calculate_weighted_academic_mastery(
        records,
        course_code,
        source_topic_id,
        mastery.diagnostic_score,
    )

    if score is None:
        raise ValueError("Academic mastery requires assessment evidence.")

    mastery.mastery_score = score

    return mastery
