from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.survey_schema import (
    QuestionUpdate,
    QuestionResponse,
    OptionResponse,
    OptionCreate,
    OptionUpdate
)
from app.services.question_service import QuestionService
from app.services.option_service import OptionService
from typing import List

router = APIRouter(prefix="/questions", tags=["questions"])


@router.get("/{question_id}", response_model=QuestionResponse)
def get_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    """Get question with all its options"""
    question = QuestionService.get_question_by_id(db, question_id)
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    return question


@router.put("/{question_id}", response_model=QuestionResponse)
def update_question(
    question_id: int,
    question_data: QuestionUpdate,
    db: Session = Depends(get_db)
):
    """Update question details"""
    question = QuestionService.update_question(
        db,
        question_id=question_id,
        question_text=question_data.question_text,
        order=question_data.order
    )
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    db.refresh(question)
    return question


@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    """Delete question and all associated options"""
    deleted = QuestionService.delete_question(db, question_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )


@router.get("/{question_id}/stats")
def get_question_stats(
    question_id: int,
    db: Session = Depends(get_db)
):
    """Get question statistics"""
    stats = QuestionService.get_question_stats(db, question_id)
    if not stats:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    return stats


@router.get("/{question_id}/options", response_model=List[OptionResponse])
def get_question_options(
    question_id: int,
    db: Session = Depends(get_db)
):
    """Get all options for a question"""
    # Verify question exists
    question = QuestionService.get_question_by_id(db, question_id)
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    
    return OptionService.get_options_by_question(db, question_id)


@router.post("/{question_id}/options", response_model=OptionResponse, status_code=status.HTTP_201_CREATED)
def create_option(
    question_id: int,
    option_data: OptionCreate,
    db: Session = Depends(get_db)
):
    """Create an option for a question"""
    # Verify question exists
    question = QuestionService.get_question_by_id(db, question_id)
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    
    option = OptionService.create_option(
        db,
        question_id=question_id,
        option_text=option_data.option_text,
        order=option_data.order
    )
    return option
