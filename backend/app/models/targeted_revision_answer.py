from sqlalchemy import UniqueConstraint
from datetime import datetime, timezone

from sqlalchemy import (
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class TargetedRevisionAnswer(Base):
    __tablename__ = "targeted_revision_answers"
    __table_args__ = (
        UniqueConstraint('attempt_id', 'question_id', name='uq_revision_answers_attempt_question'),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    attempt_id: Mapped[int] = mapped_column(
        ForeignKey("targeted_revision_attempts.id"),
        nullable=False,
        index=True
    )

    # CSV question ID, for example: strings_q1
    question_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Original CSV topic ID, for example: strings
    source_topic_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Internal database Topic ID
    topic_id: Mapped[int] = mapped_column(
        ForeignKey("topics.id"),
        nullable=False
    )

    selected_option: Mapped[str] = mapped_column(
        String(1),
        nullable=False
    )

    is_correct: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )

    submitted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
