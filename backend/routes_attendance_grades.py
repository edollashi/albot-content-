"""
Clean API Routes for Attendance & Grades System
Simple, clear, and tested endpoints
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from typing import List, Optional
from models_attendance_grades import (
    User, Class, 
    Attendance, AttendanceCreate,
    Grade, GradeCreate,
    SUBJECTS, GRADE_TYPES
)
from motor.motor_asyncio import AsyncIOMotorClient
import os
import io
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill

# Router
router = APIRouter(prefix="/api/attendance-grades", tags=["Attendance & Grades"])

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
db = client["albot_edu"]


# ============ USER ENDPOINTS ============

@router.get("/users/{user_id}", response_model=User)
async def get_user(user_id: str):
    """Get user by ID"""
    user = await db.users_clean.find_one({"id": user_id}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/teachers", response_model=List[User])
async def get_teachers():
    """Get all teachers"""
    teachers = await db.users_clean.find({"role": "teacher"}, {"_id": 0}).to_list(100)
    return teachers


@router.get("/students", response_model=List[User])
async def get_students(class_id: Optional[str] = None):
    """Get students, optionally filtered by class"""
    query = {"role": "student"}
    if class_id:
        query["class_id"] = class_id
    
    students = await db.users_clean.find(query, {"_id": 0}).to_list(1000)
    return students


@router.get("/parents", response_model=List[User])
async def get_parents():
    """Get all parents"""
    parents = await db.users_clean.find({"role": "parent"}, {"_id": 0}).to_list(100)
    return parents


# ============ CLASS ENDPOINTS ============

@router.get("/classes", response_model=List[Class])
async def get_classes(teacher_id: Optional[str] = None):
    """Get classes, optionally filtered by teacher"""
    query = {}
    if teacher_id:
        query["teacher_id"] = teacher_id
    
    classes = await db.classes_clean.find(query, {"_id": 0}).to_list(100)
    return classes


@router.get("/classes/{class_id}", response_model=Class)
async def get_class(class_id: str):
    """Get class by ID"""
    classroom = await db.classes_clean.find_one({"id": class_id}, {"_id": 0})
    if not classroom:
        raise HTTPException(status_code=404, detail="Class not found")
    return classroom


# ============ ATTENDANCE ENDPOINTS ============

@router.post("/attendance", response_model=Attendance)
async def create_attendance(attendance_data: AttendanceCreate, teacher_id: str):
    """Create or update attendance record"""
    # Get student info for display
    student = await db.users_clean.find_one({"id": attendance_data.student_id}, {"_id": 0})
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    student_name = f"{student['first_name']} {student['last_name']}".strip()
    
    # Check if attendance already exists for this date
    existing = await db.attendance_clean.find_one({
        "student_id": attendance_data.student_id,
        "class_id": attendance_data.class_id,
        "date": attendance_data.date
    })
    
    attendance = Attendance(
        student_id=attendance_data.student_id,
        student_name=student_name,
        class_id=attendance_data.class_id,
        date=attendance_data.date,
        status=attendance_data.status,
        marked_by=teacher_id,
        notes=attendance_data.notes
    )
    
    attendance_dict = attendance.model_dump()
    
    if existing:
        # Update existing
        attendance_dict["id"] = existing["id"]
        await db.attendance_clean.update_one(
            {"id": existing["id"]},
            {"$set": attendance_dict}
        )
    else:
        # Create new
        await db.attendance_clean.insert_one(attendance_dict)
    
    return attendance


@router.get("/attendance", response_model=List[Attendance])
async def get_attendance(
    class_id: Optional[str] = None,
    student_id: Optional[str] = None,
    date: Optional[str] = None
):
    """Get attendance records with filters"""
    query = {}
    if class_id:
        query["class_id"] = class_id
    if student_id:
        query["student_id"] = student_id
    if date:
        query["date"] = date
    
    records = await db.attendance_clean.find(query, {"_id": 0}).to_list(1000)
    return records


# ============ GRADE ENDPOINTS ============

@router.post("/grades", response_model=Grade)
async def create_grade(grade_data: GradeCreate, teacher_id: str):
    """Create grade record"""
    # Get student info
    student = await db.users_clean.find_one({"id": grade_data.student_id}, {"_id": 0})
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    student_name = f"{student['first_name']} {student['last_name']}".strip()
    subject_name = SUBJECTS.get(grade_data.subject_id, grade_data.subject_id)
    
    grade = Grade(
        student_id=grade_data.student_id,
        student_name=student_name,
        class_id=grade_data.class_id,
        subject_id=grade_data.subject_id,
        subject_name=subject_name,
        grade_value=grade_data.grade_value,
        grade_type=grade_data.grade_type,
        description=grade_data.description,
        date=grade_data.date,
        semester=grade_data.semester,
        teacher_id=teacher_id,
        notes=grade_data.notes
    )
    
    grade_dict = grade.model_dump()
    await db.grades_clean.insert_one(grade_dict)
    
    return grade


@router.get("/grades", response_model=List[Grade])
async def get_grades(
    class_id: Optional[str] = None,
    student_id: Optional[str] = None,
    subject_id: Optional[str] = None,
    semester: Optional[int] = None
):
    """Get grades with filters"""
    query = {}
    if class_id:
        query["class_id"] = class_id
    if student_id:
        query["student_id"] = student_id
    if subject_id:
        query["subject_id"] = subject_id
    if semester:
        query["semester"] = semester
    
    grades = await db.grades_clean.find(query, {"_id": 0}).to_list(1000)
    return grades


# ============ UTILITY ENDPOINTS ============

@router.get("/subjects")
async def get_subjects():
    """Get all subjects"""
    return SUBJECTS


@router.get("/grade-types")
async def get_grade_types():
    """Get all grade types"""
    return GRADE_TYPES


@router.get("/stats/class/{class_id}")
async def get_class_stats(class_id: str):
    """Get statistics for a class"""
    # Count students
    student_count = await db.users_clean.count_documents({
        "role": "student",
        "class_id": class_id
    })
    
    # Count attendance records
    attendance_count = await db.attendance_clean.count_documents({
        "class_id": class_id
    })
    
    # Count grades
    grade_count = await db.grades_clean.count_documents({
        "class_id": class_id
    })
    
    return {
        "class_id": class_id,
        "student_count": student_count,
        "attendance_records": attendance_count,
        "grade_records": grade_count
    }
