from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.core.security import get_current_user

from app.schemas.targeted_revision import TargetedRevisionResponse
from app.schemas.targeted_revision_attempt import (
    TargetedRevisionStartResponse,
    TargetedRevisionSubmitRequest,
    TargetedRevisionSubmitResponse,
)
from app.services.targeted_revision_service import (
    RevisionAttemptConflict,
    submit_targeted_revision,
    RevisionEnrollmentError,
    get_targeted_revision,
    start_targeted_revision,
)

router = APIRouter(
    prefix="/targeted-revision",
    tags=["Targeted Revision"],
)


@router.get(
    "/course/{course_id}",
    response_model=TargetedRevisionResponse,
)
def generate_course_revision(
    course_id: int,
    questions_per_topic: int = Query(default=3, ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return get_targeted_revision(
            db=db,
            user_id=current_user.id,
            course_id=course_id,
            questions_per_topic=questions_per_topic,
        )

    except RevisionEnrollmentError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error),
        )

    except LookupError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    
@router.post(
    "/course/{course_id}/start",
    response_model=TargetedRevisionStartResponse,
)
def start_course_revision(
    course_id: int,
    questions_per_topic: int = Query(default=3, ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return start_targeted_revision(
            db=db,
            user_id=current_user.id,
            course_id=course_id,
            questions_per_topic=questions_per_topic,
        )

    except RevisionEnrollmentError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error),
        )

    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.post(
    "/{attempt_id}/submit",
    response_model=TargetedRevisionSubmitResponse,
)
def submit_revision_attempt(
    attempt_id: int,
    payload: TargetedRevisionSubmitRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:

        return submit_targeted_revision(
            db=db,
            user_id=current_user.id,
            attempt_id=attempt_id,
            answers=[
                answer.model_dump()
                for answer in payload.answers
            ],
        )

    except RevisionEnrollmentError as error:

        raise HTTPException(
            status_code=403,
            detail=str(error),
        )

    except LookupError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error),
        )

    except RevisionAttemptConflict as error:

        raise HTTPException(
            status_code=409,
            detail=str(error),
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )
