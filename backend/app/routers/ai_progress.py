from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_current_user
from app.models.user import User

from app.services.ai_progress_service import (
    get_ai_progress_report,
)


router = APIRouter(
    prefix="/ai-progress",
    tags=["AI Progress Tracking"]
)


@router.get("/course/{course_id}")
def get_course_progress(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return get_ai_progress_report(
            db=db,
            user_id=current_user.id,
            course_id=course_id
        )

    except LookupError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
