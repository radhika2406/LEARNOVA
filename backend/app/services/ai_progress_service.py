from sqlalchemy.orm import Session

from app.services.ai_learner_analysis_service import (
    get_learner_quiz_results,
    get_combined_topic_mastery,
)

from ai_engine.learner_analysis.progress_tracking import (
    build_progress_report,
)

from app.services.exam_service import get_exam_history 

def get_ai_progress_report(
    db: Session,
    user_id: int,
    course_id: int
):
    """
    Generate the learner's overall course progress report
    using database quiz history and the existing AI module.
    """

    course, quiz_results = get_learner_quiz_results(
        db=db,
        user_id=user_id,
        course_id=course_id
    )

    # Exam history will be connected when exam-attempt
    # persistence is integrated into the backend.
    exam_history = get_exam_history(
        db=db,
        user_id=user_id,
        course_id=course_id,
    )

    combined_mastery = get_combined_topic_mastery(
        db=db,
        user_id=user_id,
        course_id=course_id,
    )

    progress_report = build_progress_report(
        quiz_results=quiz_results,
        course_id=course.course_code,
        learner_id=str(user_id),
        exam_history=exam_history,
        mastery_override=combined_mastery
    )

    return progress_report
