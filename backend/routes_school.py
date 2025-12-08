"""
School System API Routes - ALBOT EDU
"""
from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional
from datetime import datetime, timezone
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
    AvatarItem, UserAvatar, AvatarItemPurchase, AvatarItemEquip, CoinsTransaction,
    Attendance, AttendanceCreate,
    Grade, GradeCreate,
    Notification, NotificationCreate,
    DictionaryEntry,
    Lesson, LessonSlide, LessonProgress,
    EnhancedLessonProgressUpdate,
    CURRICULUM_HOURS
)
import uuid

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
async def get_classes(
    school_id: Optional[str] = None, 
    grade: Optional[int] = None,
    teacher_id: Optional[str] = None
):
    """Merr të gjitha klasat"""
    query = {}
    if school_id:
        query["school_id"] = school_id
    if grade:
        query["grade"] = grade
    if teacher_id:
        query["teacher_id"] = teacher_id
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
    query = {"role": "student"}  # Filter by role
    if school_id:
        query["school_id"] = school_id
    if class_id:
        query["class_id"] = class_id
    if grade:
        query["grade"] = str(grade) if grade else None
        if query["grade"]:
            query["grade"] = str(grade)
    
    # Search in users collection
    students = await db.users.find(query, {"_id": 0, "password_hash": 0}).to_list(10000)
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
        query["grade_level"] = grade  # Changed from "grade" to "grade_level"
    
    # Try both collections: curriculum_units (old) and curriculum (new)
    units = await db.curriculum_units.find(query, {"_id": 0}).sort("order", 1).to_list(1000)
    lessons = await db.curriculum.find(query, {"_id": 0}).sort("order", 1).to_list(1000)
    
    # Combine both
    combined = units + lessons
    return combined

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


# ============ MESSAGING ROUTES ============

@router.post("/messages", response_model=Message)
async def create_message(message: MessageCreate):
    """Dërgo një mesazh të ri"""
    message_obj = Message(**message.model_dump())
    doc = message_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.messages.insert_one(doc)
    return message_obj

@router.get("/messages", response_model=List[Message])
async def get_messages(
    user_id: str,
    user_type: str,  # "parent" or "teacher"
    unread_only: bool = False
):
    """Merr mesazhet për një përdorues"""
    query = {
        "$or": [
            {"sender_id": user_id, "sender_type": user_type},
            {"receiver_id": user_id, "receiver_type": user_type}
        ]
    }
    if unread_only:
        query["read"] = False
        query["receiver_id"] = user_id
    
    messages = await db.messages.find(query, {"_id": 0}).sort("created_at", -1).to_list(1000)
    for msg in messages:
        if isinstance(msg.get('created_at'), str):
            msg['created_at'] = datetime.fromisoformat(msg['created_at'])
    return messages

