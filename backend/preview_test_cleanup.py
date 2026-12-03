
from sqlalchemy import text
from app.db.database import engine

user_ids = [1, 2, 3, 8]

with engine.connect() as conn:
    print("\n========== CLEANUP PREVIEW ==========")

    for user_id in user_ids:
        user = conn.execute(
            text("""
                SELECT id, full_name, email
                FROM users WHERE id = :uid
            """),
            {"uid": user_id}
        ).fetchone()

        if not user:
            continue

        print(f"\nUser: {user.full_name} | ID: {user.id}")

        enrollments = conn.execute(
            text("""
                SELECT c.course_code, c.title
                FROM course_enrollments ce
                JOIN courses c ON c.id = ce.course_id
                WHERE ce.user_id = :uid
            """),
            {"uid": user_id}
        ).fetchall()

        print("Enrolled courses:")
        for course in enrollments:
            print(f"  {course.course_code}: {course.title}")

        for table in [
            "course_enrollments",
            "learner_profiles",
            "learning_progress",
            "quiz_attempts",
            "topic_mastery",
            "recommendations"
        ]:
            count = conn.execute(
                text(f"SELECT COUNT(*) FROM {table} WHERE user_id = :uid"),
                {"uid": user_id}
            ).scalar()

            print(f"  {table}: {count}")

    print("\n========== COURSE CONTENT ==========")

    for table in ["courses", "topics", "quizzes", "questions"]:
        count = conn.execute(
            text(f"SELECT COUNT(*) FROM {table} WHERE " +
                 ("id = 1" if table == "courses" else
                  "course_id = 1" if table == "topics" else
                  "topic_id IN (SELECT id FROM topics WHERE course_id = 1)"
                  if table == "quizzes" else
                  "quiz_id IN (SELECT id FROM quizzes WHERE topic_id IN "
                  "(SELECT id FROM topics WHERE course_id = 1))"))
        ).scalar()

        print(f"{table}: {count}")

print("\nPreview only. No records modified.")
