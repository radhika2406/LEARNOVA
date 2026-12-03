from sqlalchemy import (
    MetaData, Table, select, delete, func, or_
)
from app.db.database import engine

TEST_COURSE_CODE = "PY101"
TEST_USER_IDS = [1, 2, 3, 8]

metadata = MetaData()


def get_ids(conn, table, condition):
    return set(
        conn.execute(
            select(table.c.id).where(condition)
        ).scalars().all()
    )


def count_rows(conn, table, condition):
    return conn.execute(
        select(func.count()).select_from(table).where(condition)
    ).scalar_one()


def run_cleanup():
    with engine.connect() as conn:
        tables = {
            name: Table(name, metadata, autoload_with=conn)
            for name in [
                "users", "courses", "topics", "quizzes",
                "questions", "course_enrollments",
                "learner_profiles", "learning_progress",
                "quiz_attempts", "quiz_answers",
                "topic_mastery", "recommendations",
                "learning_materials",
            ]
        }

        users = tables["users"]
        courses = tables["courses"]
        topics = tables["topics"]
        quizzes = tables["quizzes"]
        questions = tables["questions"]
        enrollments = tables["course_enrollments"]
        profiles = tables["learner_profiles"]
        progress = tables["learning_progress"]
        attempts = tables["quiz_attempts"]
        answers = tables["quiz_answers"]
        mastery = tables["topic_mastery"]
        recommendations = tables["recommendations"]
        materials = tables["learning_materials"]

        # Verify the exact course.
        course = conn.execute(
            select(courses).where(
                courses.c.course_code == TEST_COURSE_CODE
            )
        ).mappings().one_or_none()

        if not course:
            raise RuntimeError("PY101 course not found. Nothing deleted.")

        course_id = course["id"]

        # Verify all four confirmed test accounts.
        existing_users = set(
            conn.execute(
                select(users.c.id).where(
                    users.c.id.in_(TEST_USER_IDS)
                )
            ).scalars().all()
        )

        if existing_users != set(TEST_USER_IDS):
            raise RuntimeError(
                "Test user IDs do not match expected accounts. "
                "Nothing deleted."
            )

        # Confirm all four users are enrolled in this test course.
        enrolled_users = set(
            conn.execute(
                select(enrollments.c.user_id).where(
                    enrollments.c.course_id == course_id,
                    enrollments.c.user_id.in_(TEST_USER_IDS)
                )
            ).scalars().all()
        )

        if enrolled_users != set(TEST_USER_IDS):
            raise RuntimeError(
                "Enrollment verification failed. Nothing deleted."
            )

        # Collect all dependent IDs.
        topic_ids = get_ids(
            conn, topics, topics.c.course_id == course_id
        )

        quiz_ids = get_ids(
            conn, quizzes, quizzes.c.topic_id.in_(topic_ids)
        )

        question_ids = get_ids(
            conn, questions, questions.c.quiz_id.in_(quiz_ids)
        )

        material_ids = get_ids(
            conn, materials, materials.c.topic_id.in_(topic_ids)
        )

        # Include attempts belonging to the course quizzes
        # and attempts belonging to the four users.
        attempt_ids = get_ids(
            conn,
            attempts,
            or_(
                attempts.c.quiz_id.in_(quiz_ids),
                attempts.c.user_id.in_(TEST_USER_IDS)
            )
        )

        print("\n========== CLEANUP PREVIEW ==========")
        print("Course:", course["title"])
        print("Course code:", TEST_COURSE_CODE)
        print("Course ID:", course_id)
        print("Test user IDs:", TEST_USER_IDS)

        conditions = {
            "quiz_answers": or_(
                answers.c.attempt_id.in_(attempt_ids),
                answers.c.question_id.in_(question_ids)
            ),
            "learning_progress": or_(
                progress.c.user_id.in_(TEST_USER_IDS),
                progress.c.learning_material_id.in_(material_ids)
            ),
            "course_enrollments": or_(
                enrollments.c.user_id.in_(TEST_USER_IDS),
                enrollments.c.course_id == course_id
            ),
            "learner_profiles": or_(
                profiles.c.user_id.in_(TEST_USER_IDS),
                profiles.c.course_id == course_id
            ),
            "topic_mastery": or_(
                mastery.c.user_id.in_(TEST_USER_IDS),
                mastery.c.topic_id.in_(topic_ids)
            ),
            "recommendations": or_(
                recommendations.c.user_id.in_(TEST_USER_IDS),
                recommendations.c.course_id == course_id,
                recommendations.c.topic_id.in_(topic_ids)
            ),
            "questions": questions.c.id.in_(question_ids),
            "quiz_attempts": attempts.c.id.in_(attempt_ids),
            "learning_materials": materials.c.id.in_(material_ids),
            "quizzes": quizzes.c.id.in_(quiz_ids),
            "topics": topics.c.id.in_(topic_ids),
            "courses": courses.c.id == course_id,
            "users": users.c.id.in_(TEST_USER_IDS),
        }

        for table_name, condition in conditions.items():
            print(
                f"{table_name}: "
                f"{count_rows(conn, tables[table_name], condition)}"
            )

        print("\nNo records have been deleted yet.")

    confirmation = input(
        "\nType DELETE PY101 TEST DATA to permanently continue: "
    )

    if confirmation != "DELETE PY101 TEST DATA":
        print("\nCleanup cancelled. No records deleted.")
        return

    # Recompute and delete within one database transaction.
    with engine.begin() as conn:
        # Recheck the course and IDs inside the transaction.
        course_id = conn.execute(
            select(courses.c.id).where(
                courses.c.course_code == TEST_COURSE_CODE
            )
        ).scalar_one()

        topic_ids = get_ids(
            conn, topics, topics.c.course_id == course_id
        )
        quiz_ids = get_ids(
            conn, quizzes, quizzes.c.topic_id.in_(topic_ids)
        )
        question_ids = get_ids(
            conn, questions, questions.c.quiz_id.in_(quiz_ids)
        )
        material_ids = get_ids(
            conn, materials, materials.c.topic_id.in_(topic_ids)
        )
        attempt_ids = get_ids(
            conn,
            attempts,
            or_(
                attempts.c.quiz_id.in_(quiz_ids),
                attempts.c.user_id.in_(TEST_USER_IDS)
            )
        )

        # Delete child records before parent records.
        operations = [
            (answers, or_(
                answers.c.attempt_id.in_(attempt_ids),
                answers.c.question_id.in_(question_ids)
            )),
            (progress, or_(
                progress.c.user_id.in_(TEST_USER_IDS),
                progress.c.learning_material_id.in_(material_ids)
            )),
            (enrollments, or_(
                enrollments.c.user_id.in_(TEST_USER_IDS),
                enrollments.c.course_id == course_id
            )),
            (profiles, or_(
                profiles.c.user_id.in_(TEST_USER_IDS),
                profiles.c.course_id == course_id
            )),
            (mastery, or_(
                mastery.c.user_id.in_(TEST_USER_IDS),
                mastery.c.topic_id.in_(topic_ids)
            )),
            (recommendations, or_(
                recommendations.c.user_id.in_(TEST_USER_IDS),
                recommendations.c.course_id == course_id,
                recommendations.c.topic_id.in_(topic_ids)
            )),
            (questions, questions.c.id.in_(question_ids)),
            (attempts, or_(
                attempts.c.quiz_id.in_(quiz_ids),
                attempts.c.user_id.in_(TEST_USER_IDS)
            )),
            (materials, materials.c.id.in_(material_ids)),
            (quizzes, quizzes.c.id.in_(quiz_ids)),
            (topics, topics.c.id.in_(topic_ids)),
            (courses, courses.c.id == course_id),
            (users, users.c.id.in_(TEST_USER_IDS)),
        ]

        print("\n========== DELETION RESULTS ==========")

        for table, condition in operations:
            result = conn.execute(
                delete(table).where(condition)
            )
            print(f"{table.name}: {result.rowcount} deleted")

    print("\nCleanup transaction committed successfully.")


if __name__ == "__main__":
    run_cleanup()
