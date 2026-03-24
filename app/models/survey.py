from sqlalchemy import Column, Integer, String, Text, DateTime, func
from app.database import Base
from datetime import datetime


class Survey(Base):
    """Survey model"""
    __tablename__ = "surveys"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self):
        return f"<Survey(id={self.id}, title='{self.title}')>"
