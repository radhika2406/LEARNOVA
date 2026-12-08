"""Adaptive practice generation and scoring.

Original AI generator and scorer are preserved.
Practice feedback is separate from academic mastery.
"""

import math
from collections import Counter

from ai_engine.common.course_config import get_course

from assessment.question_management.loader import (
    load_course_topics,
    load_course_questions,
)

from assessment.scoring.quiz_generator import (
    generate_topic_quiz,
    generate_multi_topic_quiz,
)

from assessment.scoring.score_quiz import score_quiz


SNAPSHOT_VERSION = 1

DIFFICULTIES = ("easy", "medium", "hard")

MODES = ("adaptive", "mixed", *DIFFICULTIES)

PUBLIC_FIELDS = (
    "question_id",
    "topic_id",
    "question",
    "option_a",
    "option_b",
    "option_c",
    "option_d",
    "difficulty",
)

PRIVATE_FIELDS = frozenset(
    PUBLIC_FIELDS + ("correct", "explanation")
)

ASSIGNMENT_FIELDS = frozenset({
    "snapshot_version",
    "learner_id",
    "course_id",
    "topic_ids",
    "difficulty_mode",
    "questions_per_topic",
    "topic_difficulties",
    "planning_mastery",
    "available_counts",
    "assigned_counts",
    "shortages",
    "requested_total_questions",
    "total_questions",
    "questions",
})


def _require(condition, message):

    if not condition:
        raise ValueError(message)


def _identifier(value):

    _require(
        isinstance(value, str)
        and bool(value)
        and value == value.strip()
        and len(value) <= 100,
        "Invalid practice identifier.",
    )

    return value


def _text(value):

    _require(
        isinstance(value, str)
        and bool(value.strip()),
        "Invalid practice question text.",
    )

    return value


def _course_topics(course_id):

    _identifier(course_id)

    _require(
        bool(get_course(course_id)),
        "Unknown practice course.",
    )

    topics = [
        _identifier(
            item.get("id") or item.get("topic_id")
        )
        for item in load_course_topics(course_id)
    ]

    _require(
        len(topics) == len(set(topics)),
        "Duplicate curriculum topic IDs.",
    )

    return set(topics)


def select_practice_difficulty(score):

    if score is None:
        return "easy"

    _require(
        type(score) in (int, float)
        and 0 <= score <= 100
        and math.isfinite(score),
        "Invalid planning mastery score.",
    )

    if score < 40:
        return "easy"

    if score < 60:
        return "medium"

    return "hard"


def _validate_request(
    learner_id,
    course_id,
    topic_ids,
    questions_per_topic,
    difficulty,
    planning_mastery,
):

    _identifier(learner_id)

    valid_topics = _course_topics(course_id)

    _require(
        isinstance(topic_ids, list)
        and 1 <= len(topic_ids) <= 16,
        "Select between 1 and 16 topics.",
    )

    for topic_id in topic_ids:

        _identifier(topic_id)

        _require(
            topic_id in valid_topics,
            "Topic is outside selected course.",
        )

    _require(
        len(topic_ids) == len(set(topic_ids)),
        "Duplicate practice topics.",
    )

    _require(
        type(questions_per_topic) is int
        and 1 <= questions_per_topic <= 6,
        "Questions per topic must be 1 to 6.",
    )

    _require(
        isinstance(difficulty, str)
        and difficulty in MODES,
        "Invalid practice difficulty mode.",
    )

    _require(
        isinstance(planning_mastery, dict)
        and set(planning_mastery) <= valid_topics,
        "Invalid or foreign planning mastery.",
    )

    for score in planning_mastery.values():

        select_practice_difficulty(score)


def _difficulty(mode, score):

    if mode == "adaptive":
        return select_practice_difficulty(score)

    if mode == "mixed":
        return None

    return mode


