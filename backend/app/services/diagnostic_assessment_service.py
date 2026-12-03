from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.course import Course
from app.models.topic import Topic
from app.models.topic_mastery import TopicMastery
from app.models.diagnostic_assessment import DiagnosticAssessment

from assessment.scoring.initial_assessment import (
    generate_initial_assessment,
    evaluate_initial_assessment,
)


def start_diagnostic_assessment(
    db: Session,
    user_id: int,
    course_id: int
):
    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise LookupError("Course not found")

    assessment = generate_initial_assessment(
        course.course_code
    )

    record = DiagnosticAssessment(
        assessment_id=assessment["assessment_id"],
        user_id=user_id,
        course_id=course_id,
        assessment_data=assessment,
        status="pending",
    )

    try:
        db.add(record)
        db.commit()
        db.refresh(record)
    except Exception:
        db.rollback()
        raise

    return {
        "assessment_id": record.assessment_id,
        "course_id": course_id,
        "course_name": assessment["course_name"],
        "total_questions": assessment["total_questions"],
        "difficulty_distribution": assessment["difficulty_distribution"],
        "topic_ids": assessment["topic_ids"],
        "questions": assessment["questions"],
        "status": record.status,
    }


def update_topic_mastery_from_diagnostic(
    db,
    user_id,
    course_id,
    topic_results
):
    assessed_at = datetime.now(timezone.utc)

    for source_topic_id, result in topic_results.items():
        topic = db.query(Topic).filter(
            Topic.course_id == course_id,
            Topic.source_topic_id == source_topic_id
        ).first()

        if not topic:
            raise LookupError(
                f"Topic not found: {source_topic_id}"
            )

        score = float(result["score_pct"])

        mastery = db.query(TopicMastery).filter(
            TopicMastery.user_id == user_id,
            TopicMastery.topic_id == topic.id
        ).first()

        if mastery:
            # Preserve the highest diagnostic score.
            previous_diagnostic = mastery.diagnostic_score

            if previous_diagnostic is None:
                mastery.diagnostic_score = score
            else:
                mastery.diagnostic_score = max(
                    float(previous_diagnostic),
                    score
                )

            # Recalculate quiz average independently.
            quiz_attempts = int(mastery.quizzes_attempted or 0)
            quiz_score_sum = float(mastery.quiz_score_sum or 0.0)

            if quiz_attempts > 0:
                quiz_average = quiz_score_sum / quiz_attempts
                combined_score = (
                    float(mastery.diagnostic_score) + quiz_average
                ) / 2
            else:
                combined_score = float(mastery.diagnostic_score)

            mastery.mastery_score = round(combined_score, 2)
            mastery.last_assessed_at = assessed_at

        else:
            mastery = TopicMastery(
                user_id=user_id,
                topic_id=topic.id,
                mastery_score=round(score, 2),
                diagnostic_score=score,
                quiz_score_sum=0.0,
                quizzes_attempted=0,
                last_assessed_at=assessed_at
            )
            db.add(mastery)


def submit_diagnostic_assessment(
    db: Session,
    user_id: int,
    assessment_id: str,
    answers: dict
):
    record = db.query(DiagnosticAssessment).filter(
        DiagnosticAssessment.assessment_id == assessment_id,
        DiagnosticAssessment.user_id == user_id,
    ).first()

    if not record:
        raise LookupError("Assessment not found")

    if record.status == "submitted":
        raise ValueError(
            "This assessment has already been submitted"
        )

    course = db.query(Course).filter(
        Course.id == record.course_id
    ).first()

    if not course:
        raise LookupError("Course not found")

    result = evaluate_initial_assessment(
        learner_id=str(user_id),
        course_id=course.course_code,
        answers=answers,
        assessment=record.assessment_data,
    )

    try:
        # Update topic mastery from the diagnostic result.
        update_topic_mastery_from_diagnostic(
            db=db,
            user_id=user_id,
            course_id=record.course_id,
            topic_results=result["topic_results"],
        )

        # Save the complete assessment result.
        record.answers = answers
        record.result = result
        record.status = "submitted"
        record.submitted_at = datetime.now(timezone.utc)

        db.commit()
        db.refresh(record)

    except Exception:
        db.rollback()
        raise

    return result
