from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.course import Course
from app.models.topic import Topic
from app.models.topic_mastery import TopicMastery
from app.services.topic_mastery_service import (
    acquire_mastery_transaction_lock,
    recalculate_weighted_topic_mastery,
)
from app.models.diagnostic_assessment import DiagnosticAssessment

from ai_engine.learner_analysis.diagnostic_workflow import (
    start_diagnostic_assessment as start_ai_diagnostic,
    submit_diagnostic_assessment as submit_ai_diagnostic,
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

    assessment = start_ai_diagnostic(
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
    acquire_mastery_transaction_lock(db, user_id)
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

        import math

        raw_score = result["score_pct"]

        if (
            type(raw_score) not in (int, float)
            or not math.isfinite(raw_score)
            or not 0 <= raw_score <= 100
        ):
            raise ValueError("Invalid diagnostic mastery evidence.")

        score = float(raw_score)

        mastery = db.query(TopicMastery).filter(
            TopicMastery.user_id == user_id,
            TopicMastery.topic_id == topic.id
        ).populate_existing().first()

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

        recalculate_weighted_topic_mastery(db, mastery)


def submit_diagnostic_assessment(
    db: Session,
    user_id: int,
    assessment_id: str,
    answers: dict
):
    try:
        acquire_mastery_transaction_lock(db, user_id)
        record = db.query(DiagnosticAssessment).filter(
            DiagnosticAssessment.assessment_id == assessment_id,
            DiagnosticAssessment.user_id == user_id,
        ).populate_existing().first()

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

        workflow_result = submit_ai_diagnostic(
            learner_id=str(user_id),
            course_id=course.course_code,
            answers=answers,
            assessment=record.assessment_data,
        )

        # Preserve the existing flat assessment response
        # while adding the original diagnostic report.
        result = {
            **workflow_result["assessment_result"],
            "diagnostic_report": workflow_result["diagnostic_report"],
        }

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


        return result
    except Exception:
        db.rollback()
        raise
