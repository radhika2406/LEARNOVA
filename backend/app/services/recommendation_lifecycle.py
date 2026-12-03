"""Shared lifecycle handling for generated recommendations."""

from sqlalchemy.orm import Session

from app.models.recommendation import Recommendation


ACTIVE_RECOMMENDATION_STATUSES = ("pending", "accepted")


def get_canonical_active_recommendation(
    db: Session,
    *,
    user_id: int,
    course_id: int,
    topic_id: int,
    recommendation_type: str,
) -> Recommendation | None:
    """Reuse one active record and retire redundant active records.

    Accepted recommendations take precedence over pending records.
    Creation time and ID provide deterministic tie-breaking.

    The caller owns the transaction and commit.
    Historical records are never deleted or reactivated here.
    """

    # Include earlier changes even when Session.autoflush is disabled.
    db.flush()

    active = (
        db.query(Recommendation)
        .filter(
            Recommendation.user_id == user_id,
            Recommendation.course_id == course_id,
            Recommendation.topic_id == topic_id,
            Recommendation.recommendation_type == recommendation_type,
            Recommendation.status.in_(ACTIVE_RECOMMENDATION_STATUSES),
        )
        .all()
    )

    if not active:
        return None

    active.sort(
        key=lambda recommendation: (
            0 if recommendation.status == "accepted" else 1,
            recommendation.created_at,
            recommendation.id,
        )
    )

    canonical = active[0]

    for duplicate in active[1:]:
        duplicate.status = "superseded"

    db.flush()

    return canonical
