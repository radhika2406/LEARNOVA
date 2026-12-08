"""Authenticated adaptive practice requests."""

from typing import Annotated, Literal

from pydantic import (
    BaseModel, ConfigDict, Field,
    StringConstraints, StrictInt,
)


TopicIdentifier = Annotated[
    str,
    StringConstraints(
        strict=True,
        min_length=1,
        max_length=100,
        pattern=r"^[A-Za-z0-9_]+$",
    ),
]

QuestionIdentifier = Annotated[
    str,
    StringConstraints(
        strict=True,
        min_length=1,
        max_length=100,
    ),
]


class PracticeStartRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    topic_ids: list[TopicIdentifier] = Field(
        min_length=1,
        max_length=16,
    )

    questions_per_topic: StrictInt = Field(
        default=2,
        ge=1,
        le=6,
    )

    difficulty: Literal[
        "adaptive",
        "mixed",
        "easy",
        "medium",
        "hard",
    ] = "adaptive"


class PracticeAnswer(BaseModel):

    model_config = ConfigDict(extra="forbid")

    question_id: QuestionIdentifier

    selected_option: Literal[
        "A", "B", "C", "D",
        "a", "b", "c", "d",
    ]


class PracticeSubmitRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    answers: list[PracticeAnswer] = Field(
        min_length=1,
        max_length=96,
    )


class PracticeExplainRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    question_id: QuestionIdentifier
