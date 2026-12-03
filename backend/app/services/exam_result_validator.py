"""Validate persisted examination evidence before using it."""

from assessment.scoring.exam_manager import (
    STAGE_METADATA,
    record_exam_attempt,
)


def is_valid_exam_result(attempt, course_code, valid_topic_ids):
    """Reject malformed or internally inconsistent exam results."""

    try:
        data = attempt.exam_data
        result = attempt.result
        answers = attempt.answers

        if attempt.status != "submitted" or attempt.submitted_at is None:
            return False

        if attempt.stage not in STAGE_METADATA:
            return False

        if type(attempt.attempt_number) is not int or attempt.attempt_number < 1:
            return False

        if not all(isinstance(x, dict) for x in (data, result, answers)):
            return False

        difficulty = STAGE_METADATA[attempt.stage]["difficulty"]

        if (
            data.get("course_id") != course_code
            or data.get("stage") != attempt.stage
            or data.get("difficulty") != difficulty
            or result.get("course_id") != course_code
            or result.get("learner_id") != str(attempt.user_id)
            or result.get("stage") != attempt.stage
            or result.get("difficulty") != difficulty
            or type(result.get("attempt_number")) is not int
            or result["attempt_number"] != attempt.attempt_number
        ):
            return False

        questions = data.get("questions")

        if not isinstance(questions, list) or not questions:
            return False

        total = len(questions)

        for item in (data, result):
            if type(item.get("total_questions")) is not int:
                return False
            if item["total_questions"] != total:
                return False

        question_map = {}

        for question in questions:
            if not isinstance(question, dict):
                return False

            qid = question.get("question_id") or question.get("id")
            topic = question.get("topic_id") or question.get("topic")

            if not isinstance(qid, str) or not qid.strip():
                return False

            if qid in question_map:
                return False

            if any(
                question.get(key) not in (None, qid)
                for key in ("id", "question_id")
            ):
                return False

            if not isinstance(topic, str) or topic not in valid_topic_ids:
                return False

            if any(
                question.get(key) not in (None, topic)
                for key in ("topic", "topic_id")
            ):
                return False

            if question.get("course") not in (None, course_code):
                return False

            if question.get("difficulty") != difficulty:
                return False

            if question.get("correct") not in {"a", "b", "c", "d"}:
                return False

            question_map[qid] = question

        assigned_ids = set(question_map)

        if set(answers) != assigned_ids:
            return False

        if any(
            answer is not None and answer not in {"a", "b", "c", "d"}
            for answer in answers.values()
        ):
            return False

        if result.get("answers") != answers:
            return False

        result_ids = result.get("questions")

        if (
            not isinstance(result_ids, list)
            or len(result_ids) != total
            or set(result_ids) != assigned_ids
        ):
            return False

        details = result.get("details")

        if not isinstance(details, list) or len(details) != total:
            return False

        detail_map = {}

        for item in details:
            if not isinstance(item, dict):
                return False

            qid = item.get("question_id")

            if qid not in assigned_ids or qid in detail_map:
                return False

            if type(item.get("is_correct")) is not bool:
                return False

            if type(item.get("is_skipped")) is not bool:
                return False

            detail_map[qid] = item

        expected = record_exam_attempt(
            learner_id=str(attempt.user_id),
            course_id=course_code,
            stage=attempt.stage,
            answers=answers,
            questions=question_map,
            attempt_number=attempt.attempt_number,
        )

        for field in ("score", "correct_count", "passing_score"):
            if type(result.get(field)) is not int:
                return False
            if result[field] != expected[field]:
                return False

        if result.get("completion_status") != expected["completion_status"]:
            return False

        wrong = result.get("wrong_question_ids")

        if not isinstance(wrong, list):
            return False

        if (
            len(wrong) != len(expected["wrong_question_ids"])
            or set(wrong) != set(expected["wrong_question_ids"])
        ):
            return False

        expected_details = {
            item["question_id"]: item
            for item in expected["details"]
        }

        return detail_map == expected_details

    except (ValueError, TypeError, KeyError, AttributeError):
        return False
