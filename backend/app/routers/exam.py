from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_current_user
from app.services.exam_service import (
    start_stage_exam,
    submit_stage_exam,
    get_my_exam_attempts,
)

router = APIRouter(
    prefix="/exams",
    tags=["Stage Examinations"],
)


class ExamSubmission(BaseModel):
    answers: dict[str, str | None]


@router.post("/course/{course_id}/{stage}/start")
def start_exam(
    course_id: int,
    stage: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return start_stage_exam(
            db=db,
            user_id=current_user.id,
            course_id=course_id,
            stage=stage,
        )
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.post("/{exam_id}/submit")
def submit_exam(
    exam_id: str,
    submission: ExamSubmission,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return submit_stage_exam(
            db=db,
            user_id=current_user.id,
            exam_id=exam_id,
            answers=submission.answers,
        )
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.get("/me")
def get_exam_history(
    course_id: int | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    records = get_my_exam_attempts(
        db=db,
        user_id=current_user.id,
        course_id=course_id,
    )

    return [
        {
            "exam_id": record.exam_id,
            "course_id": record.course_id,
            "stage": record.stage,
            "attempt_number": record.attempt_number,
            "status": record.status,
            "result": record.result,
            "created_at": record.created_at,
            "submitted_at": record.submitted_at,
        }
        for record in records
    ]