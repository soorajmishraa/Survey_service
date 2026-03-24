from sqlalchemy.orm import Session
from app.models.question import Question
from typing import List, Optional


class QuestionRepository:
    """Repository for Question model operations"""

    @staticmethod
    def create(db: Session, question_data: dict) -> Question:
        """Create a new question"""
        question = Question(**question_data)
        db.add(question)
        db.commit()
        db.refresh(question)
        return question

    @staticmethod
    def get_by_id(db: Session, question_id: int) -> Optional[Question]:
        """Get question by ID"""
        return db.query(Question).filter(Question.id == question_id).first()

    @staticmethod
    def get_by_survey_id(db: Session, survey_id: int) -> List[Question]:
        """Get all questions for a survey"""
        return db.query(Question).filter(Question.survey_id == survey_id).order_by(Question.order).all()

    @staticmethod
    def update(db: Session, question_id: int, question_data: dict) -> Optional[Question]:
        """Update question"""
        question = db.query(Question).filter(Question.id == question_id).first()
        if question:
            for key, value in question_data.items():
                if value is not None:
                    setattr(question, key, value)
            db.commit()
            db.refresh(question)
        return question

    @staticmethod
    def delete(db: Session, question_id: int) -> bool:
        """Delete question"""
        question = db.query(Question).filter(Question.id == question_id).first()
        if question:
            db.delete(question)
            db.commit()
            return True
        return False

    @staticmethod
    def count_by_survey(db: Session, survey_id: int) -> int:
        """Get total questions count for a survey"""
        return db.query(Question).filter(Question.survey_id == survey_id).count()
