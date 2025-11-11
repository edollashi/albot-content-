"""
Clean Models for Attendance & Grades System
Simple, clear, and tested models
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, timezone
import uuid


# ============ USER MODELS ============

class User(BaseModel):
    """User model for teacher, student, parent"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    first_name: str
    last_name: str
    email: str
    role: str  # "teacher", "student", "parent"
    password_hash: str = "demo_password"  # In production, use proper hashing
    
    # For students
    class_id: Optional[str] = None
    grade: Optional[str] = None
    
    # For parents
    children_ids: Optional[list] = []
    
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


# ============ CLASS MODELS ============

class Class(BaseModel):
    """Class/Classroom model"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    grade: str  # "2", "3", "4", etc.
    section: str  # "A", "B", "C"
    teacher_id: str
    teacher_name: str  # For easy display
    school_year: str  # "2024-2025"
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


# ============ ATTENDANCE MODELS ============

class Attendance(BaseModel):
    """Attendance record"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    student_id: str
    student_name: str  # For easy display
    class_id: str
    date: str  # "2025-11-11"
    status: str  # "present", "absent", "late", "excused"
    marked_by: str  # teacher_id
    notes: Optional[str] = None
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class AttendanceCreate(BaseModel):
    """Data for creating attendance"""
    student_id: str
    class_id: str
    date: str
    status: str
    notes: Optional[str] = None


# ============ GRADE MODELS ============

class Grade(BaseModel):
    """Grade record (1-5 scale)"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    student_id: str
    student_name: str  # For easy display
    class_id: str
    subject_id: str  # "math", "albanian", "science", etc.
    subject_name: str  # "Matematikë", "Gjuhë Shqipe", etc.
    grade_value: int = Field(ge=1, le=5)  # 1-5 validation
    grade_type: str  # "quiz", "test", "homework", "participation", "midterm", "final"
    description: Optional[str] = None  # "Kuizi i parë - Thyesat"
    date: str  # "2025-11-11"
    semester: int  # 1 or 2
    teacher_id: str
    notes: Optional[str] = None
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class GradeCreate(BaseModel):
    """Data for creating grade"""
    student_id: str
    class_id: str
    subject_id: str
    grade_value: int = Field(ge=1, le=5)
    grade_type: str
    description: Optional[str] = None
    date: str
    semester: int
    notes: Optional[str] = None


# ============ SUBJECT MAPPING ============

SUBJECTS = {
    "math": "Matematikë",
    "albanian": "Gjuhë Shqipe",
    "science": "Shkencë",
    "english": "Anglisht",
    "history": "Histori",
    "geography": "Gjeografi",
    "art": "Art",
    "music": "Muzikë",
    "pe": "Edukimi Fizik"
}


# ============ GRADE TYPE MAPPING ============

GRADE_TYPES = {
    "quiz": "Kuiz",
    "test": "Test",
    "homework": "Detyrë Shtëpie",
    "participation": "Pjesëmarrje",
    "midterm": "Provim Gjysmëvjetor",
    "final": "Provim Final"
}
