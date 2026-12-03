from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.topic_mastery import TopicMastery


def update_topic_mastery(db: Session, user_id: int, topic_id: int, quiz_percentage: float, *, commit: bool=True):
    mastery = db.query(TopicMastery).filter(TopicMastery.user_id == user_id, TopicMastery.topic_id == topic_id).first()
    quiz_percentage = float(quiz_percentage)
    if not 0 <= quiz_percentage <= 100:
        raise ValueError('Quiz percentage must be between 0 and 100.')
    if not mastery:
        mastery = TopicMastery(user_id=user_id, topic_id=topic_id, mastery_score=round(quiz_percentage, 2), diagnostic_score=None, quiz_score_sum=quiz_percentage, quizzes_attempted=1, last_assessed_at=datetime.now(timezone.utc))
        db.add(mastery)
    else:
        mastery.quiz_score_sum = float(mastery.quiz_score_sum or 0.0) + quiz_percentage
        mastery.quizzes_attempted += 1
        quiz_average = mastery.quiz_score_sum / mastery.quizzes_attempted
        if mastery.diagnostic_score is not None:
            combined_score = (float(mastery.diagnostic_score) + quiz_average) / 2
        else:
            combined_score = quiz_average
        mastery.mastery_score = round(combined_score, 2)
        mastery.last_assessed_at = datetime.now(timezone.utc)
    if commit:
        try:
            db.commit()
            db.refresh(mastery)
        except Exception:
            db.rollback()
            raise
    else:
        db.flush()
    return mastery


def get_user_topic_mastery(
    db: Session,
    user_id: int,
    topic_id: int
):
    return db.query(TopicMastery).filter(
        TopicMastery.user_id == user_id,
        TopicMastery.topic_id == topic_id
    ).first()


def get_all_user_masteries(
    db: Session,
    user_id: int
):
    return db.query(TopicMastery).filter(
        TopicMastery.user_id == user_id
    ).all()
