from sqlalchemy.orm import Session

from app.models.learner_profile import LearnerProfile
from app.models.course import Course
from app.schemas.learner_profile import (
    LearnerProfileCreate,
    LearnerProfileUpdate,
)


from ai_engine.learner_analysis.profile import validate_profile


class ProfileValidationError(ValueError):
    """Invalid learner profile values."""


def validate_backend_profile(
    *,
    user_id,
    course_code,
    current_level,
    daily_study_minutes,
    learning_goal,
    allow_missing_course=False,
):
    """Adapt backend profile values to the original AI contract."""
    if type(user_id) is not int or user_id <= 0:
        raise ProfileValidationError("Invalid learner identity")

    level = (
        current_level.strip().lower()
        if isinstance(current_level, str)
        else current_level
    )

    goal = (
        learning_goal.strip()
        if isinstance(learning_goal, str)
        else learning_goal
    )

    payload = {
        "learner_id": str(user_id),
        "course": course_code,
        "goal": goal,
        "level": level,
        "daily_minutes": daily_study_minutes,
    }

    errors = validate_profile(payload)

    if course_code is None and allow_missing_course:
        errors = [
            error for error in errors
            if error != "course must be a registered course"
        ]

    if errors:
        raise ProfileValidationError("; ".join(errors))

    if len(goal) < 3:
        raise ProfileValidationError(
            "Learning goal must contain at least 3 characters"
        )

    return payload


def _validate_profile_values(db, user_id, values):
    course_id = values["course_id"]
    course_code = None

    if course_id is not None:
        course = (
            db.query(Course)
            .filter(Course.id == course_id)
            .first()
        )

        if course is None:
            raise LookupError("Course not found")

        course_code = course.course_code

        if not isinstance(course_code, str) or not course_code.strip():
            raise ProfileValidationError("Invalid registered course code")

    return validate_backend_profile(
        user_id=user_id,
        course_code=course_code,
        current_level=values["current_level"],
        daily_study_minutes=values["daily_study_minutes"],
        learning_goal=values["learning_goal"],
        allow_missing_course=True,
    )


def create_learner_profile(
    db: Session,
    user_id: int,
    profile_data: LearnerProfileCreate,
):
    try:
        existing_profile = (
            db.query(LearnerProfile)
            .filter(LearnerProfile.user_id == user_id)
            .first()
        )

        if existing_profile:
            raise ValueError("Learner profile already exists")

        values = profile_data.model_dump()

        validated = _validate_profile_values(
            db, user_id, values
        )

        values["current_level"] = validated["level"]
        values["learning_goal"] = validated["goal"]

        new_profile = LearnerProfile(
            user_id=user_id,
            **values,
        )

        db.add(new_profile)
        db.commit()
    except Exception:
        db.rollback()
        raise

    db.refresh(new_profile)
    return new_profile


def get_learner_profile_by_user(
    db: Session,
    user_id: int,
):
    return (
        db.query(LearnerProfile)
        .filter(LearnerProfile.user_id == user_id)
        .first()
    )


def update_learner_profile(
    db: Session,
    user_id: int,
    profile_data: LearnerProfileUpdate,
):
    try:
        profile = get_learner_profile_by_user(db, user_id)

        if not profile:
            raise LookupError("Learner profile not found")

        update_data = profile_data.model_dump(
            exclude_unset=True
        )

        merged = {
            field: update_data.get(
                field, getattr(profile, field)
            )
            for field in (
                "course_id",
                "current_level",
                "daily_study_minutes",
                "learning_goal",
            )
        }

        validated = _validate_profile_values(
            db, user_id, merged
        )

        if "current_level" in update_data:
            update_data["current_level"] = validated["level"]

        if "learning_goal" in update_data:
            update_data["learning_goal"] = validated["goal"]

        for field, value in update_data.items():
            setattr(profile, field, value)

        db.commit()
    except Exception:
        db.rollback()
        raise

    db.refresh(profile)
    return profile