def _snapshot(question, course_id, topic_id):

    _require(
        isinstance(question, dict),
        "Invalid generated question.",
    )

    _require(
        question.get("course") == course_id
        and question.get("topic") == topic_id
        and question.get("topic_id") == topic_id,
        "Generated question scope mismatch.",
    )

    difficulty = _text(
        question.get("difficulty")
    ).strip().lower()

    correct = _text(
        question.get("correct")
    ).strip().lower()

    _require(
        difficulty in DIFFICULTIES
        and correct in ("a", "b", "c", "d"),
        "Invalid generated question key or difficulty.",
    )

    return {
        "question_id": _identifier(
            question.get("question_id")
        ),
        "topic_id": topic_id,
        "question": _text(question.get("question")),
        "option_a": _text(question.get("option_a")),
        "option_b": _text(question.get("option_b")),
        "option_c": _text(question.get("option_c")),
        "option_d": _text(question.get("option_d")),
        "difficulty": difficulty,
        "correct": correct,
        "explanation": _text(
            question.get("explanation")
        ),
    }


def validate_practice_assignment(assignment):

    _require(
        isinstance(assignment, dict)
        and set(assignment) == ASSIGNMENT_FIELDS,
        "Invalid practice snapshot format.",
    )

    _require(
        type(assignment["snapshot_version"]) is int
        and assignment["snapshot_version"]
            == SNAPSHOT_VERSION,
        "Unsupported practice snapshot version.",
    )

    _validate_request(
        assignment["learner_id"],
        assignment["course_id"],
        assignment["topic_ids"],
        assignment["questions_per_topic"],
        assignment["difficulty_mode"],
        assignment["planning_mastery"],
    )

    topics = assignment["topic_ids"]

    requested = assignment["questions_per_topic"]

    for field in (
        "planning_mastery",
        "topic_difficulties",
        "available_counts",
        "assigned_counts",
        "shortages",
    ):

        _require(
            isinstance(assignment[field], dict)
            and set(assignment[field]) == set(topics),
            "Invalid practice topic metadata: " + field,
        )

    available = assignment["available_counts"]

    assigned = assignment["assigned_counts"]

    shortages = assignment["shortages"]

    difficulties = assignment["topic_difficulties"]

    for topic_id in topics:

        expected_difficulty = _difficulty(
            assignment["difficulty_mode"],
            assignment["planning_mastery"][topic_id],
        )

        _require(
            difficulties[topic_id] == expected_difficulty,
            "Practice difficulty mismatch.",
        )

        _require(
            type(available[topic_id]) is int
            and available[topic_id] >= 1,
            "Invalid available question count.",
        )

        _require(
            type(assigned[topic_id]) is int
            and assigned[topic_id]
                == min(requested, available[topic_id]),
            "Invalid assigned question count.",
        )

        _require(
            type(shortages[topic_id]) is int
            and shortages[topic_id]
                == requested - assigned[topic_id],
            "Invalid shortage metadata.",
        )

    questions = assignment["questions"]

    _require(
        isinstance(questions, list)
        and bool(questions)
        and type(assignment["total_questions"]) is int
        and assignment["total_questions"]
            == len(questions)
            == sum(assigned.values()),
        "Invalid actual practice denominator.",
    )

    _require(
        type(assignment["requested_total_questions"]) is int
        and assignment["requested_total_questions"]
            == requested * len(topics),
        "Invalid requested practice denominator.",
    )

    seen = set()
    actual_counts = Counter()

    for question in questions:

        _require(
            isinstance(question, dict)
            and set(question) == PRIVATE_FIELDS,
            "Invalid private question fields.",
        )

        question_id = _identifier(
            question["question_id"]
        )

        topic_id = _identifier(
            question["topic_id"]
        )

        _require(
            question_id not in seen,
            "Duplicate practice question.",
        )

        seen.add(question_id)

        _require(
            topic_id in topics,
            "Foreign practice question.",
        )

        actual_counts[topic_id] += 1

        for field in (
            "question",
            "option_a",
            "option_b",
            "option_c",
            "option_d",
            "explanation",
        ):

            _text(question[field])

        _require(
            question["correct"] in ("a", "b", "c", "d")
            and question["difficulty"] in DIFFICULTIES,
            "Invalid stored answer key or difficulty.",
        )

        expected = difficulties[topic_id]

        _require(
            expected is None
            or question["difficulty"] == expected,
            "Stored question difficulty mismatch.",
        )

    _require(
        dict(actual_counts) == assigned,
        "Actual per-topic assignment count mismatch.",
    )

    return assignment


