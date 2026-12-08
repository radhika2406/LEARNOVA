from sqlalchemy import UniqueConstraint
from datetime import datetime, timezone
from sqlalchemy import (
    DateTime, ForeignKey, Integer, JSON, String
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class ExamAttempt(Base):
    __tablename__ = "exam_attempts"
    __table_args__ = (
        UniqueConstraint('user_id', 'course_id', 'stage', 'attempt_number', name='uq_exam_attempts_user_course_stage_number'),
    )

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )

    exam_id: Mapped[str] = mapped_column(
        String(64), unique=True, nullable=False, index=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False, index=True
    )

    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"), nullable=False, index=True
    )

    stage: Mapped[str] = mapped_column(
        String(30), nullable=False, index=True
    )

    attempt_number: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    exam_data: Mapped[dict] = mapped_column(
        JSON, nullable=False
    )

    answers: Mapped[dict | None] = mapped_column(
        JSON, nullable=True
    )

    result: Mapped[dict | None] = mapped_column(
        JSON, nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(20), default="pending", nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    submitted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )