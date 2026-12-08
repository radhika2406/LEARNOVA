from datetime import datetime, timezone

from sqlalchemy.orm import Session

from assessment.scoring.score_quiz import score_quiz

from app.services import topic_mastery_service
from app.models.quiz import Quiz
from app.models.question import Question
from app.models.quiz_attempt import QuizAttempt
from app.models.quiz_answer import QuizAnswer
from app.models.topic import Topic
from app.models.course import Course


def _score_assigned_quiz(
    user_id,
    course_code,
    source_topic_id,
    questions,
    submitted_answers,
    attempt_number,
):
    """Adapt authoritative database questions to the original scorer."""

    if type(user_id) is not int or user_id <= 0:
        raise ValueError("Invalid learner ID")

    if (
        not isinstance(course_code, str)
        or not course_code.strip()
        or course_code != course_code.strip()
    ):
        raise ValueError("Quiz course mapping is missing or invalid")

    if (
        not isinstance(source_topic_id, str)
        or not source_topic_id.strip()
        or source_topic_id != source_topic_id.strip()
    ):
        raise ValueError("Quiz topic mapping is missing or invalid")

    if (
        type(attempt_number) is not int
        or attempt_number < 1
    ):
        raise ValueError("Invalid quiz attempt number")

    if not questions:
        raise ValueError("This quiz has no questions")

    question_map = {}

    for question in questions:

        if type(question.id) is not int or question.id <= 0:
            raise ValueError("Invalid assigned database question ID")

        if question.id in question_map:
            raise ValueError("Duplicate assigned question IDs")

        if question.correct_option not in ("A", "B", "C", "D"):
            raise ValueError("Invalid stored quiz answer key")

        question_map[question.id] = question

    selected = {}

    for answer in submitted_answers:

        if (
            not isinstance(answer.selected_option, str)
            or answer.selected_option not in ("A", "B", "C", "D")
        ):
            raise ValueError("Selected option must be A, B, C or D")

        if (
            type(answer.question_id) is not int
            or answer.question_id <= 0
        ):
            raise ValueError("Invalid submitted question ID")

        if answer.question_id in selected:
            raise ValueError("Duplicate question answers are not allowed")

        selected[answer.question_id] = answer.selected_option

    if set(selected) != set(question_map):
        raise ValueError(
            "You must submit an answer for every question in this quiz"
        )

    # Database IDs are used as opaque scorer identifiers.
    # No CSV answer keys are loaded or substituted.

    scorer_questions = {
        str(question_id): {
            "topic": source_topic_id,
            "correct": question.correct_option.lower(),
        }
        for question_id, question in question_map.items()
    }

    scorer_answers = {
        str(question_id): option.lower()
        for question_id, option in selected.items()
    }

    assigned_ids = list(scorer_questions)

    result = score_quiz(
        learner_id=str(user_id),
        topic=source_topic_id,
        answers=scorer_answers,
        questions=scorer_questions,
        attempt=attempt_number,
        course_id=course_code,
        assigned_question_ids=assigned_ids,
    )

    correct = result.get("correct")
    total = result.get("total")
    wrong_ids = result.get("wrong_question_ids")

    if (
        type(correct) is not int
        or type(total) is not int
        or total != len(assigned_ids)
        or not 0 <= correct <= total
        or not isinstance(wrong_ids, list)
        or any(not isinstance(qid, str) for qid in wrong_ids)
        or len(set(wrong_ids)) != len(wrong_ids)
        or not set(wrong_ids) <= set(assigned_ids)
        or correct + len(wrong_ids) != total
        or result.get("learner_id") != str(user_id)
        or result.get("course") != course_code
        or result.get("topic") != source_topic_id
        or result.get("attempt") != attempt_number
        or result.get("score_pct") != round(correct / total * 100)
    ):
        raise ValueError("Original quiz scorer returned inconsistent results")

    # Keep the backend's established percentage precision.
    percentage = round(correct / total * 100, 2)

    return correct, total, percentage


