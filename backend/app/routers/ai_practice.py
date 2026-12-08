"""Adaptive practice endpoints."""

from fastapi import (
    APIRouter, Depends, HTTPException, Path,
)

from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.database import get_db

from app.schemas.ai_practice import (
    PracticeStartRequest,
    PracticeSubmitRequest,
    PracticeExplainRequest,
)

from app.services import ai_practice_service as service


router = APIRouter(
    prefix="/ai-practice",
    tags=["AI Practice"],
)


def _execute(function, *args, **kwargs):

    try:

        return function(*args, **kwargs)

    except service.PracticeNotFound as error:

        raise HTTPException(
            status_code=404,
            detail=str(error),
        ) from error

    except service.PracticeForbidden as error:

        raise HTTPException(
            status_code=403,
            detail=str(error),
        ) from error

    except service.PracticeConflict as error:

        raise HTTPException(
            status_code=409,
            detail=str(error),
        ) from error

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error


@router.post("/course/{course_id}/start", status_code=201)
def start(
    request: PracticeStartRequest,
    course_id: int = Path(gt=0),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    return _execute(
        service.start_practice,
        db,
        current_user.id,
        course_id,
        request,
    )


@router.get("/{attempt_id}")
def get_attempt(
    attempt_id: int = Path(gt=0),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    return _execute(
        service.get_practice,
        db,
        current_user.id,
        attempt_id,
    )


@router.post("/{attempt_id}/submit")
def submit(
    request: PracticeSubmitRequest,
    attempt_id: int = Path(gt=0),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    return _execute(
        service.submit_practice,
        db,
        current_user.id,
        attempt_id,
        request,
    )


@router.get("/{attempt_id}/review")
def review(
    attempt_id: int = Path(gt=0),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    return _execute(
        service.review_practice,
        db,
        current_user.id,
        attempt_id,
    )


@router.post("/{attempt_id}/explain")
def explain(
    request: PracticeExplainRequest,
    attempt_id: int = Path(gt=0),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    return _execute(
        service.explain_practice_answer,
        db,
        current_user.id,
        attempt_id,
        request.question_id,
    )
