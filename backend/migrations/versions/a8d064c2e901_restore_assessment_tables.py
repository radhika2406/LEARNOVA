"""Restore missing diagnostic and examination tables.

Revision ID: a8d064c2e901
Revises: f5bbf00917ba

AUD-064: Repair incomplete migration history while preserving
assessment tables and records in existing installations.
"""

from alembic import op
import sqlalchemy as sa


revision = "a8d064c2e901"
down_revision = "f5bbf00917ba"
branch_labels = None
depends_on = None


def expected_columns(table):

    identifier = (
        "assessment_id"
        if table == "diagnostic_assessments"
        else "exam_id"
    )

    data_column = (
        "assessment_data"
        if table == "diagnostic_assessments"
        else "exam_data"
    )

    columns = {
        "id": (sa.Integer(), False),
        identifier: (sa.String(64), False),
        "user_id": (sa.Integer(), False),
        "course_id": (sa.Integer(), False),
        data_column: (sa.JSON(), False),
        "answers": (sa.JSON(), True),
        "result": (sa.JSON(), True),
        "status": (sa.String(20), False),
        "created_at": (sa.DateTime(timezone=True), False),
        "submitted_at": (sa.DateTime(timezone=True), True),
    }

    if table == "exam_attempts":
        columns["stage"] = (sa.String(30), False)
        columns["attempt_number"] = (sa.Integer(), False)

    return columns


def expected_indexes(table):

    identifier = (
        "assessment_id"
        if table == "diagnostic_assessments"
        else "exam_id"
    )

    indexes = {
        f"ix_{table}_id": (("id",), False),
        f"ix_{table}_user_id": (("user_id",), False),
        f"ix_{table}_course_id": (("course_id",), False),
        f"ix_{table}_{identifier}": ((identifier,), True),
    }

    if table == "exam_attempts":
        indexes[f"ix_{table}_stage"] = (("stage",), False)

    return indexes


def validate_existing_table(bind, table):

    inspector = sa.inspect(bind)
    expected = expected_columns(table)

    actual = {
        col["name"]: col
        for col in inspector.get_columns(
            table, schema="public"
        )
    }

    if set(actual) != set(expected):
        raise RuntimeError(
            f"{table}: Unexpected column inventory."
        )

    for name, (expected_type, nullable) in expected.items():

        col = actual[name]

        actual_type = col["type"].compile(
            dialect=bind.dialect
        )

        required_type = expected_type.compile(
            dialect=bind.dialect
        )

        if actual_type != required_type:
            raise RuntimeError(
                f"{table}.{name}: Column type mismatch."
            )

        if col["nullable"] != nullable:
            raise RuntimeError(
                f"{table}.{name}: Nullability mismatch."
            )

        default = col.get("default")

        if name == "id":

            if not default or "nextval(" not in default:
                raise RuntimeError(
                    f"{table}: Missing ID sequence default."
                )

        elif default is not None:
            raise RuntimeError(
                f"{table}.{name}: Unexpected server default."
            )

    pk = inspector.get_pk_constraint(
        table, schema="public"
    )

    if pk["constrained_columns"] != ["id"]:
        raise RuntimeError(
            f"{table}: Primary key mismatch."
        )

    foreign_keys = {
        (
            tuple(fk["constrained_columns"]),
            fk.get("referred_schema") or "public",
            fk["referred_table"],
            tuple(fk["referred_columns"]),
            tuple(sorted(fk.get("options", {}).items())),
        )
        for fk in inspector.get_foreign_keys(
            table, schema="public"
        )
    }

    required_fks = {
        (("user_id",), "public", "users", ("id",), ()),
        (("course_id",), "public", "courses", ("id",), ()),
    }

    if foreign_keys != required_fks:
        raise RuntimeError(
            f"{table}: Foreign key mismatch."
        )

    indexes = {
        idx["name"]: (
            tuple(idx["column_names"]),
            bool(idx["unique"]),
        )
        for idx in inspector.get_indexes(
            table, schema="public"
        )
    }

    if indexes != expected_indexes(table):
        raise RuntimeError(
            f"{table}: Index definitions mismatch."
        )

    if inspector.get_unique_constraints(
        table, schema="public"
    ):
        raise RuntimeError(
            f"{table}: Unexpected unique constraints."
        )

    if inspector.get_check_constraints(
        table, schema="public"
    ):
        raise RuntimeError(
            f"{table}: Unexpected check constraints."
        )


def create_diagnostic_table():

    op.create_table(
        "diagnostic_assessments",

        sa.Column("id", sa.Integer(), nullable=False),

        sa.Column(
            "assessment_id", sa.String(64), nullable=False
        ),

        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("course_id", sa.Integer(), nullable=False),

        sa.Column(
            "assessment_data", sa.JSON(), nullable=False
        ),

        sa.Column("answers", sa.JSON(), nullable=True),
        sa.Column("result", sa.JSON(), nullable=True),

        sa.Column(
            "status", sa.String(20), nullable=False
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),

        sa.Column(
            "submitted_at",
            sa.DateTime(timezone=True),
            nullable=True,
        ),

        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["user_id"], ["public.users.id"]),
        sa.ForeignKeyConstraint(["course_id"], ["public.courses.id"]),

        schema="public",
    )


def create_exam_table():

    op.create_table(
        "exam_attempts",

        sa.Column("id", sa.Integer(), nullable=False),

        sa.Column(
            "exam_id", sa.String(64), nullable=False
        ),

        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("course_id", sa.Integer(), nullable=False),

        sa.Column(
            "stage", sa.String(30), nullable=False
        ),

        sa.Column(
            "attempt_number", sa.Integer(), nullable=False
        ),

        sa.Column("exam_data", sa.JSON(), nullable=False),
        sa.Column("answers", sa.JSON(), nullable=True),
        sa.Column("result", sa.JSON(), nullable=True),

        sa.Column(
            "status", sa.String(20), nullable=False
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),

        sa.Column(
            "submitted_at",
            sa.DateTime(timezone=True),
            nullable=True,
        ),

        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["user_id"], ["public.users.id"]),
        sa.ForeignKeyConstraint(["course_id"], ["public.courses.id"]),

        schema="public",
    )


def upgrade():

    bind = op.get_bind()

    tables = [
        ("diagnostic_assessments", create_diagnostic_table),
        ("exam_attempts", create_exam_table),
    ]

    for table, create_table in tables:

        inspector = sa.inspect(bind)

        if inspector.has_table(table, schema="public"):

            validate_existing_table(bind, table)
            continue

        create_table()

        for name, (columns, unique) in expected_indexes(table).items():

            op.create_index(
                name,
                table,
                list(columns),
                unique=unique,
                schema="public",
            )

        validate_existing_table(bind, table)


def downgrade():

    raise RuntimeError(
        "AUD-064 migration is intentionally non-destructive. "
        "Automatic downgrade is disabled because assessment "
        "tables may predate this migration and contain learner data."
    )