def submit_quiz(db: Session, user_id: int, quiz_id: int, submission):

    try:

        # Acquire the shared learner lock before reading quiz
        # state or creating any attempt/answer records.

        topic_mastery_service.acquire_mastery_transaction_lock(
            db, user_id
        )

        quiz = (
            db.query(Quiz)
            .filter(Quiz.id == quiz_id)
            .populate_existing()
            .first()
        )

        if not quiz:
            db.rollback()
            return None

        questions = (
            db.query(Question)
            .filter(Question.quiz_id == quiz_id)
            .populate_existing()
            .all()
        )

        if not questions:
            raise ValueError("This quiz has no questions")

        topic = (
            db.query(Topic)
            .filter(Topic.id == quiz.topic_id)
            .populate_existing()
            .first()
        )

        if not topic:
            raise ValueError("Quiz topic not found")

        course = (
            db.query(Course)
            .filter(Course.id == topic.course_id)
            .populate_existing()
            .first()
        )

        if not course:
            raise ValueError("Quiz course not found")

        # The original scorer requires an attempt number.
        # Count previous submitted attempts for this learner
        # and quiz while holding the learner transaction lock.

        previous_attempts = (
            db.query(QuizAttempt)
            .filter(
                QuizAttempt.user_id == user_id,
                QuizAttempt.quiz_id == quiz_id,
                QuizAttempt.submitted_at.isnot(None),
            )
            .count()
        )

        score, total, quiz_percentage = _score_assigned_quiz(
            user_id=user_id,
            course_code=course.course_code,
            source_topic_id=topic.source_topic_id,
            questions=questions,
            submitted_answers=submission.answers,
            attempt_number=previous_attempts + 1,
        )

        attempt = QuizAttempt(
            user_id=user_id,
            quiz_id=quiz_id,
            score=score,
            total_questions=total,
        )

        db.add(attempt)
        db.flush()

        for answer in submission.answers:

            db.add(
                QuizAnswer(
                    attempt_id=attempt.id,
                    question_id=answer.question_id,
                    selected_option=answer.selected_option,
                )
            )

        attempt.submitted_at = datetime.now(timezone.utc)

        topic_mastery_service.update_topic_mastery(
            db=db,
            user_id=user_id,
            topic_id=quiz.topic_id,
            quiz_percentage=quiz_percentage,
            commit=False,
        )

        db.commit()

    except Exception:

        db.rollback()
        raise

    db.refresh(attempt)

    return attempt



def build_attempt_review(db: Session, attempt: QuizAttempt):
    answers = db.query(QuizAnswer).filter(
        QuizAnswer.attempt_id == attempt.id
    ).all()

    questions = {
        question.id: question
        for question in db.query(Question).filter(
            Question.quiz_id == attempt.quiz_id
        ).all()
    }

    review = []

    for answer in answers:
        question = questions.get(answer.question_id)

        if not question:
            continue

        review.append({
            "question_id": question.id,
            "question_text": question.question_text,
            "option_a": question.option_a,
            "option_b": question.option_b,
            "option_c": question.option_c,
            "option_d": question.option_d,
            "selected_option": answer.selected_option,
            "correct_option": question.correct_option,
            "is_correct": (
                answer.selected_option == question.correct_option
            ),
            "explanation": question.explanation,
        })

    return review


def get_attempt_by_id(db: Session, attempt_id: int, user_id: int):
    return db.query(QuizAttempt).filter(
        QuizAttempt.id == attempt_id,
        QuizAttempt.user_id == user_id,
    ).first()


def get_attempts_by_user(db: Session, user_id: int):
    attempts = (
        db.query(
            QuizAttempt,
            Quiz.title.label("quiz_title"),
            Topic.title.label("topic_title"),
            Course.title.label("course_title"),
        )
        .join(
            Quiz,
            QuizAttempt.quiz_id == Quiz.id
        )
        .join(
            Topic,
            Quiz.topic_id == Topic.id
        )
        .join(
            Course,
            Topic.course_id == Course.id
        )
        .filter(
            QuizAttempt.user_id == user_id
        )
        .order_by(
            QuizAttempt.started_at.desc()
        )
        .all()
    )

    return [
        {
            "id": attempt.id,
            "quiz_id": attempt.quiz_id,
            "score": attempt.score,
            "total_questions": attempt.total_questions,
            "started_at": attempt.started_at,
            "submitted_at": attempt.submitted_at,
            "quiz_title": quiz_title,
            "topic_title": topic_title,
            "course_title": course_title,
        }
        for (
            attempt,
            quiz_title,
            topic_title,
            course_title,
        ) in attempts
    ]


def get_attempt_review(db: Session, attempt_id: int, user_id: int):
    attempt = get_attempt_by_id(
        db=db,
        attempt_id=attempt_id,
        user_id=user_id,
    )

    if not attempt:
        return None

    return {
        "attempt": attempt,
        "review": build_attempt_review(db, attempt),
    }
