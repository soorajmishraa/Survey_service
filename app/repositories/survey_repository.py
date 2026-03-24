from sqlalchemy.orm import Session
from app.models.survey import Survey
from typing import List, Optional


class SurveyRepository:
    """Repository for Survey model operations"""

    @staticmethod
    def create(db: Session, survey_data: dict) -> Survey:
        """Create a new survey"""
        survey = Survey(**survey_data)
        db.add(survey)
        db.commit()
        db.refresh(survey)
        return survey

    @staticmethod
    def get_by_id(db: Session, survey_id: int) -> Optional[Survey]:
        """Get survey by ID"""
        return db.query(Survey).filter(Survey.id == survey_id).first()

    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 10) -> List[Survey]:
        """Get all surveys with pagination"""
        return db.query(Survey).offset(skip).limit(limit).all()

    @staticmethod
    def update(db: Session, survey_id: int, survey_data: dict) -> Optional[Survey]:
        """Update survey"""
        survey = db.query(Survey).filter(Survey.id == survey_id).first()
        if survey:
            for key, value in survey_data.items():
                if value is not None:
                    setattr(survey, key, value)
            db.commit()
            db.refresh(survey)
        return survey

    @staticmethod
    def delete(db: Session, survey_id: int) -> bool:
        """Delete survey"""
        survey = db.query(Survey).filter(Survey.id == survey_id).first()
        if survey:
            db.delete(survey)
            db.commit()
            return True
        return False

    @staticmethod
    def count(db: Session) -> int:
        """Get total surveys count"""
        return db.query(Survey).count()
