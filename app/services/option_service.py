from sqlalchemy.orm import Session
from app.repositories.option_repository import OptionRepository
from app.models.option import Option
from typing import List, Optional


class OptionService:
    """Service layer for option business logic"""

    @staticmethod
    def create_option(
        db: Session,
        question_id: int,
        option_text: str,
        order: int = 0
    ) -> Option:
        """Create a new option for a question"""
        option_data = {
            "question_id": question_id,
            "option_text": option_text,
            "order": order
        }
        return OptionRepository.create(db, option_data)

    @staticmethod
    def get_option_by_id(db: Session, option_id: int) -> Optional[Option]:
        """Get option by ID"""
        return OptionRepository.get_by_id(db, option_id)

    @staticmethod
    def get_options_by_question(db: Session, question_id: int) -> List[Option]:
        """Get all options for a question"""
        return OptionRepository.get_by_question_id(db, question_id)

    @staticmethod
    def update_option(
        db: Session,
        option_id: int,
        option_text: Optional[str] = None,
        order: Optional[int] = None
    ) -> Optional[Option]:
        """Update option details"""
        update_data = {}
        if option_text is not None:
            update_data["option_text"] = option_text
        if order is not None:
            update_data["order"] = order
        
        return OptionRepository.update(db, option_id, update_data)

    @staticmethod
    def delete_option(db: Session, option_id: int) -> bool:
        """Delete option"""
        return OptionRepository.delete(db, option_id)

    @staticmethod
    def bulk_create_options(
        db: Session,
        question_id: int,
        options: List[dict]
    ) -> List[Option]:
        """Create multiple options for a question"""
        created_options = []
        for idx, option_data in enumerate(options):
            option_data["question_id"] = question_id
            if "order" not in option_data:
                option_data["order"] = idx
            created_options.append(OptionRepository.create(db, option_data))
        return created_options
