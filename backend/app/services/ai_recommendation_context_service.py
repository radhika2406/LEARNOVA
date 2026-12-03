from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.exam_attempt import ExamAttempt
from app.models.topic import Topic


def get_exam_topic_performance(db: Session, user_id: int, course_id: int) -> dict[int, dict]:
    """
    Extract topic-level performance from the learner's latest valid
    submitted exam attempt for each stage.

    Returns performance keyed by the backend Topic.id.

    Does not update TopicMastery or modify exam records.
    """
    attempts = db.query(ExamAttempt).filter(ExamAttempt.user_id == user_id, ExamAttempt.course_id == course_id, ExamAttempt.status == 'submitted').order_by(ExamAttempt.submitted_at.desc(), ExamAttempt.id.desc()).all()
    from app.models.course import Course
    from app.services.exam_result_validator import is_valid_exam_result
    if not attempts:
        return {}
    course = db.get(Course, course_id)
    if course is None:
        return {}
    course_topics = db.query(Topic).filter(Topic.course_id == course_id).all()
    topic_map = {topic.source_topic_id: topic.id for topic in course_topics if topic.source_topic_id}
    latest_valid_by_stage = {}
    for attempt in attempts:
        if attempt.stage in latest_valid_by_stage:
            continue
        if not is_valid_exam_result(attempt, course.course_code, set(topic_map)):
            continue
        latest_valid_by_stage[attempt.stage] = attempt
    if not latest_valid_by_stage:
        return {}
    performance = defaultdict(lambda: {'correct': 0, 'total': 0, 'stages': set()})
    for stage, attempt in latest_valid_by_stage.items():
        questions = (attempt.exam_data or {}).get('questions', [])
        details = (attempt.result or {}).get('details', [])
        details_by_id = {str(item.get('question_id')): item for item in details if item.get('question_id') is not None}
        for question in questions:
            if not isinstance(question, dict):
                continue
            question_id = question.get('question_id') or question.get('id')
            source_topic_id = question.get('topic_id') or question.get('topic')
            if not question_id or not source_topic_id:
                continue
            backend_topic_id = topic_map.get(str(source_topic_id))
            if backend_topic_id is None:
                continue
            detail = details_by_id.get(str(question_id))
            if detail is None:
                continue
            is_correct = detail.get('is_correct')
            if not isinstance(is_correct, bool):
                continue
            performance[backend_topic_id]['total'] += 1
            performance[backend_topic_id]['correct'] += int(is_correct)
            performance[backend_topic_id]['stages'].add(stage)
    result = {}
    for topic_id, data in performance.items():
        total = data['total']
        correct = data['correct']
        if total == 0:
            continue
        result[topic_id] = {'correct': correct, 'total': total, 'score': round(correct / total * 100, 2), 'stages': sorted(data['stages'])}
    return result
