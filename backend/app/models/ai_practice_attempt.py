"""Learner-owned adaptive practice attempts."""

from sqlalchemy import (
    Column, Integer, Float, String, ForeignKey,
    JSON, DateTime, CheckConstraint, Index,
    func,
)

from app.db.database import Base


class AIPracticeAttempt(Base):

    __tablename__ = "ai_practice_attempts"

    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'submitted')",
            name="ck_ai_practice_attempt_status",
        ),
        CheckConstraint(
            "total_questions > 0",
            name="ck_ai_practice_attempt_total",
        ),
        CheckConstraint(
            "(status = 'pending' AND "
            "submitted_at IS NULL AND score IS NULL "
            "AND percentage IS NULL "
            "AND answers IS NULL AND result IS NULL) "
            "OR "
            "(status = 'submitted' AND "
            "submitted_at IS NOT NULL AND score IS NOT NULL "
            "AND percentage IS NOT NULL "
            "AND answers IS NOT NULL AND result IS NOT NULL "
            "AND score >= 0 AND score <= total_questions "
            "AND percentage >= 0 AND percentage <= 100)",
            name="ck_ai_practice_attempt_lifecycle",
        ),
        Index(
            "ix_ai_practice_attempt_user_course",
            "user_id", "course_id",
        ),
    )

    id = Column(
        Integer,
        primary_key=True,
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )

    course_id = Column(
        Integer,
        ForeignKey("courses.id", ondelete="CASCADE"),
        nullable=False,
    )

    assignment = Column(
        JSON,
        nullable=False,
    )

    total_questions = Column(
        Integer,
        nullable=False,
    )

    status = Column(
        String(16),
        nullable=False,
        default="pending",
        server_default="pending",
    )

    answers = Column(
        JSON(none_as_null=True),
        nullable=True,
    )

    result = Column(
        JSON(none_as_null=True),
        nullable=True,
    )

    score = Column(
        Integer,
        nullable=True,
    )

    percentage = Column(
        Float,
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    submitted_at = Column(
        DateTime(timezone=True),
        nullable=True,
    )
