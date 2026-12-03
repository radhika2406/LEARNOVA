from pydantic import BaseModel, Field


class RevisionAnswerSubmission(BaseModel):
    question_id: str
    selected_option: str = Field(
        min_length=1,
        max_length=1
    )


class TargetedRevisionSubmitRequest(BaseModel):
    answers: list[RevisionAnswerSubmission]


class TargetedRevisionStartResponse(BaseModel):
    attempt_id: int | None = None
    course_id: str
    total_questions: int
    revision_topics: list[dict]
    message: str


class TargetedRevisionSubmitResponse(BaseModel):
    attempt_id: int
    score: int
    total_questions: int
    percentage: float
    topic_results: list[dict]
    message: str
