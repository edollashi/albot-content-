"""
Authentication Models
Login, Register, Token models
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class LoginRequest(BaseModel):
    """Login request"""
    email: EmailStr
    password: str


class RegisterRequest(BaseModel):
    """Register request"""
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    role: str = Field(default="student")  # "teacher", "student", "parent"
    
    # For students
    class_id: Optional[str] = None
    grade: Optional[str] = None
    
    # For parents
    children_ids: Optional[list] = []


class TokenResponse(BaseModel):
    """Token response"""
    access_token: str
    token_type: str = "bearer"
    user: dict


class PasswordChangeRequest(BaseModel):
    """Password change request"""
    old_password: str
    new_password: str
