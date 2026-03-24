from sqlalchemy.orm import Session
from app.repositories.question_repository import QuestionRepository
from app.repositories.option_repository import OptionRepository
from app.models.question import Question
from typing import List, Optional


class QuestionService:
    """Service layer for question business logic"""

    @staticmethod
    def create_question(
        db: Session,
        survey_id: int,
        question_text: str,
        order: int = 0
    ) -> Question:
        """Create a new question for a survey"""
        question_data = {
            "survey_id": survey_id,
            "question_text": question_text,
            "order": order
        }
        return QuestionRepository.create(db, question_data)

    @staticmethod
    def get_question_by_id(db: Session, question_id: int) -> Optional[Question]:
        """Get question with all its options"""
        question = QuestionRepository.get_by_id(db, question_id)
        if question:
            # Options are eagerly loaded via relationships
            return question
        return None

    @staticmethod
    def get_questions_by_survey(db: Session, survey_id: int) -> List[Question]:
        """Get all questions for a survey"""
        return QuestionRepository.get_by_survey_id(db, survey_id)

    @staticmethod
    def update_question(
        db: Session,
        question_id: int,
        question_text: Optional[str] = None,
        order: Optional[int] = None
    ) -> Optional[Question]:
        """Update question details"""
        update_data = {}
        if question_text is not None:
            update_data["question_text"] = question_text
        if order is not None:
            update_data["order"] = order
        
        return QuestionRepository.update(db, question_id, update_data)

    @staticmethod
    def delete_question(db: Session, question_id: int) -> bool:
        """Delete question and all associated options"""
        return QuestionRepository.delete(db, question_id)

    @staticmethod
    def get_question_stats(db: Session, question_id: int) -> dict:
        """Get question statistics"""
        question = QuestionRepository.get_by_id(db, question_id)
        if not question:
            return None
        
        option_count = OptionRepository.count_by_question(db, question_id)
        
        return {
            "question_id": question_id,
            "question_text": question.question_text,
            "survey_id": question.survey_id,
            "option_count": option_count,
            "created_at": question.created_at,
            "updated_at": question.updated_at
        }