def build_practice_assignment(
    learner_id,
    course_id,
    topic_ids,
    planning_mastery,
    questions_per_topic=2,
    difficulty="adaptive",
):

    _validate_request(
        learner_id,
        course_id,
        topic_ids,
        questions_per_topic,
        difficulty,
        planning_mastery,
    )

    scores = {
        topic_id: planning_mastery.get(topic_id)
        for topic_id in topic_ids
    }

    difficulties = {
        topic_id: _difficulty(
            difficulty, scores[topic_id]
        )
        for topic_id in topic_ids
    }

    bank = load_course_questions(course_id)

    groups = {}
    expected_rows = {}

    available_counts = {}
    assigned_counts = {}
    shortages = {}

    for topic_id in topic_ids:

        selected = difficulties[topic_id]

        available = [
            row
            for row in bank.values()
            if row.get("course") == course_id
            and row.get("topic") == topic_id
            and row.get("topic_id") == topic_id
            and (
                selected is None
                or row.get("difficulty") == selected
            )
        ]

        _require(
            bool(available),
            "No questions available at selected "
            "difficulty for topic: " + topic_id,
        )

        available_counts[topic_id] = len(available)

        expected_rows[topic_id] = (
            available[:questions_per_topic]
        )

        assigned_counts[topic_id] = len(
            expected_rows[topic_id]
        )

        shortages[topic_id] = (
            questions_per_topic
            - assigned_counts[topic_id]
        )

        groups.setdefault(
            selected, []
        ).append(topic_id)

    generated = {
        topic_id: []
        for topic_id in topic_ids
    }

    for selected, group in groups.items():

        if len(group) == 1:

            result = generate_topic_quiz(
                course_id=course_id,
                topic_id=group[0],
                num_questions=questions_per_topic,
                difficulty=selected,
            )

            scope_key = "topic_id"
            scope_value = group[0]

        else:

            result = generate_multi_topic_quiz(
                course_id=course_id,
                topic_ids=group,
                questions_per_topic=questions_per_topic,
                difficulty=selected,
            )

            scope_key = "topic_ids"
            scope_value = group

        expected = [
            row
            for topic_id in group
            for row in expected_rows[topic_id]
        ]

        _require(
            isinstance(result, dict)
            and result.get("course_id") == course_id
            and result.get(scope_key) == scope_value
            and result.get("difficulty") == selected
            and isinstance(result.get("questions"), list)
            and type(result.get("total_questions")) is int
            and result["total_questions"]
                == len(expected)
                == len(result["questions"]),
            "Original generator scope or count mismatch.",
        )

        # Legitimate shortages are accepted only when
        # the output matches the actual available bank.

        _require(
            result["questions"] == expected,
            "Original generator selection mismatch.",
        )

        for question in result["questions"]:

            topic_id = question["topic_id"]

            question_id = question["question_id"]

            _require(
                bank.get(question_id) == question,
                "Generated question bank mismatch.",
            )

            generated[topic_id].append(
                _snapshot(
                    question,
                    course_id,
                    topic_id,
                )
            )

    questions = [
        question
        for topic_id in topic_ids
        for question in generated[topic_id]
    ]

    assignment = {
        "snapshot_version": SNAPSHOT_VERSION,
        "learner_id": learner_id,
        "course_id": course_id,
        "topic_ids": list(topic_ids),
        "difficulty_mode": difficulty,
        "questions_per_topic": questions_per_topic,
        "topic_difficulties": difficulties,
        "planning_mastery": scores,
        "available_counts": available_counts,
        "assigned_counts": assigned_counts,
        "shortages": shortages,
        "requested_total_questions":
            len(topic_ids) * questions_per_topic,
        "total_questions": len(questions),
        "questions": questions,
    }

    validate_practice_assignment(assignment)

    return assignment


