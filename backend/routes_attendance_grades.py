"""
Clean API Routes for Attendance & Grades System
Simple, clear, and tested endpoints
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from typing import List, Optional
from datetime import datetime, timezone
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
from email_service import email_service

# Router
router = APIRouter(prefix="/api/attendance-grades", tags=["Attendance & Grades"])

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get("DB_NAME", "albot_edu")
db = client[DB_NAME]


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
    
    # 📧 Send email notification if student is absent
    if attendance_data.status == "Absent":
        # Get parent info
        parent = await db.users_clean.find_one({
            "role": "parent",
            "children_ids": {"$in": [attendance_data.student_id]}
        }, {"_id": 0})
        
        if parent:
            parent_name = f"{parent.get('first_name', '')} {parent.get('last_name', '')}".strip()
            parent_email = parent.get('email', '')
            
            # Get teacher name
            teacher = await db.users_clean.find_one({"id": teacher_id}, {"_id": 0})
            teacher_name = f"{teacher.get('first_name', '')} {teacher.get('last_name', '')}".strip() if teacher else "Mësuesi/ja"
            
            # Send email
            email_service.send_absence_notification(
                parent_email=parent_email,
                parent_name=parent_name,
                student_name=student_name,
                date=attendance_data.date,
                marked_by=teacher_name
            )
    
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
    
    # 📧 Send email notification if grade is low (1 or 2)
    if grade_data.grade_value in [1, 2]:
        # Get parent info
        parent = await db.users_clean.find_one({
            "role": "parent",
            "children_ids": {"$in": [grade_data.student_id]}
        }, {"_id": 0})
        
        if parent:
            parent_name = f"{parent.get('first_name', '')} {parent.get('last_name', '')}".strip()
            parent_email = parent.get('email', '')
            
            # Send email
            email_service.send_low_grade_notification(
                parent_email=parent_email,
                parent_name=parent_name,
                student_name=student_name,
                subject_name=subject_name,
                grade_value=grade_data.grade_value,
                date=grade_data.date,
                description=grade_data.description
            )
    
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



# ============ EXCEL EXPORT ENDPOINT ============

@router.get("/export/excel/{class_id}")
async def export_class_data_to_excel(class_id: str):
    """Export attendance and grades for a class to Excel"""
    
    # Get class info
    classroom = await db.classes_clean.find_one({"id": class_id}, {"_id": 0})
    if not classroom:
        raise HTTPException(status_code=404, detail="Class not found")
    
    # Get students in class
    students = await db.users_clean.find(
        {"role": "student", "class_id": class_id},
        {"_id": 0}
    ).sort("last_name", 1).to_list(1000)
    
    # Get all attendance for class
    attendance_records = await db.attendance_clean.find(
        {"class_id": class_id},
        {"_id": 0}
    ).sort("date", -1).to_list(10000)
    
    # Get all grades for class
    grade_records = await db.grades_clean.find(
        {"class_id": class_id},
        {"_id": 0}
    ).sort("date", -1).to_list(10000)
    
    # Create Excel workbook
    wb = Workbook()
    
    # ===== SHEET 1: Students =====
    ws_students = wb.active
    ws_students.title = "Studentët"
    
    # Header
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    
    headers_students = ["Nr", "Emri", "Mbiemri", "Email", "Ditëlindja"]
    for col_num, header in enumerate(headers_students, 1):
        cell = ws_students.cell(row=1, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Data
    for row_num, student in enumerate(students, 2):
        ws_students.cell(row=row_num, column=1, value=row_num-1)
        ws_students.cell(row=row_num, column=2, value=student.get("first_name", ""))
        ws_students.cell(row=row_num, column=3, value=student.get("last_name", ""))
        ws_students.cell(row=row_num, column=4, value=student.get("email", ""))
        ws_students.cell(row=row_num, column=5, value=student.get("date_of_birth", ""))
    
    # Adjust column widths
    ws_students.column_dimensions['A'].width = 8
    ws_students.column_dimensions['B'].width = 15
    ws_students.column_dimensions['C'].width = 15
    ws_students.column_dimensions['D'].width = 30
    ws_students.column_dimensions['E'].width = 15
    
    # ===== SHEET 2: Attendance =====
    ws_attendance = wb.create_sheet("Mungesat")
    
    headers_attendance = ["Data", "Studenti", "Statusi", "Shënuar nga", "Shënime"]
    for col_num, header in enumerate(headers_attendance, 1):
        cell = ws_attendance.cell(row=1, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Data
    status_colors = {
        "Present": "C6EFCE",  # Green
        "Absent": "FFC7CE",   # Red
        "Late": "FFEB9C",     # Yellow
        "Excused": "BDD7EE"   # Blue
    }
    
    for row_num, record in enumerate(attendance_records, 2):
        ws_attendance.cell(row=row_num, column=1, value=record.get("date", ""))
        ws_attendance.cell(row=row_num, column=2, value=record.get("student_name", ""))
        
        status_cell = ws_attendance.cell(row=row_num, column=3, value=record.get("status", ""))
        status = record.get("status", "")
        if status in status_colors:
            status_cell.fill = PatternFill(start_color=status_colors[status], 
                                         end_color=status_colors[status], 
                                         fill_type="solid")
        
        ws_attendance.cell(row=row_num, column=4, value=record.get("marked_by", ""))
        ws_attendance.cell(row=row_num, column=5, value=record.get("notes", ""))
    
    # Adjust column widths
    ws_attendance.column_dimensions['A'].width = 12
    ws_attendance.column_dimensions['B'].width = 20
    ws_attendance.column_dimensions['C'].width = 12
    ws_attendance.column_dimensions['D'].width = 20
    ws_attendance.column_dimensions['E'].width = 30
    
    # ===== SHEET 3: Grades =====
    ws_grades = wb.create_sheet("Notat")
    
    headers_grades = ["Data", "Studenti", "Lënda", "Nota", "Lloji", "Përshkrimi", "Semestri"]
    for col_num, header in enumerate(headers_grades, 1):
        cell = ws_grades.cell(row=1, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Data
    grade_colors = {
        5: "C6EFCE",  # Green - Excellent
        4: "BDD7EE",  # Blue - Good
        3: "FFEB9C",  # Yellow - Average
        2: "FFC7CE",  # Red - Below average
        1: "FF0000"   # Dark red - Fail
    }
    
    for row_num, record in enumerate(grade_records, 2):
        ws_grades.cell(row=row_num, column=1, value=record.get("date", ""))
        ws_grades.cell(row=row_num, column=2, value=record.get("student_name", ""))
        ws_grades.cell(row=row_num, column=3, value=record.get("subject_name", ""))
        
        grade_cell = ws_grades.cell(row=row_num, column=4, value=record.get("grade_value", ""))
        grade_value = record.get("grade_value")
        if grade_value in grade_colors:
            grade_cell.fill = PatternFill(start_color=grade_colors[grade_value], 
                                         end_color=grade_colors[grade_value], 
                                         fill_type="solid")
            if grade_value == 1:
                grade_cell.font = Font(color="FFFFFF", bold=True)
        
        ws_grades.cell(row=row_num, column=5, value=record.get("grade_type", ""))
        ws_grades.cell(row=row_num, column=6, value=record.get("description", ""))
        ws_grades.cell(row=row_num, column=7, value=record.get("semester", ""))
    
    # Adjust column widths
    ws_grades.column_dimensions['A'].width = 12
    ws_grades.column_dimensions['B'].width = 20
    ws_grades.column_dimensions['C'].width = 18
    ws_grades.column_dimensions['D'].width = 8
    ws_grades.column_dimensions['E'].width = 15
    ws_grades.column_dimensions['F'].width = 25
    ws_grades.column_dimensions['G'].width = 10
    
    # ===== SHEET 4: Summary =====
    ws_summary = wb.create_sheet("Përmbledhje")
    
    # Title
    class_name = f"{classroom.get('grade', '')}{classroom.get('section', '')}"
    ws_summary.cell(row=1, column=1, value=f"Raporti i Klasës: {class_name}")
    ws_summary.cell(row=1, column=1).font = Font(bold=True, size=16)
    
    ws_summary.cell(row=2, column=1, value=f"Mësues: {classroom.get('teacher_name', 'N/A')}")
    ws_summary.cell(row=3, column=1, value=f"Data: {datetime.now(timezone.utc).strftime('%Y-%m-%d')}")
    
    # Statistics
    ws_summary.cell(row=5, column=1, value="Statistika:").font = Font(bold=True, size=12)
    ws_summary.cell(row=6, column=1, value=f"Total studentë: {len(students)}")
    ws_summary.cell(row=7, column=1, value=f"Total regjistra mungese: {len(attendance_records)}")
    ws_summary.cell(row=8, column=1, value=f"Total nota: {len(grade_records)}")
    
    # Attendance summary
    if attendance_records:
        present_count = sum(1 for r in attendance_records if r.get("status") == "Present")
        absent_count = sum(1 for r in attendance_records if r.get("status") == "Absent")
        late_count = sum(1 for r in attendance_records if r.get("status") == "Late")
        excused_count = sum(1 for r in attendance_records if r.get("status") == "Excused")
        
        ws_summary.cell(row=10, column=1, value="Mungesat:").font = Font(bold=True)
        ws_summary.cell(row=11, column=1, value=f"  Prezent: {present_count}")
        ws_summary.cell(row=12, column=1, value=f"  Mungoi: {absent_count}")
        ws_summary.cell(row=13, column=1, value=f"  Me vonesë: {late_count}")
        ws_summary.cell(row=14, column=1, value=f"  I/E justifikuar: {excused_count}")
    
    # Adjust column width
    ws_summary.column_dimensions['A'].width = 40
    
    # Save to BytesIO
    excel_file = io.BytesIO()
    wb.save(excel_file)
    excel_file.seek(0)
    
    # Generate filename
    class_name = f"{classroom.get('grade', '')}{classroom.get('section', '')}"
    filename = f"Klasa_{class_name}_{datetime.now(timezone.utc).strftime('%Y%m%d')}.xlsx"
    
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
