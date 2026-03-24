from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.survey_schema import OptionResponse, OptionUpdate
from app.services.option_service import OptionService

router = APIRouter(prefix="/options", tags=["options"])


@router.get("/{option_id}", response_model=OptionResponse)
def get_option(
    option_id: int,
    db: Session = Depends(get_db)
):
    """Get option by ID"""
    option = OptionService.get_option_by_id(db, option_id)
    if not option:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Option with id {option_id} not found"
        )
    return option


@router.put("/{option_id}", response_model=OptionResponse)
def update_option(
    option_id: int,
    option_data: OptionUpdate,
    db: Session = Depends(get_db)
):
    """Update option details"""
    option = OptionService.update_option(
        db,
        option_id=option_id,
        option_text=option_data.option_text,
        order=option_data.order
    )
    if not option:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Option with id {option_id} not found"
        )
    db.refresh(option)
    return option


@router.delete("/{option_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_option(
    option_id: int,
    db: Session = Depends(get_db)
):
    """Delete option"""
    deleted = OptionService.delete_option(db, option_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Option with id {option_id} not found"
        )
