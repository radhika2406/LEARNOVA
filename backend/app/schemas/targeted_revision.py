from pydantic import BaseModel


class RevisionQuestionResponse(BaseModel):
    question_id: str
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    difficulty: str


class RevisionTopicResponse(BaseModel):
    topic_id: str
    mastery_score: float
    difficulty: str
    reason: str
    total_questions: int
    questions: list[RevisionQuestionResponse]


class TargetedRevisionResponse(BaseModel):
    learner_id: str | None
    course_id: str
    revision_required: bool
    total_questions: int
    total_topics: int
    revision_topics: list[RevisionTopicResponse]
    message: str
