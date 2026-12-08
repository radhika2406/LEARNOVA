from sqlalchemy.orm import Session
from app.services.topic_mastery_service import acquire_mastery_transaction_lock
from app.models.recommendation import Recommendation
from app.schemas.recommendation import RecommendationCreate


class RecommendationCreationConflict(ValueError):
    """A reserved recommendation type cannot be created manually."""
    pass


class RecommendationStatusConflict(ValueError):
    """An existing recommendation cannot enter the requested status."""
    pass


def create_recommendation(
    db: Session,
    user_id: int,
    recommendation_data: RecommendationCreate,
) -> Recommendation:

    # Generated recommendation types are reserved for the engine.
    reserved_types = {
        "quiz_performance",
        "learning_progress",
        "ai_study_plan",
    }
    if recommendation_data.recommendation_type.strip().lower() in reserved_types:
        raise RecommendationCreationConflict(
            "Generated recommendation types cannot be created manually. "
            "Use the AI study-plan generation endpoint."
        )

    new_recommendation = Recommendation(
        user_id=user_id,
        course_id=recommendation_data.course_id,
        topic_id=recommendation_data.topic_id,
        recommendation_type=recommendation_data.recommendation_type,
        title=recommendation_data.title,
        description=recommendation_data.description,
        reason=recommendation_data.reason,
        priority=recommendation_data.priority,
    )

    db.add(new_recommendation)
    db.commit()
    db.refresh(new_recommendation)

    return new_recommendation


def get_user_recommendations(
    db: Session,
    user_id: int,
) -> list[Recommendation]:

    return db.query(Recommendation).filter(
        Recommendation.user_id == user_id
    ).order_by(
        Recommendation.priority.desc(),
        Recommendation.created_at.desc()
    ).all()


def get_recommendation_by_id(
    db: Session,
    recommendation_id: int,
    user_id: int,
) -> Recommendation | None:

    return db.query(Recommendation).filter(
        Recommendation.id == recommendation_id,
        Recommendation.user_id == user_id
    ).first()


def update_recommendation_status(db: Session, recommendation: Recommendation, new_status: str) -> Recommendation:
    try:
        recommendation_id = recommendation.id
        owner_id = recommendation.user_id
        acquire_mastery_transaction_lock(db, owner_id)
        recommendation = db.query(Recommendation).filter(Recommendation.id == recommendation_id, Recommendation.user_id == owner_id).populate_existing().first()
        if recommendation is None:
            raise RecommendationStatusConflict('Recommendation is no longer available.')
        if recommendation.status == 'superseded':
            raise RecommendationStatusConflict('Superseded recommendations cannot be reactivated or updated.')
        if recommendation.recommendation_type.strip().lower() in {'quiz_performance', 'learning_progress'} and new_status in {'pending', 'accepted'}:
            raise RecommendationStatusConflict('Legacy recommendations cannot be activated. Generate an AI study plan instead.')
        if recommendation.recommendation_type == 'ai_study_plan' and new_status in ('pending', 'accepted'):
            competing = db.query(Recommendation.id).filter(Recommendation.user_id == owner_id, Recommendation.course_id == recommendation.course_id, Recommendation.topic_id == recommendation.topic_id, Recommendation.recommendation_type == 'ai_study_plan', Recommendation.id != recommendation.id, Recommendation.status.in_(('pending', 'accepted'))).first()
            if competing is not None:
                raise RecommendationStatusConflict('Another active AI recommendation already exists for this topic.')
        recommendation.status = new_status
        db.commit()
        db.refresh(recommendation)
        return recommendation
    except Exception:
        db.rollback()
        raise
