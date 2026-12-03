from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_current_user
from app.models.user import User

from app.services.diagnostic_assessment_service import (
    start_diagnostic_assessment,
    submit_diagnostic_assessment,
)


router = APIRouter(
    prefix="/diagnostic-assessment",
    tags=["Diagnostic Assessment"],
)


class DiagnosticSubmission(BaseModel):
    answers: dict[str, str | None]


@router.post("/course/{course_id}/start")
def start_assessment(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return start_diagnostic_assessment(
            db=db,
            user_id=current_user.id,
            course_id=course_id,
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


@router.post("/{assessment_id}/submit")
def submit_assessment(
    assessment_id: str,
    submission: DiagnosticSubmission,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return submit_diagnostic_assessment(
            db=db,
            user_id=current_user.id,
            assessment_id=assessment_id,
            answers=submission.answers,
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
