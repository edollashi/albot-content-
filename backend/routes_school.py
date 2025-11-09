"""
School System API Routes - ALBOT EDU
"""
from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional
from datetime import datetime
import os

from models_school import (
    School, SchoolCreate,
    ClassRoom, ClassRoomCreate,
    Teacher, TeacherCreate,
    Student, StudentCreate,
    CurriculumUnit, CurriculumUnitCreate,
    Assignment, AssignmentCreate,
    TimetableEntry, TimetableEntryCreate,
    Message, MessageCreate,
    Appointment, AppointmentCreate, AppointmentUpdate,
    CURRICULUM_HOURS
)

# MongoDB connection (imported from main server)
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'albot_edu')]

router = APIRouter(prefix="/school", tags=["School System"])


# ============ SCHOOL ROUTES ============

@router.post("/schools", response_model=School)
async def create_school(school: SchoolCreate):
    """Krijo një shkollë të re"""
    school_obj = School(**school.model_dump())
    doc = school_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.schools.insert_one(doc)
    return school_obj

@router.get("/schools", response_model=List[School])
async def get_schools(city: Optional[str] = None):
    """Merr të gjitha shkollat"""
    query = {}
    if city:
        query["city"] = city
    schools = await db.schools.find(query, {"_id": 0}).to_list(1000)
    for school in schools:
        if isinstance(school.get('created_at'), str):
            school['created_at'] = datetime.fromisoformat(school['created_at'])
    return schools

@router.get("/schools/{school_id}", response_model=School)
async def get_school(school_id: str):
    """Merr një shkollë sipas ID"""
    school = await db.schools.find_one({"id": school_id}, {"_id": 0})
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    if isinstance(school.get('created_at'), str):
        school['created_at'] = datetime.fromisoformat(school['created_at'])
    return school


# ============ CLASS ROUTES ============

@router.post("/classes", response_model=ClassRoom)
async def create_class(classroom: ClassRoomCreate):
    """Krijo një klasë të re"""
    class_obj = ClassRoom(**classroom.model_dump())
    doc = class_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.classes.insert_one(doc)
    return class_obj

@router.get("/classes", response_model=List[ClassRoom])
async def get_classes(school_id: Optional[str] = None, grade: Optional[int] = None):
    """Merr të gjitha klasat"""
    query = {}
    if school_id:
        query["school_id"] = school_id
    if grade:
        query["grade"] = grade
    classes = await db.classes.find(query, {"_id": 0}).to_list(1000)
    for cls in classes:
        if isinstance(cls.get('created_at'), str):
            cls['created_at'] = datetime.fromisoformat(cls['created_at'])
    return classes

@router.get("/classes/{class_id}", response_model=ClassRoom)
async def get_class(class_id: str):
    """Merr një klasë sipas ID"""
    classroom = await db.classes.find_one({"id": class_id}, {"_id": 0})
    if not classroom:
        raise HTTPException(status_code=404, detail="Class not found")
    if isinstance(classroom.get('created_at'), str):
        classroom['created_at'] = datetime.fromisoformat(classroom['created_at'])
    return classroom


# ============ TEACHER ROUTES ============

@router.post("/teachers", response_model=Teacher)
async def create_teacher(teacher: TeacherCreate):
    """Krijo një mësues të ri"""
    teacher_obj = Teacher(**teacher.model_dump())
    doc = teacher_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.teachers.insert_one(doc)
    return teacher_obj

@router.get("/teachers", response_model=List[Teacher])
async def get_teachers(school_id: Optional[str] = None):
    """Merr të gjithë mësuesit"""
    query = {}
    if school_id:
        query["school_id"] = school_id
    teachers = await db.teachers.find(query, {"_id": 0}).to_list(1000)
    for teacher in teachers:
        if isinstance(teacher.get('created_at'), str):
            teacher['created_at'] = datetime.fromisoformat(teacher['created_at'])
    return teachers

@router.get("/teachers/{teacher_id}", response_model=Teacher)
async def get_teacher(teacher_id: str):
    """Merr një mësues sipas ID"""
    teacher = await db.teachers.find_one({"id": teacher_id}, {"_id": 0})
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    if isinstance(teacher.get('created_at'), str):
        teacher['created_at'] = datetime.fromisoformat(teacher['created_at'])
    return teacher


# ============ STUDENT ROUTES ============

@router.post("/students", response_model=Student)
async def create_student(student: StudentCreate):
    """Krijo një nxënës të ri"""
    student_obj = Student(**student.model_dump())
    doc = student_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.students.insert_one(doc)
    
    # Update class student count
    await db.classes.update_one(
        {"id": student.class_id},
        {"$inc": {"student_count": 1}}
    )
    
    return student_obj

@router.get("/students", response_model=List[Student])
async def get_students(
    school_id: Optional[str] = None,
    class_id: Optional[str] = None,
    grade: Optional[int] = None
):
    """Merr të gjithë nxënësit"""
    query = {}
    if school_id:
        query["school_id"] = school_id
    if class_id:
        query["class_id"] = class_id
    if grade:
        query["grade"] = grade
    students = await db.students.find(query, {"_id": 0}).to_list(10000)
    for student in students:
        if isinstance(student.get('created_at'), str):
            student['created_at'] = datetime.fromisoformat(student['created_at'])
    return students

