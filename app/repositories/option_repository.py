from sqlalchemy.orm import Session
from app.models.option import Option
from typing import List, Optional


class OptionRepository:
    """Repository for Option model operations"""

    @staticmethod
    def create(db: Session, option_data: dict) -> Option:
        """Create a new option"""
        option = Option(**option_data)
        db.add(option)
        db.commit()
        db.refresh(option)
        return option

    @staticmethod
    def get_by_id(db: Session, option_id: int) -> Optional[Option]:
        """Get option by ID"""
        return db.query(Option).filter(Option.id == option_id).first()

    @staticmethod
    def get_by_question_id(db: Session, question_id: int) -> List[Option]:
        """Get all options for a question"""
        return db.query(Option).filter(Option.question_id == question_id).order_by(Option.order).all()

    @staticmethod
    def update(db: Session, option_id: int, option_data: dict) -> Optional[Option]:
        """Update option"""
        option = db.query(Option).filter(Option.id == option_id).first()
        if option:
            for key, value in option_data.items():
                if value is not None:
                    setattr(option, key, value)
            db.commit()
            db.refresh(option)
        return option

    @staticmethod
    def delete(db: Session, option_id: int) -> bool:
        """Delete option"""
        option = db.query(Option).filter(Option.id == option_id).first()
        if option:
            db.delete(option)
            db.commit()
            return True
        return False

    @staticmethod
    def count_by_question(db: Session, question_id: int) -> int:
        """Get total options count for a question"""
        return db.query(Option).filter(Option.question_id == question_id).count()
