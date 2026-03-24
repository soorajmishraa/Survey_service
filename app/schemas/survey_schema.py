from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class OptionBase(BaseModel):
    option_text: str
    order: int = 0


class OptionCreate(OptionBase):
    pass


class OptionUpdate(BaseModel):
    option_text: Optional[str] = None
    order: Optional[int] = None


class OptionResponse(OptionBase):
    id: int
    question_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class QuestionBase(BaseModel):
    question_text: str
    order: int = 0


class QuestionCreate(QuestionBase):
    options: List[OptionCreate] = []


class QuestionUpdate(BaseModel):
    question_text: Optional[str] = None
    order: Optional[int] = None


class QuestionResponse(QuestionBase):
    id: int
    survey_id: int
    options: List[OptionResponse] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class SurveyBase(BaseModel):
    title: str
    description: Optional[str] = None


class SurveyCreate(SurveyBase):
    questions: List[QuestionCreate] = []


class SurveyUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None


class SurveyResponse(SurveyBase):
    id: int
    questions: List[QuestionResponse] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class SurveyListResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
