from pathlib import Path
import sys

from sqlalchemy.orm import Session
from app.services.topic_mastery_service import acquire_mastery_transaction_lock

# Make the repository root importable when the backend is
# launched from the backend directory.
PROJECT_ROOT = Path(__file__).resolve().parents[3]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from ai_engine.recommendation.plan_adapter import (
    from_backend_format,
    to_frontend_format,
)

from app.services.ai_recommendation_context_service import (
    get_exam_topic_performance,
)

from app.services.ai_learner_analysis_service import (
    get_revision_adjusted_planning_mastery,
)

from ai_engine.recommendation.study_planner import build_plan

from ai_engine.recommendation.adaptive_learning import adapt_plan
from ai_engine.recommendation.adapter import normalize_analysis

from app.models.learner_analysis_snapshot import LearnerAnalysisSnapshot

from app.models.course import Course
from app.models.course_enrollment import CourseEnrollment
from app.models.topic import Topic
from app.models.recommendation import Recommendation
from app.services.recommendation_lifecycle import (
    ACTIVE_RECOMMENDATION_STATUSES,
    get_canonical_active_recommendation,
)

from app.services.learner_profile_service import (
    get_learner_profile_by_user,
)


def _is_valid_analysis_snapshot(
    payload,
    *,
    user_id,
    course_code,
    allowed_topic_ids,
):
    """Validate stored analysis before using it for adaptation."""

    if not isinstance(payload, dict):
        return False

    # Historical snapshots must identify their owner explicitly.
    learner_id = payload.get("learner_id")

    if not isinstance(learner_id, str):
        return False

    if learner_id != str(user_id):
        return False

    stored_course = payload.get("course")

    if not isinstance(stored_course, str):
        return False

    if stored_course.strip().lower() != course_code.strip().lower():
        return False

    daily_minutes = payload.get("daily_minutes")

    if type(daily_minutes) is not int:
        return False

    if not 1 <= daily_minutes <= 1440:
        return False

    topics = payload.get("topics")

    if not isinstance(topics, dict):
        return False

    # The backend writes canonical snapshots using the topics field.
    # Reject alternate mastery containers that could override it.
    if "topic_mastery" in payload or "mastery" in payload:
        return False

    for topic_id, topic_data in topics.items():
        if not isinstance(topic_id, str):
            return False

        if topic_id not in allowed_topic_ids:
            return False

        if not isinstance(topic_data, dict):
            return False

        if "score" not in topic_data:
            return False

        score = topic_data["score"]

        if score is not None:
            if type(score) not in (int, float):
                return False

            # This range check also rejects NaN and infinities.
            if not 0 <= score <= 100:
                return False

    # Reuse the original engine's validation for remaining fields.
    try:
        normalized = normalize_analysis(payload)
    except (TypeError, ValueError, OverflowError):
        return False

    if normalized.learner_id != str(user_id):
        return False

    if normalized.course is None:
        return False

    if normalized.course.lower() != course_code.strip().lower():
        return False

    if normalized.daily_minutes != daily_minutes:
        return False

    if set(normalized.topic_scores) != set(topics):
        return False

    if not set(normalized.topic_scores).issubset(allowed_topic_ids):
        return False

    return True


from app.services.learner_profile_service import validate_backend_profile


