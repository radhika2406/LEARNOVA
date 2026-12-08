"""Add learner-owned adaptive practice attempts.

Revision ID: a113b2a9e701
Revises: d7a2f9c4b610
"""

from alembic import op
import sqlalchemy as sa

revision = "a113b2a9e701"
down_revision = "d7a2f9c4b610"
branch_labels = None
depends_on = None


def upgrade():

    op.create_table(
        "ai_practice_attempts",

        sa.Column(
            "id", sa.Integer(),
            primary_key=True,
        ),

        sa.Column(
            "user_id", sa.Integer(),
            sa.ForeignKey(
                "users.id",
                ondelete="CASCADE",
            ),
            nullable=False,
        ),

        sa.Column(
            "course_id", sa.Integer(),
            sa.ForeignKey(
                "courses.id",
                ondelete="CASCADE",
            ),
            nullable=False,
        ),

        sa.Column(
            "assignment", sa.JSON(),
            nullable=False,
        ),

        sa.Column(
            "total_questions", sa.Integer(),
            nullable=False,
        ),

        sa.Column(
            "status", sa.String(16),
            nullable=False,
            server_default="pending",
        ),

        sa.Column(
            "answers",
            sa.JSON(none_as_null=True),
            nullable=True,
        ),

        sa.Column(
            "result",
            sa.JSON(none_as_null=True),
            nullable=True,
        ),

        sa.Column(
            "score", sa.Integer(),
            nullable=True,
        ),

        sa.Column(
            "percentage", sa.Float(),
            nullable=True,
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),

        sa.Column(
            "submitted_at",
            sa.DateTime(timezone=True),
            nullable=True,
        ),

        sa.CheckConstraint(
            "status IN ('pending', 'submitted')",
            name="ck_ai_practice_attempt_status",
        ),

        sa.CheckConstraint(
            "total_questions > 0",
            name="ck_ai_practice_attempt_total",
        ),

        sa.CheckConstraint(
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
    )

    op.create_index(
        "ix_ai_practice_attempt_user_course",
        "ai_practice_attempts",
        ["user_id", "course_id"],
    )


def downgrade():

    op.drop_index(
        "ix_ai_practice_attempt_user_course",
        table_name="ai_practice_attempts",
    )

    op.drop_table("ai_practice_attempts")
