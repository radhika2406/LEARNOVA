from sqlalchemy.orm import Session

from app.models.course import Course
from app.services.ai_learner_analysis_service import get_ai_learner_analysis
from app.models.targeted_revision_attempt import TargetedRevisionAttempt
from app.models.topic import Topic

from assessment.scoring.targeted_revision import generate_targeted_revision


def get_targeted_revision(
    db: Session,
    user_id: int,
    course_id: int,
    questions_per_topic: int = 3,
) -> dict:
    """
    Generate targeted revision questions using the learner's
    combined diagnostic and quiz mastery.

    Correct answers and explanations are never sent to the frontend.
    """

    # 1. Find the course using its database ID.
    course = (
        db.query(Course)
        .filter(Course.id == course_id)
        .first()
    )

    if not course:
        raise LookupError("Course not found.")

    # 2. Get the learner's existing analysis and combined mastery.
    analysis = get_ai_learner_analysis(
        db=db,
        user_id=user_id,
        course_id=course_id,
    )

    mastery = analysis.get("mastery")

    if not isinstance(mastery, dict):
        raise ValueError("Learner mastery data is unavailable.")

    # 3. Prepare the input expected by the existing assessment module.
    revision_analysis = {
        "learner_id": str(user_id),
        "course": course.course_code,
        "mastery": mastery,
    }

    # 4. Generate revision questions using the existing module.
    revision_data = generate_targeted_revision(
        analysis=revision_analysis,
        questions_per_topic=questions_per_topic,
    )

    # 5. Remove correct answers and explanations before returning.
    safe_revision_topics = []

    for topic in revision_data.get("revision_topics", []):
        safe_questions = []

        for question in topic.get("questions", []):
            safe_questions.append({
                "question_id": str(question.get("question_id", "")),
                "question": question.get("question", ""),
                "option_a": question.get("option_a", ""),
                "option_b": question.get("option_b", ""),
                "option_c": question.get("option_c", ""),
                "option_d": question.get("option_d", ""),
                "difficulty": question.get("difficulty", ""),
            })

        safe_revision_topics.append({
            "topic_id": str(topic.get("topic_id", "")),
            "mastery_score": topic.get("mastery_score", 0),
            "difficulty": topic.get("difficulty", ""),
            "reason": topic.get("reason", ""),
            "total_questions": len(safe_questions),
            "questions": safe_questions,
        })

    # 6. Return the safe response.
    return {
        "learner_id": str(user_id),
        "course_id": course.course_code,
        "revision_required": bool(safe_revision_topics),
        "total_questions": sum(
            topic["total_questions"]
            for topic in safe_revision_topics
        ),
        "total_topics": len(safe_revision_topics),
        "revision_topics": safe_revision_topics,
        "message": revision_data.get("message", ""),
    }


def start_targeted_revision(
    db: Session,
    user_id: int,
    course_id: int,
    questions_per_topic: int = 3,
) -> dict:

    # Generate revision questions using the existing service.
    revision_data = get_targeted_revision(
        db=db,
        user_id=user_id,
        course_id=course_id,
        questions_per_topic=questions_per_topic,
    )

    # No session is needed if revision is not required.
    if not revision_data["revision_required"]:
        return {
            "attempt_id": None,
            "course_id": revision_data["course_id"],
            "total_questions": 0,
            "revision_topics": [],
            "message": "No targeted revision is currently required.",
        }

    # Store question identifiers and their database topic mappings.
    question_set = []
    response_topics = []

    for revision_topic in revision_data["revision_topics"]:

        source_topic_id = revision_topic["topic_id"]

        topic = (
            db.query(Topic)
            .filter(
                Topic.course_id == course_id,
                Topic.source_topic_id == source_topic_id,
            )
            .first()
        )

        if not topic:
            raise ValueError(
                f"Database topic mapping not found: {source_topic_id}"
            )

        response_questions = []

        for question in revision_topic["questions"]:

            question_id = question["question_id"]

            question_set.append({
                "question_id": question_id,
                "source_topic_id": source_topic_id,
                "topic_id": topic.id,
            })

            response_questions.append(question)

        response_topics.append({
            **revision_topic,
            "questions": response_questions,
        })

    # Create a persistent revision attempt.
    attempt = TargetedRevisionAttempt(
        user_id=user_id,
        course_id=course_id,
        question_set=question_set,
        total_questions=len(question_set),
        status="in_progress",
    )

    try:
        db.add(attempt)
        db.commit()
        db.refresh(attempt)

    except Exception:
        db.rollback()
        raise

    return {
        "attempt_id": attempt.id,
        "course_id": revision_data["course_id"],
        "total_questions": len(question_set),
        "revision_topics": response_topics,
        "message": "Targeted revision session started successfully.",
    }

