
from sqlalchemy import inspect, select
from app.db.database import engine

with engine.connect() as conn:
    inspector = inspect(conn)

    print("\n========== TEST ACCOUNTS ==========")

    enrollments = conn.execute(
        select(
            inspector.get_columns("course_enrollments")[0]["name"]
        ) if False else
        __import__("sqlalchemy").text("""
            SELECT DISTINCT u.id, u.full_name, u.email
            FROM users u
            JOIN course_enrollments ce ON ce.user_id = u.id
            WHERE ce.course_id = 1
            ORDER BY u.id
        """)
    ).fetchall()

    for user in enrollments:
        print(
            f"User ID: {user.id} | "
            f"Name: {user.full_name} | "
            f"Email: {user.email}"
        )

    print("\n========== TABLES REFERENCING USERS ==========")

    for table in inspector.get_table_names():
        for fk in inspector.get_foreign_keys(table):
            if fk["referred_table"] == "users":
                print(
                    f"{table}.{fk['constrained_columns']} "
                    f"-> users.{fk['referred_columns']}"
                )

print("\nRead-only inspection completed.")
