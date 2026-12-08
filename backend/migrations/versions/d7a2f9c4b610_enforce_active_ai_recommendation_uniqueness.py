"""Enforce unique active AI recommendation scope.

Revision ID: d7a2f9c4b610
Revises: c4e81b7d920a

Historical inconsistencies must be reconciled separately.
This migration never deletes or modifies historical records.
"""

from alembic import op
import sqlalchemy as sa


revision = 'd7a2f9c4b610'
down_revision = 'c4e81b7d920a'
branch_labels = None
depends_on = None


INDEX_NAME = 'uq_recommendations_active_ai_scope'
CHECK_NAME = 'ck_recommendations_active_ai_scope'
PREDICATE = "recommendation_type = 'ai_study_plan' AND status IN ('pending', 'accepted')"
SCOPE_CHECK = "NOT (recommendation_type = 'ai_study_plan' AND status IN ('pending', 'accepted')) OR (user_id IS NOT NULL AND course_id IS NOT NULL AND topic_id IS NOT NULL)"


def upgrade():
    bind = op.get_bind()

    if bind.dialect.name != "postgresql":
        raise RuntimeError(
            "Active AI uniqueness requires PostgreSQL."
        )

    bind.execute(sa.text(
        "LOCK TABLE public.recommendations "
        "IN ACCESS EXCLUSIVE MODE"
    ))

    duplicate_groups = bind.execute(sa.text(
        "SELECT COUNT(*) FROM ("
        "SELECT user_id, course_id, topic_id "
        "FROM public.recommendations "
        "WHERE " + PREDICATE + " "
        "GROUP BY user_id, course_id, topic_id "
        "HAVING COUNT(*) > 1"
        ") AS duplicate_groups"
    )).scalar_one()

    incomplete_scope = bind.execute(sa.text(
        "SELECT COUNT(*) "
        "FROM public.recommendations "
        "WHERE " + PREDICATE + " "
        "AND (user_id IS NULL "
        "OR course_id IS NULL "
        "OR topic_id IS NULL)"
    )).scalar_one()

    if duplicate_groups or incomplete_scope:
        raise RuntimeError(
            "Active AI recommendation preflight failed: "
            + "duplicate_groups=" + str(duplicate_groups)
            + ", incomplete_scope=" + str(incomplete_scope)
        )

    op.create_check_constraint(
        CHECK_NAME,
        "recommendations",
        SCOPE_CHECK,
        schema="public",
    )

    op.create_index(
        INDEX_NAME,
        "recommendations",
        ["user_id", "course_id", "topic_id"],
        unique=True,
        schema="public",
        postgresql_where=sa.text(PREDICATE),
    )


def downgrade():
    bind = op.get_bind()

    if bind.dialect.name != "postgresql":
        raise RuntimeError(
            "Active AI uniqueness requires PostgreSQL."
        )

    bind.execute(sa.text(
        "LOCK TABLE public.recommendations "
        "IN ACCESS EXCLUSIVE MODE"
    ))

    op.drop_index(
        INDEX_NAME,
        table_name="recommendations",
        schema="public",
    )

    op.drop_constraint(
        CHECK_NAME,
        "recommendations",
        type_="check",
        schema="public",
    )
