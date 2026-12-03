"""separate diagnostic and quiz mastery scores

Revision ID: 876eb4c895e4
Revises: 28d63354c53d
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "876eb4c895e4"
down_revision: Union[str, Sequence[str], None] = "28d63354c53d"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add separate fields without deleting existing mastery data.
    op.add_column(
        "topic_mastery",
        sa.Column("diagnostic_score", sa.Float(), nullable=True)
    )

    op.add_column(
        "topic_mastery",
        sa.Column("quiz_score_sum", sa.Float(), nullable=True)
    )

    # Preserve existing scores:
    # Rows without quiz attempts are treated as diagnostic-only.
    op.execute("""
        UPDATE topic_mastery
        SET diagnostic_score = mastery_score,
            quiz_score_sum = 0
        WHERE quizzes_attempted = 0
    """)

    # For rows with quiz attempts, preserve the existing mastery
    # as their historical quiz average. Any previously mixed
    # diagnostic evidence cannot be separated retrospectively.
    op.execute("""
        UPDATE topic_mastery
        SET diagnostic_score = NULL,
            quiz_score_sum = mastery_score * quizzes_attempted
        WHERE quizzes_attempted > 0
    """)

    op.alter_column(
        "topic_mastery",
        "quiz_score_sum",
        existing_type=sa.Float(),
        nullable=False,
        server_default=sa.text("0")
    )


def downgrade() -> None:
    op.drop_column("topic_mastery", "quiz_score_sum")
    op.drop_column("topic_mastery", "diagnostic_score")
