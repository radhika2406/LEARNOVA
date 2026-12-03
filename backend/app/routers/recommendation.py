from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from app.db.database import get_db
from app.models.user import User
from app.services.ai_study_plan_service import generate_ai_study_plan
from app.core.security import get_current_user
from app.schemas.recommendation import (
    RecommendationCreate,
    RecommendationResponse,
)
from app.services.recommendation_service import (
    create_recommendation,
    get_user_recommendations,
    get_recommendation_by_id,
    update_recommendation_status,
    RecommendationStatusConflict,
    RecommendationCreationConflict,
)

router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"],
)


class RecommendationStatusUpdate(BaseModel):
    status: str = Field(
        pattern="^(pending|accepted|completed|dismissed)$"
    )


@router.post(
    "/",
    response_model=RecommendationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_new_recommendation(
    recommendation_data: RecommendationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return create_recommendation(
            db,
            current_user.id,
            recommendation_data,
        )
    except RecommendationCreationConflict as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        ) from error


@router.get(
    "/me",
    response_model=list[RecommendationResponse],
)
def list_my_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_user_recommendations(
        db,
        current_user.id,
    )


@router.post("/generate", deprecated=True)
@router.post("/generate-study-plan")
def generate_my_ai_study_plan(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return generate_ai_study_plan(
            db=db,
            user_id=current_user.id,
        )

    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )

@router.get(
    "/{recommendation_id}",
    response_model=RecommendationResponse,
)
def get_my_recommendation(
    recommendation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recommendation = get_recommendation_by_id(
        db,
        recommendation_id,
        current_user.id,
    )

    if not recommendation:
        raise HTTPException(
            status_code=404,
            detail="Recommendation not found",
        )

    return recommendation


@router.patch(
    "/{recommendation_id}/status",
    response_model=RecommendationResponse,
)
def update_my_recommendation_status(
    recommendation_id: int,
    status_data: RecommendationStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recommendation = get_recommendation_by_id(
        db,
        recommendation_id,
        current_user.id,
    )

    if not recommendation:
        raise HTTPException(
            status_code=404,
            detail="Recommendation not found",
        )

    try:
        return update_recommendation_status(
            db,
            recommendation,
            status_data.status,
        )

    except RecommendationStatusConflict as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        ) from error