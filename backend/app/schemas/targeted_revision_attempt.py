from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

from app.schemas.targeted_revision import RevisionTopicResponse


class RevisionAnswerSubmission(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question_id: str = Field(
        strict=True,
        min_length=1,
        max_length=100,
    )

    selected_option: str = Field(
        strict=True,
        min_length=1,
        max_length=1,
    )

    @field_validator("question_id")
    @classmethod
    def validate_question_id(cls, value: str) -> str:

        if not value or value != value.strip():
            raise ValueError("Invalid question identifier.")

        return value

    @field_validator("selected_option")
    @classmethod
    def validate_selected_option(cls, value: str) -> str:

        if value.lower() not in ("a", "b", "c", "d"):
            raise ValueError("Selected option must be a, b, c or d.")

        return value.lower()


class TargetedRevisionSubmitRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    answers: list[RevisionAnswerSubmission]

    @model_validator(mode="after")
    def validate_unique_questions(self):

        question_ids = [
            answer.question_id
            for answer in self.answers
        ]

        if len(question_ids) != len(set(question_ids)):
            raise ValueError("Duplicate submitted question identifier.")

        return self


class TargetedRevisionStartResponse(BaseModel):
    attempt_id: int | None = None
    course_id: str
    total_questions: int
    revision_topics: list[RevisionTopicResponse]
    message: str


class RevisionQuestionFeedback(BaseModel):
    question_id: str
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    difficulty: str
    source_topic_id: str
    topic_id: int
    selected_option: str | None
    correct_option: str
    is_correct: bool
    explanation: str


class RevisionTopicResult(BaseModel):
    source_topic_id: str
    topic_id: int
    score: int
    total_questions: int
    answered_questions: int
    skipped_questions: int
    percentage: float
    questions: list[RevisionQuestionFeedback]


class TargetedRevisionSubmitResponse(BaseModel):
    attempt_id: int
    score: int
    total_questions: int
    percentage: float
    topic_results: list[RevisionTopicResult]
    message: str
