from sqlalchemy.orm import Session
from app.repositories.survey_repository import SurveyRepository
from app.repositories.question_repository import QuestionRepository
from app.models.survey import Survey
from typing import List, Optional


class SurveyService:
    """Service layer for survey business logic"""

    @staticmethod
    def create_survey(db: Session, title: str, description: Optional[str] = None) -> Survey:
        """Create a new survey"""
        survey_data = {"title": title, "description": description}
        return SurveyRepository.create(db, survey_data)

    @staticmethod
    def get_survey_by_id(db: Session, survey_id: int) -> Optional[Survey]:
        """Get survey with all its questions and options"""
        survey = SurveyRepository.get_by_id(db, survey_id)
        if survey:
            # Questions and options are eagerly loaded via relationships
            return survey
        return None

    @staticmethod
    def list_surveys(db: Session, skip: int = 0, limit: int = 10) -> List[Survey]:
        """List all surveys"""
        return SurveyRepository.get_all(db, skip, limit)

    @staticmethod
    def update_survey(
        db: Session,
        survey_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Optional[Survey]:
        """Update survey details"""
        update_data = {}
        if title is not None:
            update_data["title"] = title
        if description is not None:
            update_data["description"] = description
        
        return SurveyRepository.update(db, survey_id, update_data)

    @staticmethod
    def delete_survey(db: Session, survey_id: int) -> bool:
        """Delete survey and all associated questions and options"""
        return SurveyRepository.delete(db, survey_id)

    @staticmethod
    def get_survey_stats(db: Session, survey_id: int) -> dict:
        """Get survey statistics"""
        survey = SurveyRepository.get_by_id(db, survey_id)
        if not survey:
            return None
        
        question_count = QuestionRepository.count_by_survey_id(db, survey_id)
        
        return {
            "survey_id": survey_id,
            "title": survey.title,
            "question_count": question_count,
            "created_at": survey.created_at,
            "updated_at": survey.updated_at
        }