@router.put("/messages/{message_id}/read")
async def mark_message_read(message_id: str):
    """Shëno mesazhin si të lexuar"""
    result = await db.messages.update_one(
        {"id": message_id},
        {"$set": {"read": True}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Message not found")
    return {"success": True, "message": "Message marked as read"}


# ============ APPOINTMENT ROUTES ============

@router.post("/appointments", response_model=Appointment)
async def create_appointment(appointment: AppointmentCreate):
    """Krijo një kërkesë takimi"""
    appt_obj = Appointment(**appointment.model_dump())
    doc = appt_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    doc['requested_date'] = doc['requested_date'].isoformat()
    await db.appointments.insert_one(doc)
    return appt_obj

@router.get("/appointments", response_model=List[Appointment])
async def get_appointments(
    user_id: str,
    user_type: str,  # "parent" or "teacher"
    status: Optional[str] = None
):
    """Merr takimet për një përdorues"""
    if user_type == "parent":
        query = {"parent_id": user_id}
    elif user_type == "teacher":
        query = {"teacher_id": user_id}
    else:
        raise HTTPException(status_code=400, detail="Invalid user_type")
    
    if status:
        query["status"] = status
    
    appointments = await db.appointments.find(query, {"_id": 0}).sort("requested_date", 1).to_list(1000)
    for appt in appointments:
        if isinstance(appt.get('created_at'), str):
            appt['created_at'] = datetime.fromisoformat(appt['created_at'])
        if isinstance(appt.get('updated_at'), str):
            appt['updated_at'] = datetime.fromisoformat(appt['updated_at'])
        if isinstance(appt.get('requested_date'), str):
            appt['requested_date'] = datetime.fromisoformat(appt['requested_date'])
    return appointments

@router.put("/appointments/{appointment_id}", response_model=Appointment)
async def update_appointment(appointment_id: str, update: AppointmentUpdate):
    """Përditëso statusin e një takimi"""
    update_data = update.model_dump(exclude_unset=True)
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    result = await db.appointments.update_one(
        {"id": appointment_id},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Appointment not found")
    
    appointment = await db.appointments.find_one({"id": appointment_id}, {"_id": 0})
    if isinstance(appointment.get('created_at'), str):
        appointment['created_at'] = datetime.fromisoformat(appointment['created_at'])
    if isinstance(appointment.get('updated_at'), str):
        appointment['updated_at'] = datetime.fromisoformat(appointment['updated_at'])
    if isinstance(appointment.get('requested_date'), str):
        appointment['requested_date'] = datetime.fromisoformat(appointment['requested_date'])
    
    return Appointment(**appointment)


# ============ AVATAR & SHOP ROUTES ============

@router.get("/shop/items", response_model=List[AvatarItem])
async def get_shop_items(category: Optional[str] = None):
    """Merr artikujt e dyqanit"""
    query = {}
    if category:
        query["category"] = category
    items = await db.avatar_items.find(query, {"_id": 0}).to_list(1000)
    return items

@router.get("/avatar/{user_id}", response_model=UserAvatar)
async def get_user_avatar(user_id: str):
    """Merr avatarin e përdoruesit"""
    avatar = await db.user_avatars.find_one({"user_id": user_id}, {"_id": 0})
    if not avatar:
        # Create default avatar
        default_avatar = UserAvatar(user_id=user_id)
        doc = default_avatar.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        doc['updated_at'] = doc['updated_at'].isoformat()
        await db.user_avatars.insert_one(doc)
        return default_avatar
    
    if isinstance(avatar.get('created_at'), str):
        avatar['created_at'] = datetime.fromisoformat(avatar['created_at'])
    if isinstance(avatar.get('updated_at'), str):
        avatar['updated_at'] = datetime.fromisoformat(avatar['updated_at'])
    return UserAvatar(**avatar)

@router.post("/avatar/{user_id}/add-coins")
async def add_coins_to_avatar(user_id: str, amount: int, source: str, description: str, quiz_score: Optional[int] = None):
    """Shto monedha në avatarin e përdoruesit"""
    # Get or create avatar
    avatar = await db.user_avatars.find_one({"user_id": user_id}, {"_id": 0})
    if not avatar:
        default_avatar = UserAvatar(user_id=user_id)
        doc = default_avatar.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        doc['updated_at'] = doc['updated_at'].isoformat()
        await db.user_avatars.insert_one(doc)
        avatar = doc
    
    # Update coins
    new_total = avatar.get('total_coins', 0) + amount
    new_available = avatar.get('available_coins', 0) + amount
    
    await db.user_avatars.update_one(
        {"user_id": user_id},
        {
            "$set": {
                "total_coins": new_total,
                "available_coins": new_available,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    # Record transaction
    transaction = CoinsTransaction(
        user_id=user_id,
        amount=amount,
        source=source,
        description=description,
        quiz_score=quiz_score
    )
    trans_doc = transaction.model_dump()
    trans_doc['timestamp'] = trans_doc['timestamp'].isoformat()
    await db.coins_transactions.insert_one(trans_doc)
    
    return {
        "success": True,
        "new_total": new_total,
        "new_available": new_available,
        "coins_added": amount
    }

@router.post("/avatar/purchase")
async def purchase_avatar_item(purchase: AvatarItemPurchase):
    """Bli një artikull për avatarin"""
    # Get avatar
    avatar = await db.user_avatars.find_one({"user_id": purchase.user_id}, {"_id": 0})
    if not avatar:
        raise HTTPException(status_code=404, detail="Avatar not found")
    
    # Get item
    item = await db.avatar_items.find_one({"id": purchase.item_id}, {"_id": 0})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Check if already owned
    if purchase.item_id in avatar.get('owned_items', []):
        raise HTTPException(status_code=400, detail="Item already owned")
    
    # Check coins
    available_coins = avatar.get('available_coins', 0)
    if available_coins < item['cost']:
        raise HTTPException(status_code=400, detail="Not enough coins")
    
    # Purchase
    new_available = available_coins - item['cost']
    new_spent = avatar.get('coins_spent', 0) + item['cost']
    new_owned = avatar.get('owned_items', []) + [purchase.item_id]
    
    await db.user_avatars.update_one(
        {"user_id": purchase.user_id},
        {
            "$set": {
                "available_coins": new_available,
                "coins_spent": new_spent,
                "owned_items": new_owned,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    # Record transaction
    transaction = CoinsTransaction(
        user_id=purchase.user_id,
        amount=-item['cost'],
        source="shop_purchase",
        description=f"Purchased {item.get('name_sq', item.get('name_en'))}"
    )
    trans_doc = transaction.model_dump()
    trans_doc['timestamp'] = trans_doc['timestamp'].isoformat()
    await db.coins_transactions.insert_one(trans_doc)
    
    return {
        "success": True,
        "item_purchased": item,
        "remaining_coins": new_available
    }

@router.post("/avatar/equip")
async def equip_avatar_item(equip: AvatarItemEquip):
    """Vish një artikull në avatar"""
    # Get avatar
    avatar = await db.user_avatars.find_one({"user_id": equip.user_id}, {"_id": 0})
    if not avatar:
        raise HTTPException(status_code=404, detail="Avatar not found")
    
    # Check if owned
    if equip.item_id not in avatar.get('owned_items', []):
        raise HTTPException(status_code=400, detail="Item not owned")
    
    # Equip
    equipped_items = avatar.get('equipped_items', {})
    equipped_items[equip.category] = equip.item_id
    
    await db.user_avatars.update_one(
        {"user_id": equip.user_id},
        {
            "$set": {
                "equipped_items": equipped_items,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"success": True, "equipped_items": equipped_items}

@router.get("/avatar/{user_id}/transactions", response_model=List[CoinsTransaction])
async def get_coins_history(user_id: str, limit: int = 50):
    """Merr historinë e monedhave"""
    transactions = await db.coins_transactions.find(
        {"user_id": user_id},
        {"_id": 0}
    ).sort("timestamp", -1).to_list(limit)
    
    for trans in transactions:
        if isinstance(trans.get('timestamp'), str):
            trans['timestamp'] = datetime.fromisoformat(trans['timestamp'])
    
    return transactions


# ============ ATTENDANCE (MUNGESAT) ROUTES ============

@router.post("/attendance")
async def create_attendance(attendance: AttendanceCreate):
    """Shëno mungesë/prezencë të studentit"""
    attendance_dict = attendance.model_dump()
    attendance_dict['id'] = str(uuid.uuid4())
    attendance_dict['created_at'] = datetime.now(timezone.utc).isoformat()
    
    # Insert into database
    await db.attendance.insert_one(attendance_dict)
    
    # If student is absent, send notification to parent
    if attendance_dict['status'] == 'absent':
        # Get student info
        student = await db.students.find_one({"id": attendance_dict['student_id']}, {"_id": 0})
        if student and student.get('parent_email'):
            # Create notification
            notification = {
                "id": str(uuid.uuid4()),
                "recipient_id": student.get('parent_email'),  # Using email as ID for now
                "recipient_type": "parent",
                "sender_id": attendance_dict['teacher_id'],
                "notification_type": "absence",
                "title_sq": "Njoftim Mungesë",
                "title_en": "Absence Notification",
                "message_sq": f"{student.get('name')} ka qenë i/e munguar në datën {attendance_dict['date']}",
                "message_en": f"{student.get('name')} was absent on {attendance_dict['date']}",
                "student_id": attendance_dict['student_id'],
                "related_id": attendance_dict['id'],
                "read": False,
                "priority": "high",
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            await db.notifications.insert_one(notification)
    
    return {"success": True, "attendance": attendance_dict}

@router.get("/attendance")
async def get_attendance(
    student_id: Optional[str] = None,
    class_id: Optional[str] = None,
    date: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None
):
    """Merr të dhënat e mungesave"""
    query = {}
    if student_id:
        query["student_id"] = student_id
    if class_id:
        query["class_id"] = class_id
    if date:
        query["date"] = date
    
    # Date range filter
    if date_from and date_to:
        query["date"] = {"$gte": date_from, "$lte": date_to}
    elif date_from:
        query["date"] = {"$gte": date_from}
    elif date_to:
        query["date"] = {"$lte": date_to}
    
    attendance_records = await db.attendance.find(query, {"_id": 0}).sort("date", -1).to_list(200)
    
    return attendance_records

@router.get("/attendance/stats/{student_id}")
async def get_attendance_stats(student_id: str, semester: Optional[int] = None):
    """Statistika e mungesave për një student"""
    query = {"student_id": student_id}
    
    attendance_records = await db.attendance.find(query, {"_id": 0}).to_list(500)
    
    total_days = len([a for a in attendance_records if a['attendance_type'] == 'daily'])
    total_periods = len([a for a in attendance_records if a['attendance_type'] == 'hourly'])
    
    absent_days = len([a for a in attendance_records if a['attendance_type'] == 'daily' and a['status'] == 'absent'])
    absent_periods = len([a for a in attendance_records if a['attendance_type'] == 'hourly' and a['status'] == 'absent'])
    
    late_days = len([a for a in attendance_records if a['status'] == 'late'])
    excused = len([a for a in attendance_records if a['status'] == 'excused'])
    
    return {
        "student_id": student_id,
        "total_days_tracked": total_days,
        "total_periods_tracked": total_periods,
        "absent_days": absent_days,
        "absent_periods": absent_periods,
        "late_count": late_days,
        "excused_count": excused,
        "attendance_rate": round((1 - (absent_days + absent_periods) / max(total_days + total_periods, 1)) * 100, 2)
    }


# ============ GRADES (NOTAT) ROUTES ============

@router.post("/grades")
async def create_grade(grade: GradeCreate):
    """Shëno notë për një student"""
    # Validate grade value (1-10)
    if grade.grade_value < 1 or grade.grade_value > 10:
        raise HTTPException(status_code=400, detail="Nota duhet të jetë midis 1 dhe 10")
    
    grade_dict = grade.model_dump()
    grade_dict['id'] = str(uuid.uuid4())
    grade_dict['created_at'] = datetime.now(timezone.utc).isoformat()
    grade_dict['created_by'] = grade.teacher_id
    
    # Insert into database
    await db.grades.insert_one(grade_dict)
    
    # Send notification to parent about new grade
    student = await db.students.find_one({"id": grade_dict['student_id']}, {"_id": 0})
    if student and student.get('parent_email'):
        # Get subject name
        subject = await db.subjects.find_one({"id": grade_dict['subject_id']}, {"_id": 0})
        subject_name = subject.get('name_sq', grade_dict['subject_id']) if subject else grade_dict['subject_id']
        
        notification = {
            "id": str(uuid.uuid4()),
            "recipient_id": student.get('parent_email'),
            "recipient_type": "parent",
            "sender_id": grade_dict['teacher_id'],
            "notification_type": "grade",
            "title_sq": "Notë e Re",
            "title_en": "New Grade",
            "message_sq": f"{student.get('name')} ka marrë notën {grade_dict['grade_value']} në {subject_name}",
            "message_en": f"{student.get('name')} received grade {grade_dict['grade_value']} in {subject_name}",
            "student_id": grade_dict['student_id'],
            "related_id": grade_dict['id'],
            "read": False,
            "priority": "normal",
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        await db.notifications.insert_one(notification)
    
    return {"success": True, "grade": grade_dict}

@router.get("/grades")
async def get_grades(
    student_id: Optional[str] = None,
    class_id: Optional[str] = None,
    subject_id: Optional[str] = None,
    semester: Optional[int] = None,
    grade_type: Optional[str] = None
):
    """Merr notat"""
    query = {}
    if student_id:
        query["student_id"] = student_id
    if class_id:
        query["class_id"] = class_id
    if subject_id:
        query["subject_id"] = subject_id
    if semester:
        query["semester"] = semester
    if grade_type:
        query["grade_type"] = grade_type
    
    grades = await db.grades.find(query, {"_id": 0}).sort("date", -1).to_list(200)
    
    return grades

@router.get("/grades/average/{student_id}")
async def get_grade_average(
    student_id: str,
    subject_id: Optional[str] = None,
    semester: Optional[int] = None
):
    """Mesatarja e notave për një student"""
    query = {"student_id": student_id}
    if subject_id:
        query["subject_id"] = subject_id
    if semester:
        query["semester"] = semester
    
    grades = await db.grades.find(query, {"_id": 0}).to_list(500)
    
    if not grades:
        return {"student_id": student_id, "average": 0, "total_grades": 0, "by_subject": {}}
    
    # Calculate overall average
    total = sum([g['grade_value'] for g in grades])
    average = round(total / len(grades), 2)
    
    # Calculate by subject
    by_subject = {}
    for grade in grades:
        subj = grade.get('subject_id')
        if subj not in by_subject:
            by_subject[subj] = []
        by_subject[subj].append(grade['grade_value'])
    
    subject_averages = {
        subj: round(sum(vals) / len(vals), 2) 
        for subj, vals in by_subject.items()
    }
    
    return {
        "student_id": student_id,
        "average": average,
        "total_grades": len(grades),
        "by_subject": subject_averages,
        "highest_grade": max([g['grade_value'] for g in grades]),
        "lowest_grade": min([g['grade_value'] for g in grades])
    }


# ============ NOTIFICATIONS (NJOFTIMET) ROUTES ============

@router.get("/notifications")
async def get_notifications(
    recipient_id: str,
    recipient_type: str = "parent",
    unread_only: bool = False,
    notification_type: Optional[str] = None
):
    """Merr njoftimet për një përdorues"""
    query = {
        "recipient_id": recipient_id,
        "recipient_type": recipient_type
    }
    
    if unread_only:
        query["read"] = False
    
    if notification_type:
        query["notification_type"] = notification_type
    
    notifications = await db.notifications.find(query, {"_id": 0}).sort("created_at", -1).to_list(100)
    
    return notifications

@router.put("/notifications/{notification_id}/read")
async def mark_notification_read(notification_id: str):
    """Shëno njoftimin si të lexuar"""
    result = await db.notifications.update_one(
        {"id": notification_id},
        {"$set": {"read": True}}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Njoftimi nuk u gjet")
    
    return {"success": True}

@router.put("/notifications/mark-all-read/{recipient_id}")
async def mark_all_notifications_read(recipient_id: str):
    """Shëno të gjitha njoftimet si të lexuara"""
    result = await db.notifications.update_many(
        {"recipient_id": recipient_id, "read": False},
        {"$set": {"read": True}}
    )
    
    return {"success": True, "marked_read": result.modified_count}


# ============ DICTIONARY (FJALORI) ROUTES ============

@router.get("/dictionary/search")
async def search_dictionary(word: str, limit: int = 10):
    """Kërko në fjalor"""
    # Search for exact match or starts with
    query = {
        "$or": [
            {"word": word.lower()},
            {"word": {"$regex": f"^{word.lower()}", "$options": "i"}}
        ]
    }
    
    results = await db.dictionary.find(query, {"_id": 0}).limit(limit).to_list(limit)
    
    return results

@router.get("/dictionary/random")
async def get_random_word(count: int = 1):
    """Merr fjalë të rastësishme nga fjalori"""
    # Get random words
    pipeline = [
        {"$sample": {"size": count}}
    ]
    
    results = await db.dictionary.aggregate(pipeline).to_list(count)
    
    for result in results:
        if '_id' in result:
            del result['_id']
    
    return results

@router.get("/dictionary/word/{word}")
async def get_word_definition(word: str):
    """Merr përkufizimin e plotë të një fjale"""
    result = await db.dictionary.find_one({"word": word.lower()}, {"_id": 0})
    
    if not result:
        raise HTTPException(status_code=404, detail="Fjala nuk u gjet në fjalor")
    
    return result


# ============ LESSON (MËSIMI) ROUTES ============

@router.get("/lessons")
async def get_lessons(
    subject_id: Optional[str] = None,
    grade: Optional[int] = None,
    chapter_number: Optional[str] = None
):
    """Merr mësimet - Get lessons"""
    query = {}
    
    if subject_id:
        query["subject_id"] = subject_id
        
    if grade:
        # Try both 'grade' and 'grade_level' for compatibility
        query["$or"] = [{"grade": grade}, {"grade": str(grade)}, {"grade_level": grade}]
        
    if chapter_number:
        query["chapter_number"] = chapter_number
    
    # Get from multiple collections for compatibility
    old_lessons = await db.lessons.find(query if not grade else {"subject_id": subject_id} if subject_id else {}, {"_id": 0}).sort("order", 1).to_list(100)
    enhanced_lessons = await db.enhanced_lessons.find(query if not grade else {"subject_id": subject_id} if subject_id else {}, {"_id": 0}).sort("chapter", 1).to_list(100)
    
    # For curriculum, use simpler query since grade can be string or int
    curriculum_query = {}
    if subject_id:
        curriculum_query["subject_id"] = subject_id
    if grade:
        curriculum_query["$or"] = [{"grade": grade}, {"grade": str(grade)}]
    
    curriculum_lessons = await db.curriculum.find(curriculum_query, {"_id": 0}).sort("unit", 1).to_list(100)
    
    # Combine and return all lessons, ensuring each has an id
    all_lessons = []
    for lesson in old_lessons + enhanced_lessons + curriculum_lessons:
        # Ensure each lesson has an identifier for frontend
        if not lesson.get('lesson_id') and not lesson.get('id'):
            # Skip lessons without any ID
            continue
        # Add both id and lesson_id for compatibility
        if lesson.get('id') and not lesson.get('lesson_id'):
            lesson['lesson_id'] = lesson['id']
        elif lesson.get('lesson_id') and not lesson.get('id'):
            lesson['id'] = lesson['lesson_id']
        all_lessons.append(lesson)
    
    return all_lessons

@router.get("/lessons/{lesson_id}")
async def get_lesson(lesson_id: str):
    """Merr një mësim të plotë me të gjitha slides"""
    # Try old lessons collection first
    lesson = await db.lessons.find_one({"lesson_id": lesson_id}, {"_id": 0})
    
    # If not found, try enhanced_lessons with both id formats
    if not lesson:
        lesson = await db.enhanced_lessons.find_one(
            {"$or": [{"lesson_id": lesson_id}, {"id": lesson_id}]}, 
            {"_id": 0}
        )
    
    # If still not found, try curriculum collection (for newer Albanian lessons)
    if not lesson:
        lesson = await db.curriculum.find_one(
            {"$or": [{"lesson_id": lesson_id}, {"id": lesson_id}]}, 
            {"_id": 0}
        )
    
    if not lesson:
        raise HTTPException(status_code=404, detail="Mësimi nuk u gjet")
    
    # Convert curriculum format to slides format for frontend compatibility
    if lesson and 'content' in lesson and 'slides' not in lesson:
        # Transform content array to slides format
        slides = []
        for idx, item in enumerate(lesson.get('content', [])):
            item_type = item.get('type', 'teaching')
            
            # Map content types to frontend-compatible slide types
            type_mapping = {
                'text': 'teaching',
                'story': 'teaching',
                'image_text': 'teaching',
                'rules': 'teaching',  # Rules shown as teaching slide with list
                'example': 'example',
                'questions': 'teaching',  # Multiple questions shown as teaching slide
                'interactive': 'practice',  # Interactive exercises with questions
                'practice': 'teaching',  # Practice instructions shown as teaching
                'quiz': 'question',
                'exercise': 'question',
                'question': 'question'
            }
            
            mapped_type = type_mapping.get(item_type, 'teaching')
            
            slide = {
                'id': f'slide_{idx}',
                'type': mapped_type,
                'slide_type': mapped_type,
                'title_sq': item.get('title', ''),
                'content_sq': item.get('text', ''),
            }
            
            # Add image if present
            if 'image_url' in item:
                slide['image_url'] = item['image_url']
            
            # Add question list if it's a 'questions' type (multiple questions)
            if item_type == 'questions' and 'questions' in item:
                # Show as a teaching slide with list of questions
                questions_text = '\n'.join([f"• {q}" for q in item.get('questions', [])])
                slide['content_sq'] = questions_text
            
            # Add rules list if it's a 'rules' type
            if item_type == 'rules' and 'rules' in item:
                # Show as a teaching slide with list of rules
                rules_text = '\n'.join([f"• {rule}" for rule in item.get('rules', [])])
                slide['content_sq'] = rules_text
            
            # Add question fields for interactive/quiz/exercise types
            if item_type in ['interactive', 'question', 'quiz', 'exercise']:
                slide['question_sq'] = item.get('question', item.get('text', ''))
                slide['options'] = item.get('options', [])
                
                # Only add correct_answer if it exists and is not empty
                # This prevents "Try again" from appearing for practice exercises
                if item.get('correct_answer') or item.get('answer'):
                    slide['correct_answer'] = item.get('correct_answer', item.get('answer', ''))
                
                slide['explanation_sq'] = item.get('explanation', '')
                # Determine question type based on available fields
                if item.get('options'):
                    slide['question_type'] = 'multiple_choice'
                else:
                    slide['question_type'] = 'fill_blank'
                    
                # If no text content, use question as content for display
                if not slide['content_sq'] and slide['question_sq']:
                    slide['content_sq'] = f"Pyetje: {slide['question_sq']}"
            
            # For example/practice slides without text, add placeholder
            if item_type in ['example', 'practice'] and not slide['content_sq']:
                if item.get('examples'):
                    # Format examples nicely
                    examples_list = item.get('examples', [])
                    slide['content_sq'] = '\n'.join([f"• {ex}" for ex in examples_list])
                elif item.get('instructions'):
                    slide['content_sq'] = item.get('instructions')
                else:
                    # Generic placeholder
                    slide['content_sq'] = f"Praktiko atë që mësove në këtë seksion."
            
            slides.append(slide)
        
        lesson['slides'] = slides
        
        # Ensure other required fields exist
        if 'title_sq' not in lesson:
            lesson['title_sq'] = lesson.get('title', '')
        if 'lesson_id' not in lesson:
            lesson['lesson_id'] = lesson.get('id', lesson_id)
    
    return lesson

@router.post("/lessons/progress")
async def save_lesson_progress(
    user_id: str,
    lesson_id: str,
    current_slide: int,
    answer: Optional[str] = None,
    slide_number: Optional[int] = None
):
    """Ruaj progresin e mësimit"""
    # Find existing progress
    progress = await db.lesson_progress.find_one({
        "user_id": user_id,
        "lesson_id": lesson_id
    }, {"_id": 0})
    
    if not progress:
        # Create new progress
        progress = {
            "id": str(uuid.uuid4()),
            "user_id": user_id,
            "lesson_id": lesson_id,
            "current_slide": current_slide,
            "completed_slides": [],
            "answers": {},
            "score": None,
            "completed": False,
            "started_at": datetime.now(timezone.utc).isoformat()
        }
    else:
        # Update existing progress
        progress["current_slide"] = current_slide
    
    # Add completed slide
    if slide_number and slide_number not in progress.get("completed_slides", []):
        if "completed_slides" not in progress:
            progress["completed_slides"] = []
        progress["completed_slides"].append(slide_number)
    
    # Save answer
    if answer and slide_number:
        if "answers" not in progress:
            progress["answers"] = {}
        progress["answers"][f"slide_{slide_number}"] = answer
    
    # Upsert
    await db.lesson_progress.update_one(
        {"user_id": user_id, "lesson_id": lesson_id},
        {"$set": progress},
        upsert=True
    )
    
    return {"success": True, "progress": progress}

@router.post("/lessons/complete")
async def complete_lesson(user_id: str, lesson_id: str, score: int):
    """Përfundo mësimin dhe ruaj rezultatin"""
    await db.lesson_progress.update_one(
        {"user_id": user_id, "lesson_id": lesson_id},
        {
            "$set": {
                "completed": True,
                "score": score,
                "completed_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    # Award coins based on score
    coins_earned = score * 2  # 2 coins per correct answer
    
    # Update user avatar
    await db.user_avatars.update_one(
        {"user_id": user_id},
        {
            "$inc": {
                "total_coins": coins_earned,
                "available_coins": coins_earned,
                "experience_points": score * 5
            }
        },
        upsert=True
    )
    
    # Record transaction
    transaction = {
        "id": str(uuid.uuid4()),
        "user_id": user_id,
        "amount": coins_earned,
        "source": "lesson_completion",
        "description": f"Përfundoi mësimin {lesson_id}",
        "quiz_score": score,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    await db.coins_transactions.insert_one(transaction)
    
    return {"success": True, "coins_earned": coins_earned, "score": score}

@router.get("/progress/{user_id}")
async def get_user_dashboard_progress(user_id: str):
    """Get user progress data for dashboard"""
    try:
        # Get basic stats
        total_lessons = await db.lesson_progress.count_documents({"user_id": user_id, "completed": True})
        total_quizzes = await db.quiz_progress.count_documents({"user_id": user_id, "completed": True})
        
        # Get average score
        quiz_results = await db.quiz_progress.find(
            {"user_id": user_id, "score": {"$exists": True}},
            {"_id": 0, "score": 1}
        ).to_list(100)
        
        avg_score = sum(q.get("score", 0) for q in quiz_results) / len(quiz_results) if quiz_results else 0
        
        return {
            "stats": {
                "total_lessons_completed": total_lessons,
                "total_quizzes_completed": total_quizzes,
                "average_score": round(avg_score, 1),
                "total_xp": 0  # Placeholder
            }
        }
    except Exception as e:
        # Return empty stats if error
        return {"stats": {"total_lessons_completed": 0, "total_quizzes_completed": 0, "average_score": 0, "total_xp": 0}}

@router.get("/lessons/progress/{user_id}")
async def get_user_lesson_progress(user_id: str, lesson_id: Optional[str] = None):
    """Merr progresin e mësimeve për një user"""
    query = {"user_id": user_id}
    if lesson_id:
        query["lesson_id"] = lesson_id
    
    progress = await db.lesson_progress.find(query, {"_id": 0}).to_list(100)
    
    return progress


# ========== ENHANCED LESSONS (MyMaths + Atom Fusion) ==========

@router.get("/enhanced-lessons")
async def get_enhanced_lessons(
    subject_id: Optional[str] = None,
    grade: Optional[int] = None
):
    """Get all enhanced interactive lessons"""
    try:
        query = {}
        if subject_id:
            query["subject_id"] = subject_id
        if grade:
            query["grade"] = grade
        
        lessons = await db.enhanced_lessons.find(query, {"_id": 0}).sort("order", 1).to_list(100)
        return lessons
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/enhanced-lessons/{lesson_id}")
async def get_enhanced_lesson(lesson_id: str):
    """Get specific enhanced lesson"""
    try:
        # Try both 'id' and 'lesson_id' fields for compatibility
        lesson = await db.enhanced_lessons.find_one({"$or": [{"lesson_id": lesson_id}, {"id": lesson_id}]}, {"_id": 0})
        if not lesson:
            raise HTTPException(status_code=404, detail="Lesson not found")
        return lesson
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/enhanced-lessons/progress/{user_id}")
async def get_user_enhanced_progress(user_id: str, subject_id: Optional[str] = None):
    """Get user's progress for enhanced lessons"""
    try:
        query = {"user_id": user_id}
        if subject_id:
            query["subject_id"] = subject_id
        
        progress_records = await db.enhanced_lesson_progress.find(query, {"_id": 0}).to_list(100)
        return progress_records
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/enhanced-lessons/progress/{user_id}/{lesson_id}")
async def get_enhanced_lesson_progress(user_id: str, lesson_id: str):
    """Get user's progress for a specific enhanced lesson"""
    try:
        progress = await db.enhanced_lesson_progress.find_one(
            {"user_id": user_id, "lesson_id": lesson_id},
            {"_id": 0}
        )
        
        if not progress:
            return {
                "user_id": user_id,
                "lesson_id": lesson_id,
                "current_slide": 0,
                "current_phase": "teaching",
                "completed": False,
                "slide_progress": {},
                "started_at": None
            }
        
        return progress
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/enhanced-lessons/progress/{user_id}/{lesson_id}/update")
async def update_enhanced_lesson_progress(
    user_id: str,
    lesson_id: str,
    update_data: EnhancedLessonProgressUpdate
):
    """Update user's progress for an enhanced lesson"""
    try:
        import traceback
        print(f"[DEBUG] Updating progress for user={user_id}, lesson={lesson_id}")
        print(f"[DEBUG] Update data: {update_data}")
        
        # Find existing progress
        progress = await db.enhanced_lesson_progress.find_one({
            "user_id": user_id,
            "lesson_id": lesson_id
        })
        
        print(f"[DEBUG] Existing progress: {progress is not None}")
        
        if not progress:
            # Create new progress
            progress = {
                "id": str(uuid.uuid4()),
                "user_id": user_id,
                "lesson_id": lesson_id,
                "current_slide": update_data.current_slide or 0,
                "current_phase": update_data.current_phase or "teaching",
                "completed": False,
                "slide_progress": {},
                "started_at": datetime.now(timezone.utc).isoformat()
            }
        
        # Update fields
        if update_data.current_slide is not None:
            progress["current_slide"] = update_data.current_slide
        if update_data.current_phase is not None:
            progress["current_phase"] = update_data.current_phase
        if update_data.slide_progress is not None:
            if "slide_progress" not in progress:
                progress["slide_progress"] = {}
            # Ensure slide_progress is a dict, not a list
            if not isinstance(progress["slide_progress"], dict):
                progress["slide_progress"] = {}
            progress["slide_progress"].update(update_data.slide_progress)
        
        progress["updated_at"] = datetime.now(timezone.utc).isoformat()
        
        print(f"[DEBUG] About to upsert progress...")
        
        # Upsert
        await db.enhanced_lesson_progress.update_one(
            {"user_id": user_id, "lesson_id": lesson_id},
            {"$set": progress},
            upsert=True
        )
        
        print(f"[DEBUG] Upsert successful!")
        
        return {"success": True, "progress": progress}
    except Exception as e:
        import traceback
        error_detail = traceback.format_exc()
        print(f"[ERROR] Exception in update_enhanced_lesson_progress: {error_detail}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/enhanced-lessons/progress/{user_id}/{lesson_id}/complete")
async def complete_enhanced_lesson(user_id: str, lesson_id: str):
    """Mark an enhanced lesson as complete and award coins"""
    try:
        # Get lesson to calculate coins
        lesson = await db.enhanced_lessons.find_one({"lesson_id": lesson_id}, {"_id": 0})
        
        if not lesson:
            raise HTTPException(status_code=404, detail="Lesson not found")
        
        # Get progress to check mastery
        progress = await db.enhanced_lesson_progress.find_one({
            "user_id": user_id,
            "lesson_id": lesson_id
        })
        
        # Calculate score based on slide progress
        total_slides = len(lesson.get("slides", []))
        completed_slides = len(progress.get("slide_progress", {})) if progress else 0
        score_percentage = (completed_slides / total_slides * 100) if total_slides > 0 else 0
        
        # Award coins (10 base + bonus for mastery)
        mastery_achieved = score_percentage >= 80
        coins_earned = 15 if mastery_achieved else 10
        
        # Update progress
        await db.enhanced_lesson_progress.update_one(
            {"user_id": user_id, "lesson_id": lesson_id},
            {
                "$set": {
                    "completed": True,
                    "completed_at": datetime.now(timezone.utc).isoformat(),
                    "final_score": score_percentage
                }
            },
            upsert=True
        )
        
        # Update user avatar coins
        await db.user_avatars.update_one(
            {"user_id": user_id},
            {
                "$inc": {
                    "total_coins": coins_earned,
                    "available_coins": coins_earned,
                    "experience_points": int(score_percentage)
                }
            },
            upsert=True
        )
        
        # Record transaction
        transaction = {
            "id": str(uuid.uuid4()),
            "user_id": user_id,
            "amount": coins_earned,
            "source": "enhanced_lesson_completion",
            "description": f"Përfundoi mësimin {lesson.get('title_sq', lesson_id)}",
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        await db.coin_transactions.insert_one(transaction)
        
        return {
            "success": True,
            "coins_earned": coins_earned,
            "mastery_achieved": mastery_achieved,
            "score": score_percentage
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ========== DIASPORA HUB CONTENT ==========

@router.get("/diaspora/historical-figures")
async def get_historical_figures():
    """Get Albanian historical figures"""
    try:
        figures = await db.historical_figures.find({}, {"_id": 0}).to_list(100)
        return figures
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/diaspora/albanian-books")
async def get_albanian_books():
    """Get famous Albanian books"""
    try:
        books = await db.albanian_books.find({}, {"_id": 0}).to_list(100)
        return books
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============ RECOMMENDATIONS ENDPOINT ============

@router.get("/recommendations/student/{student_id}")
async def get_student_recommendations(student_id: str):
    """
    Krijoj rekomandime inteligjente për studentin bazuar në:
    - Historinë e mësimeve
    - Rezultatet e kuizeve
    - Lëndët më të dobëta
    - Aktivitetin e fundit
    """
    try:
        recommendations = []
        
        # 1. Merr të gjitha kuizet e studentit
        quiz_results = await db.quiz_results.find(
            {"user_id": student_id}
        ).sort("created_at", -1).to_list(100)
        
        # 2. Merr progresin e mësimeve
        lesson_progress = await db.lesson_progress.find(
            {"student_id": student_id}
        ).sort("last_accessed", -1).to_list(100)
        
        # 3. Analizo rezultatet e kuizeve për të gjetur lëndët e dobëta
        subject_scores = {}
        for result in quiz_results[:10]:  # 10 kuizet e fundit
            subject = result.get('subject', 'general')
            score = result.get('score', 0)
            
            if subject not in subject_scores:
                subject_scores[subject] = []
            subject_scores[subject].append(score)
        
        # Llogarit mesataret për çdo lëndë
        subject_averages = {}
        for subject, scores in subject_scores.items():
            subject_averages[subject] = sum(scores) / len(scores) if scores else 0
        
        # 4. REKOMANDIM 1: Bazuar në rezultatin e fundit
        if quiz_results:
            last_quiz = quiz_results[0]
            last_score = last_quiz.get('score', 0)
            last_subject = last_quiz.get('subject', 'math')
            
            if last_score < 70:
                # Rezultat i ulët → sugjero mësim
                recommendations.append({
                    "type": "lesson",
                    "reason": "low_score",
                    "title": f"Përmirëso njohuritë në {last_subject.title()}",
                    "description": f"Mori {last_score}% në kuizin e fundit. Praktiko më shumë!",
                    "subject": last_subject,
                    "priority": "high",
                    "link": "/lesson-select",
                    "icon": "📚"
                })
            elif last_score >= 90:
                # Rezultat i lartë → sugjero nivel më të lartë
                recommendations.append({
                    "type": "quiz",
                    "reason": "high_score",
                    "title": f"Sfidë: Kuiz i Avancuar në {last_subject.title()}",
                    "description": f"Shkëlqyer! Mori {last_score}%. Provo një sfidë më të vështirë!",
                    "subject": last_subject,
                    "priority": "medium",
                    "link": f"/subject-quizzes?userId={student_id}",
                    "icon": "🏆"
                })
        
        # 5. REKOMANDIM 2: Bazuar në lëndën më të dobët
        if subject_averages:
            weakest_subject = min(subject_averages, key=subject_averages.get)
            weakest_score = subject_averages[weakest_subject]
            
            if weakest_score < 75:
                recommendations.append({
                    "type": "lesson",
                    "reason": "weak_subject",
                    "title": f"Forco njohuritë në {weakest_subject.title()}",
                    "description": f"Mesatarja: {int(weakest_score)}%. Le të përmirësohemi!",
                    "subject": weakest_subject,
                    "priority": "high",
                    "link": "/lesson-select",
                    "icon": "💪"
                })
        
        # 6. REKOMANDIM 3: Bazuar në mësimin e fundit
        if lesson_progress:
            last_lesson = lesson_progress[0]
            lesson_subject = last_lesson.get('lesson_id', '').split('-')[0] if last_lesson.get('lesson_id') else 'math'
            
            recommendations.append({
                "type": "quiz",
                "reason": "after_lesson",
                "title": f"Testo njohuritë e reja!",
                "description": f"Sapo mbarove një mësim. Bëj një kuiz për të praktikuar!",
                "subject": lesson_subject,
                "priority": "medium",
                "link": f"/subject-quizzes?userId={student_id}",
                "icon": "📝"
            })
        
        # 7. REKOMANDIM 4: Nëse nuk ka aktivitet të fundit
        if not quiz_results and not lesson_progress:
            recommendations.append({
                "type": "quiz",
                "reason": "no_activity",
                "title": "Fillo të mësosh sot! 🌟",
                "description": "Zgjidhni një kuiz të lehtë për të filluar!",
                "subject": "math",
                "priority": "medium",
                "link": f"/subject-quizzes?userId={student_id}",
                "icon": "🎯"
            })
        
        # 8. REKOMANDIM 5: Times Table Rock Stars (nëse është matematikë e dobët)
        if 'math' in subject_averages and subject_averages['math'] < 80:
            recommendations.append({
                "type": "game",
                "reason": "practice_math",
                "title": "Times Table Rock Stars 🎸",
                "description": "Praktiko shumëzimin me lojë argëtuese!",
                "subject": "math",
                "priority": "medium",
                "link": "/times-table-rock-stars",
                "icon": "🎸"
            })
        
        # Rendit sipas prioritetit
        priority_order = {"high": 0, "medium": 1, "low": 2}
        recommendations.sort(key=lambda x: priority_order.get(x['priority'], 3))
        
        # Kthe vetëm 3 rekomandimet më të rëndësishme
        return recommendations[:3]
        
    except Exception as e:
        print(f"Error getting recommendations: {e}")
        # Nëse ka error, kthen rekomandime bazike
        return [
            {
                "type": "quiz",
                "reason": "default",
                "title": "Fillo me një kuiz! 📝",
                "description": "Zgjidhni një kuiz për të praktikuar!",
                "subject": "math",
                "priority": "medium",
                "link": f"/subject-quizzes?userId={student_id}",
                "icon": "📝"
            },
            {
                "type": "lesson",
                "reason": "default",
                "title": "Mëso diçka të re! 📚",
                "description": "Eksploro mësimet interaktive!",
                "subject": "math",
                "priority": "medium",
                "link": "/lesson-select",
                "icon": "📚"
            }
        ]

