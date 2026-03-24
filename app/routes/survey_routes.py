from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.survey_schema import (
    SurveyCreate,
    SurveyResponse,
    SurveyUpdate,
    SurveyListResponse,
    QuestionCreate,
    QuestionResponse
)
from app.services.survey_service import SurveyService
from app.services.question_service import QuestionService
from app.services.option_service import OptionService
from typing import List

router = APIRouter(prefix="/surveys", tags=["surveys"])


@router.post("", response_model=SurveyResponse, status_code=status.HTTP_201_CREATED)
def create_survey(
    survey_data: SurveyCreate,
    db: Session = Depends(get_db)
):
    """Create a new survey with questions and options"""
    # Create survey
    survey = SurveyService.create_survey(
        db,
        title=survey_data.title,
        description=survey_data.description
    )
    
    # Create questions and options
    for q_data in survey_data.questions:
        question = QuestionService.create_question(
            db,
            survey_id=survey.id,
            question_text=q_data.question_text,
            order=q_data.order
        )
        
        # Create options for this question
        for o_data in q_data.options:
            OptionService.create_option(
                db,
                question_id=question.id,
                option_text=o_data.option_text,
                order=o_data.order
            )
    
    # Refresh to get all relationships
    db.refresh(survey)
    return survey


@router.get("", response_model=List[SurveyListResponse])
def list_surveys(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """List all surveys with pagination"""
    surveys = SurveyService.list_surveys(db, skip=skip, limit=limit)
    return surveys


@router.get("/{survey_id}", response_model=SurveyResponse)
def get_survey(
    survey_id: int,
    db: Session = Depends(get_db)
):
    """Get survey with all questions and options"""
    survey = SurveyService.get_survey_by_id(db, survey_id)
    if not survey:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Survey with id {survey_id} not found"
        )
    return survey


@router.put("/{survey_id}", response_model=SurveyResponse)
def update_survey(
    survey_id: int,
    survey_data: SurveyUpdate,
    db: Session = Depends(get_db)
):
    """Update survey details"""
    survey = SurveyService.update_survey(
        db,
        survey_id=survey_id,
        title=survey_data.title,
        description=survey_data.description
    )
    if not survey:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Survey with id {survey_id} not found"
        )
    db.refresh(survey)
    return survey


@router.delete("/{survey_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_survey(
    survey_id: int,
    db: Session = Depends(get_db)
):
    """Delete survey and all associated data"""
    deleted = SurveyService.delete_survey(db, survey_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Survey with id {survey_id} not found"
        )


@router.get("/{survey_id}/stats")
def get_survey_stats(
    survey_id: int,
    db: Session = Depends(get_db)
):
    """Get survey statistics"""
    stats = SurveyService.get_survey_stats(db, survey_id)
    if not stats:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Survey with id {survey_id} not found"
        )
    return stats


@router.post("/{survey_id}/questions", response_model=QuestionResponse, status_code=status.HTTP_201_CREATED)
def create_question(
    survey_id: int,
    question_data: QuestionCreate,
    db: Session = Depends(get_db)
):
    """Create a question for a survey"""
    # Verify survey exists
    survey = SurveyService.get_survey_by_id(db, survey_id)
    if not survey:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Survey with id {survey_id} not found"
        )
    
    # Create question
    question = QuestionService.create_question(
        db,
        survey_id=survey_id,
        question_text=question_data.question_text,
        order=question_data.order
    )
    
    # Create options
    for o_data in question_data.options:
        OptionService.create_option(
            db,
            question_id=question.id,
            option_text=o_data.option_text,
            order=o_data.order
        )
    
    db.refresh(question)
    return question


@router.get("/{survey_id}/questions", response_model=List[QuestionResponse])
def get_survey_questions(
    survey_id: int,
    db: Session = Depends(get_db)
):
    """Get all questions for a survey"""
    # Verify survey exists
    survey = SurveyService.get_survey_by_id(db, survey_id)
    if not survey:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Survey with id {survey_id} not found"
        )
    
    return QuestionService.get_questions_by_survey(db, survey_id)