def public_practice_assignment(assignment):

    validate_practice_assignment(assignment)

    return {
        "course_id": assignment["course_id"],
        "topic_ids": list(assignment["topic_ids"]),
        "difficulty_mode": assignment["difficulty_mode"],
        "questions_per_topic":
            assignment["questions_per_topic"],
        "topic_difficulties": dict(
            assignment["topic_difficulties"]
        ),
        "available_counts": dict(
            assignment["available_counts"]
        ),
        "assigned_counts": dict(
            assignment["assigned_counts"]
        ),
        "shortages": dict(
            assignment["shortages"]
        ),
        "requested_total_questions":
            assignment["requested_total_questions"],
        "total_questions":
            assignment["total_questions"],
        "questions": [
            {
                field: question[field]
                for field in PUBLIC_FIELDS
            }
            for question in assignment["questions"]
        ],
    }


def evaluate_practice_assignment(assignment, answers):

    validate_practice_assignment(assignment)

    _require(
        isinstance(answers, dict),
        "Practice answers must be a dictionary.",
    )

    question_map = {
        question["question_id"]: question
        for question in assignment["questions"]
    }

    normalized = {}

    for question_id, option in answers.items():

        _require(
            question_id in question_map,
            "Unassigned practice question.",
        )

        _require(
            isinstance(option, str)
            and len(option) == 1
            and option.lower() in ("a", "b", "c", "d"),
            "Invalid practice answer option.",
        )

        normalized[question_id] = option.lower()

    _require(
        set(normalized) == set(question_map),
        "Answer every assigned practice question.",
    )

    topic_results = {}
    total_correct = 0
    wrong_ids = []

    for topic_id in assignment["topic_ids"]:

        questions = {
            question_id: question
            for question_id, question in question_map.items()
            if question["topic_id"] == topic_id
        }

        selected = {
            question_id: normalized[question_id]
            for question_id in questions
        }

        result = score_quiz(
            learner_id=assignment["learner_id"],
            topic=topic_id,
            answers=selected,
            questions=questions,
            attempt=1,
            course_id=assignment["course_id"],
            assigned_question_ids=list(questions),
        )

        _require(
            isinstance(result, dict),
            "Invalid original scorer result.",
        )

        correct = result.get("correct")
        total = result.get("total")
        wrong = result.get("wrong_question_ids")

        expected_wrong = {
            question_id
            for question_id, question in questions.items()
            if selected[question_id] != question["correct"]
        }

        _require(
            type(correct) is int
            and type(total) is int
            and total == len(questions)
            and 0 <= correct <= total
            and isinstance(wrong, list)
            and all(
                isinstance(qid, str)
                for qid in wrong
            )
            and len(set(wrong)) == len(wrong)
            and set(wrong) == expected_wrong
            and correct + len(wrong) == total
            and result.get("learner_id")
                == assignment["learner_id"]
            and result.get("course")
                == assignment["course_id"]
            and result.get("topic") == topic_id
            and type(result.get("attempt")) is int
            and result["attempt"] == 1
            and type(result.get("score_pct")) is int
            and result["score_pct"]
                == round(correct / total * 100),
            "Inconsistent original scorer output.",
        )

        total_correct += correct
        wrong_ids.extend(wrong)

        topic_results[topic_id] = {
            "correct": correct,
            "total": total,
            "percentage": round(
                correct / total * 100, 2
            ),
        }

    total = assignment["total_questions"]

    wrong_set = set(wrong_ids)

    return {
        "course_id": assignment["course_id"],
        "score": total_correct,
        "total_questions": total,
        "percentage": round(
            total_correct / total * 100, 2
        ),
        "topic_results": topic_results,
        "wrong_question_ids": wrong_ids,
        "review": [
            {
                **{
                    field: question[field]
                    for field in PUBLIC_FIELDS
                },
                "selected_option":
                    normalized[question_id],
                "correct_option": question["correct"],
                "is_correct":
                    question_id not in wrong_set,
                "explanation": question["explanation"],
            }
            for question_id, question
            in question_map.items()
        ],
    }
