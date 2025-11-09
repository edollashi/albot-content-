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
