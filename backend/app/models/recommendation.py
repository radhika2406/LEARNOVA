from sqlalchemy import Index, CheckConstraint, text
from datetime import datetime, timezone

from sqlalchemy import (
    String,
    Text,
    DateTime,
    ForeignKey,
    Integer,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

    __table_args__ = (
        Index(
            'uq_recommendations_active_ai_scope',
            "user_id",
            "course_id",
            "topic_id",
            unique=True,
            postgresql_where=text("recommendation_type = 'ai_study_plan' AND status IN ('pending', 'accepted')"),
        ),
        CheckConstraint(
            "NOT (recommendation_type = 'ai_study_plan' AND status IN ('pending', 'accepted')) OR (user_id IS NOT NULL AND course_id IS NOT NULL AND topic_id IS NOT NULL)",
            name='ck_recommendations_active_ai_scope',
        ),
    )


    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    course_id: Mapped[int | None] = mapped_column(
        ForeignKey("courses.id"),
        nullable=True
    )

    topic_id: Mapped[int | None] = mapped_column(
        ForeignKey("topics.id"),
        nullable=True
    )

    recommendation_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    reason: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    priority: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )