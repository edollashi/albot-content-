"""Pydantic models for certificate generation"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class CertificateRequest(BaseModel):
    """Request model for certificate generation"""
    student_name: str = Field(..., min_length=1, max_length=200)
    quiz_title: str = Field(..., min_length=1, max_length=200)
    score: float = Field(..., ge=0, le=100)
    organization_name: str = Field(default="ALBOT EDU", max_length=200)
    completion_date: Optional[datetime] = None

    class Config:
        json_schema_extra = {
            "example": {
                "student_name": "Aldi Demiri",
                "quiz_title": "Mbledhja deri në 20",
                "score": 95.0,
                "organization_name": "ALBOT EDU",
                "completion_date": "2024-11-13T14:30:00"
            }
        }

class CertificateResponse(BaseModel):
    """Response model for certificate generation"""
    success: bool
    message: str
    filename: str
