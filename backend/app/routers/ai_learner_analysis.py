from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.services.ai_learner_analysis_service import (
    get_ai_learner_analysis,
)

router = APIRouter(
    prefix="/ai-analysis",
    tags=["AI Learner Analysis"]
)


@router.get("/course/{course_id}")
def get_course_analysis(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return get_ai_learner_analysis(
            db=db,
            user_id=current_user.id,
            course_id=course_id
        )

    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
