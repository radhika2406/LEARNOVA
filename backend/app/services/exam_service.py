from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy.orm import Session

from app.models.course import Course
from app.models.topic import Topic
from app.models.topic_mastery import TopicMastery
from app.models.exam_attempt import ExamAttempt

from assessment.scoring.exam_manager import (
    generate_stage_exam,
    record_exam_attempt,
    STAGE_METADATA,
)


def get_completed_topic_ids(
    db: Session,
    user_id: int,
    course_id: int
):
    """Return AI topic IDs with mastery of at least 80%."""

    rows = (
        db.query(Topic, TopicMastery)
        .join(
            TopicMastery,
            TopicMastery.topic_id == Topic.id
        )
        .filter(
            Topic.course_id == course_id,
            TopicMastery.user_id == user_id,
            TopicMastery.mastery_score >= 80
        )
        .all()
    )

    return [
        topic.source_topic_id
        for topic, mastery in rows
        if topic.source_topic_id
    ]


def get_exam_history(db: Session, user_id: int, course_id: int):
    records = db.query(ExamAttempt).filter(ExamAttempt.user_id == user_id, ExamAttempt.course_id == course_id, ExamAttempt.status == 'submitted').order_by(ExamAttempt.submitted_at.asc()).all()
    history = []
    from app.services.exam_result_validator import is_valid_exam_result
    if not records:
        return []
    course = db.get(Course, course_id)
    if course is None:
        return []
    valid_topic_ids = {row.source_topic_id for row in db.query(Topic).filter(Topic.course_id == course_id).all() if row.source_topic_id}
    for record in records:
        if not is_valid_exam_result(record, course.course_code, valid_topic_ids):
            continue
        result = record.result
        history.append({'stage': record.stage, 'score': result.get('score'), 'completion_status': result.get('completion_status'), 'attempt_number': record.attempt_number, 'course_id': record.exam_data.get('course_id'), 'learner_id': str(record.user_id)})
    return history

def _get_question_id(question):
    return question.get("id") or question.get("question_id")


def _get_public_questions(questions):
    """Remove answer keys and explanations before sending questions."""

    hidden_fields = {
        "correct",
        "correct_answer",
        "answer",
        "explanation",
    }

    public_questions = []

    for question in questions:
        public_questions.append({
            key: value
            for key, value in question.items()
            if key not in hidden_fields
        })

    return public_questions


def start_stage_exam(
    db: Session,
    user_id: int,
    course_id: int,
    stage: str
):
    course = (
        db.query(Course)
        .filter(Course.id == course_id)
        .first()
    )

    if not course:
        raise LookupError("Course not found")

    if stage not in STAGE_METADATA:
        raise ValueError(f"Invalid exam stage: {stage}")

    completed_topic_ids = get_completed_topic_ids(
        db, user_id, course_id
    )

    exam_history = get_exam_history(
        db, user_id, course_id
    )

    previous_attempts = (
        db.query(ExamAttempt)
        .filter(
            ExamAttempt.user_id == user_id,
            ExamAttempt.course_id == course_id,
            ExamAttempt.stage == stage
        )
        .count()
    )

    attempt_number = previous_attempts + 1

    exam = generate_stage_exam(
        course_id=course.course_code,
        stage=stage,
        completed_topic_ids=completed_topic_ids,
        exam_history=exam_history,
        learner_id=str(user_id),
    )

    questions = exam["questions"]

    question_map = {}

    for question in questions:
        question_id = _get_question_id(question)

        if not question_id:
            raise ValueError(
                "A generated exam question is missing its ID."
            )

        question_map[str(question_id)] = question

    if len(question_map) != len(questions):
        raise ValueError(
            "Generated exam contains duplicate question IDs."
        )

    exam_id = uuid4().hex

    record = ExamAttempt(
        exam_id=exam_id,
        user_id=user_id,
        course_id=course_id,
        stage=stage,
        attempt_number=attempt_number,
        exam_data={
            **exam,
            "questions": questions,
        },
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
        "exam_id": record.exam_id,
        "course_id": course_id,
        "course_name": course.course_name
        if hasattr(course, "course_name")
        else course.course_code,
        "exam_title": exam["exam_title"],
        "stage": exam["stage"],
        "difficulty": exam["difficulty"],
        "attempt_number": attempt_number,
        "total_questions": exam["total_questions"],
        "questions": _get_public_questions(questions),
        "status": record.status,
    }


def submit_stage_exam(
    db: Session,
    user_id: int,
    exam_id: str,
    answers: dict
):
    record = (
        db.query(ExamAttempt)
        .filter(
            ExamAttempt.exam_id == exam_id,
            ExamAttempt.user_id == user_id,
        )
        .first()
    )

    if not record:
        raise LookupError("Exam not found")

    if record.status == "submitted":
        raise ValueError("This exam has already been submitted.")

    course = (
        db.query(Course)
        .filter(Course.id == record.course_id)
        .first()
    )

    if not course:
        raise LookupError("Course not found")

    questions = record.exam_data["questions"]

    question_map = {
        str(_get_question_id(question)): question
        for question in questions
    }

    unknown_ids = set(answers) - set(question_map)

    if unknown_ids:
        raise ValueError(
            f"Unknown question IDs: {sorted(unknown_ids)}"
        )

    for question_id, answer in answers.items():
        if answer is not None and answer not in {"a", "b", "c", "d"}:
            raise ValueError(
                f"Invalid answer for question {question_id}. "
                "Use a, b, c, d or null."
            )

    # Include every exam question.
    # Unanswered questions will be evaluated as skipped.
    complete_answers = {
       question_id: answers.get(question_id)
       for question_id in question_map
    }

    result = record_exam_attempt(
       learner_id=str(user_id),
       course_id=course.course_code,
       stage=record.stage,
       answers=complete_answers,
       questions=question_map,
       attempt_number=record.attempt_number,
    )

    record.answers = complete_answers
    record.result = result
    record.status = "submitted"
    record.submitted_at = datetime.now(timezone.utc)

    try:
        db.commit()
        db.refresh(record)
    except Exception:
        db.rollback()
        raise

    return result


def get_my_exam_attempts(
    db: Session,
    user_id: int,
    course_id: int | None = None
):
    query = db.query(ExamAttempt).filter(
        ExamAttempt.user_id == user_id
    )

    if course_id is not None:
        query = query.filter(
            ExamAttempt.course_id == course_id
        )

    return query.order_by(
        ExamAttempt.created_at.desc()
    ).all()