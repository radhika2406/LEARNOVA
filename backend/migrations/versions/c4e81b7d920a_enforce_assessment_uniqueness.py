"""Enforce assessment record uniqueness.

Revision ID: c4e81b7d920a
Revises: a8d064c2e901

Preserve historical records. Reject incompatible data.
"""

from alembic import op
import sqlalchemy as sa


revision = "c4e81b7d920a"
down_revision = "a8d064c2e901"
branch_labels = None
depends_on = None


CONTRACTS = (('topic_mastery', 'uq_topic_mastery_user_topic', ('user_id', 'topic_id')), ('quiz_answers', 'uq_quiz_answers_attempt_question', ('attempt_id', 'question_id')), ('targeted_revision_answers', 'uq_revision_answers_attempt_question', ('attempt_id', 'question_id')), ('exam_attempts', 'uq_exam_attempts_user_course_stage_number', ('user_id', 'course_id', 'stage', 'attempt_number')))


def upgrade():
    bind = op.get_bind()

    if bind.dialect.name != "postgresql":
        raise RuntimeError(
            "This migration requires PostgreSQL."
        )

    # Prevent concurrent writes between preflight and DDL.
    # Locks are acquired in a consistent table order.
    for table, _, _ in sorted(CONTRACTS):
        bind.execute(sa.text(
            f'LOCK TABLE public."{table}" '
            'IN ACCESS EXCLUSIVE MODE'
        ))

    # Validate every table before creating any constraint.
    for table, name, columns in CONTRACTS:
        names = ", ".join(
            f'"{column}"' for column in columns
        )

        null_condition = " OR ".join(
            f'"{column}" IS NULL' for column in columns
        )

        duplicates = bind.execute(sa.text(
            f'SELECT COUNT(*) FROM ('
            f'SELECT {names} FROM public."{table}" '
            f'GROUP BY {names} HAVING COUNT(*) > 1'
            f') AS duplicate_groups'
        )).scalar_one()

        nulls = bind.execute(sa.text(
            f'SELECT COUNT(*) FROM public."{table}" '
            f'WHERE {null_condition}'
        )).scalar_one()

        if duplicates or nulls:
            raise RuntimeError(
                f"{table}: uniqueness preflight failed; "
                f"duplicate_groups={duplicates}, "
                f"null_keys={nulls}. "
                "Historical records were not modified."
            )

    for table, name, columns in CONTRACTS:
        op.create_unique_constraint(
            name,
            table,
            list(columns),
            schema="public"
        )


def downgrade():
    for table, name, columns in reversed(CONTRACTS):
        op.drop_constraint(
            name,
            table,
            type_="unique",
            schema="public"
        )