def generate_ai_study_plan(db: Session, user_id: int) -> dict:
    """
    Generate and persist a personalized AI study plan.

    The original AI planner is the sole recommendation generator.
    """
    try:
        acquire_mastery_transaction_lock(db, user_id)
        profile = get_learner_profile_by_user(db, user_id)
        if not profile:
            raise LookupError('Learner profile not found.')
        if not profile.course_id:
            raise ValueError('Please select a course in your learning profile first.')
        course = db.query(Course).filter(Course.id == profile.course_id).first()
        if not course:
            raise LookupError('Selected course not found.')
        enrollment = db.query(CourseEnrollment.id).filter(CourseEnrollment.user_id == user_id, CourseEnrollment.course_id == course.id).first()
        if enrollment is None:
            raise ValueError('You must be enrolled in the selected course before generating an AI study plan.')
        validated_profile = validate_backend_profile(
            user_id=user_id,
            course_code=course.course_code,
            current_level=profile.current_level,
            daily_study_minutes=profile.daily_study_minutes,
            learning_goal=profile.learning_goal,
        )
        course_topics = db.query(Topic).filter(Topic.course_id == course.id).order_by(Topic.sequence_number).all()
        if not course_topics:
            raise ValueError('No topics found for the selected course.')
        backend_to_ai_map = {}
        ai_to_backend_map = {}
        for topic in course_topics:
            if not topic.source_topic_id:
                raise ValueError(f"Topic '{topic.title}' has no source_topic_id.")
            source_id = topic.source_topic_id.strip()
            if source_id in ai_to_backend_map:
                raise ValueError(f'Duplicate AI topic ID found: {source_id}')
            backend_to_ai_map[topic.id] = source_id
            ai_to_backend_map[source_id] = topic.id
        planning_evidence = get_revision_adjusted_planning_mastery(
            db=db,
            user_id=user_id,
            course_id=course.id,
        )
        mastery_by_topic = {
            topic_id: score
            for topic_id, score
            in planning_evidence["planning_by_topic"].items()
            if topic_id in backend_to_ai_map
        }
        exam_performance = get_exam_topic_performance(db=db, user_id=user_id, course_id=course.id)
        for topic_id, exam_data in exam_performance.items():
            exam_score = exam_data['score']
            if topic_id in mastery_by_topic:
                mastery_by_topic[topic_id] = min(mastery_by_topic[topic_id], exam_score)
            else:
                mastery_by_topic[topic_id] = exam_score
        mastery_data = [{'topic_id': topic_id, 'mastery_score': score} for topic_id, score in mastery_by_topic.items()]
        normalized_level = validated_profile['level']
        learner_data = {'user_id': user_id, 'daily_study_minutes': profile.daily_study_minutes, 'course': course.course_code, 'learning_goal': validated_profile['goal'], 'learning_target': profile.learning_target, 'current_level': normalized_level, 'interest_topics': profile.interest_topics, 'interests': profile.interests}
        analysis = from_backend_format(learner_profile=learner_data, topic_masteries=mastery_data, backend_topic_id_map=backend_to_ai_map)
        print('DEBUG profile.current_level:', repr(profile.current_level))
        print('DEBUG normalized_level:', repr(normalized_level))
        print('DEBUG adapter analysis level:', repr(analysis.get('level')))
        allowed_topic_ids = set(ai_to_backend_map)
        if not _is_valid_analysis_snapshot(analysis, user_id=user_id, course_code=course.course_code, allowed_topic_ids=allowed_topic_ids):
            raise ValueError('Current learner analysis is invalid.')
        previous_snapshot = None
        snapshot_history = db.query(LearnerAnalysisSnapshot).filter(LearnerAnalysisSnapshot.user_id == user_id, LearnerAnalysisSnapshot.course_id == course.id).order_by(LearnerAnalysisSnapshot.created_at.desc(), LearnerAnalysisSnapshot.id.desc())
        for candidate in snapshot_history:
            if _is_valid_analysis_snapshot(candidate.analysis_data, user_id=user_id, course_code=course.course_code, allowed_topic_ids=allowed_topic_ids):
                previous_snapshot = candidate
                break
        if previous_snapshot is not None:
            adaptive_result = adapt_plan(previous_analysis=previous_snapshot.analysis_data, new_analysis=analysis)
            plan = adaptive_result['plan']
            adaptive_changes = adaptive_result.get('changes', [])
        else:
            plan = build_plan(analysis)
            adaptive_changes = []
        recommendation_cards = to_frontend_format(plan=plan, course_id=course.id, topic_id_map=ai_to_backend_map)
        for card in recommendation_cards:
            topic_id = card['topic_id']
            exam_data = exam_performance.get(topic_id)
            if exam_data:
                exam_reason = f" Stage exam performance: {exam_data['score']:.1f}% ({exam_data['correct']}/{exam_data['total']} correct answers). Revision is prioritized based on this exam performance."
                card['reason'] = (card.get('reason') or '') + exam_reason
        saved_recommendations = []
        new_plan_topic_ids = {card['topic_id'] for card in recommendation_cards}
        if len(new_plan_topic_ids) != len(recommendation_cards):
            raise ValueError('AI study plan contains duplicate recommendation topics.')
        legacy_recommendations = db.query(Recommendation).filter(Recommendation.user_id == user_id, Recommendation.recommendation_type.in_(('quiz_performance', 'learning_progress')), Recommendation.status.in_(ACTIVE_RECOMMENDATION_STATUSES)).populate_existing().all()
        for legacy_recommendation in legacy_recommendations:
            legacy_recommendation.status = 'superseded'
        old_active_recommendations = db.query(Recommendation).filter(Recommendation.user_id == user_id, Recommendation.course_id == course.id, Recommendation.recommendation_type == 'ai_study_plan', Recommendation.status.in_(ACTIVE_RECOMMENDATION_STATUSES)).populate_existing().all()
        for old_recommendation in old_active_recommendations:
            if old_recommendation.topic_id not in new_plan_topic_ids:
                old_recommendation.status = 'superseded'
        db.flush()
        for card in recommendation_cards:
            existing = get_canonical_active_recommendation(db, user_id=user_id, course_id=course.id, topic_id=card['topic_id'], recommendation_type='ai_study_plan')
            if existing:
                existing.title = card['title']
                existing.description = card['description']
                existing.reason = card['reason']
                existing.priority = card['priority']
                saved_recommendations.append(existing)
                continue
            recommendation = Recommendation(user_id=user_id, course_id=course.id, topic_id=card['topic_id'], recommendation_type='ai_study_plan', title=card['title'], description=card['description'], reason=card['reason'], priority=card['priority'], status='pending')
            db.add(recommendation)
            saved_recommendations.append(recommendation)
        db.add(LearnerAnalysisSnapshot(user_id=user_id, course_id=course.id, analysis_data=analysis))
        db.commit()
        for recommendation in saved_recommendations:
            db.refresh(recommendation)
        return {'message': 'AI study plan generated successfully.', 'course_id': course.id, 'course_code': course.course_code, 'daily_minutes': plan['daily_minutes'], 'total_minutes': plan['total_minutes'], 'reason': plan['reason'], 'generated_count': len(saved_recommendations), 'recommendations': saved_recommendations, 'adaptive_changes': adaptive_changes}
    except Exception:
        db.rollback()
        raise
