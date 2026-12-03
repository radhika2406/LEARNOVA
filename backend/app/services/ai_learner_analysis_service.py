from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.quiz_attempt import QuizAttempt
from app.models.quiz import Quiz
from app.models.topic import Topic
from app.models.course import Course
from app.models.topic_mastery import TopicMastery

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
        .order_by(QuizAttempt.submitted_at.asc())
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

    return analysis