@router.get("/students/{student_id}", response_model=Student)
async def get_student(student_id: str):
    """Merr një nxënës sipas ID"""
    student = await db.students.find_one({"id": student_id}, {"_id": 0})
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    if isinstance(student.get('created_at'), str):
        student['created_at'] = datetime.fromisoformat(student['created_at'])
    return student


# ============ CURRICULUM ROUTES ============

@router.post("/curriculum", response_model=CurriculumUnit)
async def create_curriculum_unit(unit: CurriculumUnitCreate):
    """Krijo një njësi mësimore"""
    unit_obj = CurriculumUnit(**unit.model_dump())
    doc = unit_obj.model_dump()
    await db.curriculum_units.insert_one(doc)
    return unit_obj

@router.get("/curriculum", response_model=List[CurriculumUnit])
async def get_curriculum_units(
    subject_id: Optional[str] = None,
    grade: Optional[int] = None
):
    """Merr njësitë mësimore"""
    query = {}
    if subject_id:
        query["subject_id"] = subject_id
    if grade:
        query["grade"] = grade
    units = await db.curriculum_units.find(query, {"_id": 0}).sort("order", 1).to_list(1000)
    return units

@router.get("/curriculum/hours/{grade}")
async def get_curriculum_hours(grade: int):
    """Merr orët zyrtare të kurrikulës për një klasë"""
    if grade not in CURRICULUM_HOURS:
        raise HTTPException(status_code=404, detail="Grade not found in curriculum")
    return {
        "grade": grade,
        "hours": CURRICULUM_HOURS[grade],
        "total_hours": sum(CURRICULUM_HOURS[grade].values())
    }


# ============ ASSIGNMENT ROUTES ============

@router.post("/assignments", response_model=Assignment)
async def create_assignment(assignment: AssignmentCreate):
    """Krijo një detyrë për klasën"""
    assign_obj = Assignment(**assignment.model_dump())
    doc = assign_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    if doc.get('due_date'):
        doc['due_date'] = doc['due_date'].isoformat()
    await db.assignments.insert_one(doc)
    return assign_obj

@router.get("/assignments", response_model=List[Assignment])
async def get_assignments(
    class_id: Optional[str] = None,
    teacher_id: Optional[str] = None
):
    """Merr detyrat"""
    query = {}
    if class_id:
        query["class_id"] = class_id
    if teacher_id:
        query["teacher_id"] = teacher_id
    assignments = await db.assignments.find(query, {"_id": 0}).to_list(1000)
    for assign in assignments:
        if isinstance(assign.get('created_at'), str):
            assign['created_at'] = datetime.fromisoformat(assign['created_at'])
        if assign.get('due_date') and isinstance(assign['due_date'], str):
            assign['due_date'] = datetime.fromisoformat(assign['due_date'])
    return assignments


# ============ TIMETABLE ROUTES ============

@router.post("/timetable", response_model=TimetableEntry)
async def create_timetable_entry(entry: TimetableEntryCreate):
    """Krijo një hyrje në orar"""
    entry_obj = TimetableEntry(**entry.model_dump())
    doc = entry_obj.model_dump()
    await db.timetable.insert_one(doc)
    return entry_obj

@router.get("/timetable", response_model=List[TimetableEntry])
async def get_timetable(class_id: str):
    """Merr orarin e një klase"""
    timetable = await db.timetable.find(
        {"class_id": class_id},
        {"_id": 0}
    ).sort([("day_of_week", 1), ("period", 1)]).to_list(100)
    return timetable


# ============ STATISTICS & REPORTS ============

@router.get("/stats/school/{school_id}")
async def get_school_stats(school_id: str):
    """Statistika për një shkollë"""
    total_classes = await db.classes.count_documents({"school_id": school_id})
    total_students = await db.students.count_documents({"school_id": school_id})
    total_teachers = await db.teachers.count_documents({"school_id": school_id})
    
    # Get progress stats
    students = await db.students.find({"school_id": school_id}, {"id": 1, "_id": 0}).to_list(10000)
    student_ids = [s["id"] for s in students]
    
    total_quizzes_completed = await db.progress.count_documents(
        {"user_id": {"$in": student_ids}, "completed": True}
    )
    
    return {
        "school_id": school_id,
        "total_classes": total_classes,
        "total_students": total_students,
        "total_teachers": total_teachers,
        "total_quizzes_completed": total_quizzes_completed
    }

@router.get("/stats/class/{class_id}")
async def get_class_stats(class_id: str):
    """Statistika për një klasë"""
    students = await db.students.find({"class_id": class_id}, {"id": 1, "_id": 0}).to_list(1000)
    student_ids = [s["id"] for s in students]
    
    if not student_ids:
        return {
            "class_id": class_id,
            "total_students": 0,
            "average_score": 0,
            "total_quizzes_completed": 0
        }
    
    # Get all progress for these students
    progress_list = await db.progress.find(
        {"user_id": {"$in": student_ids}, "completed": True},
        {"_id": 0, "score": 1, "total": 1}
    ).to_list(10000)
    
    total_quizzes = len(progress_list)
    if total_quizzes > 0:
        total_score = sum(p["score"] for p in progress_list)
        total_possible = sum(p["total"] for p in progress_list)
        average_percentage = (total_score / total_possible * 100) if total_possible > 0 else 0
    else:
        average_percentage = 0
    
    return {
        "class_id": class_id,
        "total_students": len(student_ids),
        "average_score": round(average_percentage, 1),
        "total_quizzes_completed": total_quizzes
    }
