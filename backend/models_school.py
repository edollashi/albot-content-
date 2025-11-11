"""
Models for School System - ALBOT EDU
Supports: Schools, Classes, Teachers, Students, Curriculum
"""
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional, Dict
from datetime import datetime, timezone
import uuid


# ============ SCHOOL MODELS ============

class School(BaseModel):
    """Shkolla - School entity"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str  # "Shkolla 9-vjeçare 'Fan Noli'"
    city: str  # "Tiranë"
    address: Optional[str] = None
    director_name: Optional[str] = None
    contact_email: Optional[EmailStr] = None
    contact_phone: Optional[str] = None
    active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class SchoolCreate(BaseModel):
    name: str
    city: str
    address: Optional[str] = None
    director_name: Optional[str] = None
    contact_email: Optional[EmailStr] = None
    contact_phone: Optional[str] = None


# ============ CLASS MODELS ============

class ClassRoom(BaseModel):
    """Klasa - Classroom entity"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    school_id: str
    grade: int  # 1-12 (klasa)
    section: str  # "A", "B", "C"
    academic_year: str  # "2024-2025"
    teacher_id: Optional[str] = None
    student_count: int = 0
    active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ClassRoomCreate(BaseModel):
    school_id: str
    grade: int
    section: str
    academic_year: str
    teacher_id: Optional[str] = None


# ============ TEACHER MODELS ============

class Teacher(BaseModel):
    """Mësuesi - Teacher entity"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: EmailStr
    school_id: str
    subjects: List[str] = []  # ["math", "science"]
    classes: List[str] = []  # List of class IDs
    phone: Optional[str] = None
    active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class TeacherCreate(BaseModel):
    name: str
    email: EmailStr
    school_id: str
    subjects: List[str] = []
    phone: Optional[str] = None


# ============ STUDENT MODELS ============

class Student(BaseModel):
    """Nxënësi - Student entity"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    school_id: str
    class_id: str
    grade: int  # 1-12
    email: Optional[EmailStr] = None
    parent_email: Optional[EmailStr] = None
    parent_phone: Optional[str] = None
    language: str = "sq"
    active: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StudentCreate(BaseModel):
    name: str
    school_id: str
    class_id: str
    grade: int
    email: Optional[EmailStr] = None
    parent_email: Optional[EmailStr] = None
    parent_phone: Optional[str] = None
    language: str = "sq"


# ============ CURRICULUM MODELS ============

class CurriculumUnit(BaseModel):
    """Njësia Mësimore - Curriculum Unit"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    subject_id: str  # "math", "science", etc.
    grade: int  # 1-12
    unit_number: int  # 1, 2, 3...
    name_sq: str  # "Numrat deri në 100,000"
    name_en: str
    description_sq: str
    description_en: str
    topics: List[str] = []  # ["Leximi i numrave", "Vlera vendore", ...]
    weeks: int = 1  # Sa javë zgjat kjo njësi
    hours_per_week: int = 5  # Orë në javë
    order: int = 1
    learning_objectives_sq: List[str] = []
    learning_objectives_en: List[str] = []

class CurriculumUnitCreate(BaseModel):
    subject_id: str
    grade: int
    unit_number: int
    name_sq: str
    name_en: str
    description_sq: str
    description_en: str
    topics: List[str] = []
    weeks: int = 1
    hours_per_week: int = 5
    order: int = 1
    learning_objectives_sq: List[str] = []
    learning_objectives_en: List[str] = []


# ============ ASSIGNMENT MODELS ============

class Assignment(BaseModel):
    """Detyra - Teacher assignment to class"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    teacher_id: str
    class_id: str
    quiz_ids: List[str]  # Kuizet që duhet të plotësohen
    title_sq: str
    title_en: str
    description_sq: Optional[str] = None
    description_en: Optional[str] = None
    due_date: Optional[datetime] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class AssignmentCreate(BaseModel):
    teacher_id: str
    class_id: str
    quiz_ids: List[str]
    title_sq: str
    title_en: str
    description_sq: Optional[str] = None
    description_en: Optional[str] = None
    due_date: Optional[datetime] = None


# ============ TIMETABLE MODELS ============

class TimetableEntry(BaseModel):
    """Orari Mësimor - Timetable entry"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    class_id: str
    subject_id: str
    day_of_week: int  # 0=Monday, 1=Tuesday, ..., 4=Friday
    period: int  # 1, 2, 3, 4, 5 (ora e parë, e dytë, etj.)
    time_start: str  # "08:00"
    time_end: str  # "08:45"
    teacher_id: Optional[str] = None

class TimetableEntryCreate(BaseModel):
    class_id: str
    subject_id: str
    day_of_week: int
    period: int
    time_start: str
    time_end: str
    teacher_id: Optional[str] = None


# ============ WEEKLY SCHEDULE CONFIG ============

class WeeklySchedule(BaseModel):
    """Struktura javore e orarit për një klasë"""
    grade: int
    subject_hours: Dict[str, int]  # {"math": 5, "science": 3, ...}
    total_hours_per_week: int

# Official curriculum hours per subject (MASR Standard)
CURRICULUM_HOURS = {
    1: {
        "albanian": 7,
        "math": 5,
        "science": 2,
        "art": 2,
        "music": 1,
        "physical_education": 2
    },
    2: {
        "albanian": 7,
        "math": 5,
        "science": 2,
        "english": 2,
        "art": 2,
        "music": 1,
        "physical_education": 2
    },
    3: {
        "albanian": 6,
        "math": 5,
        "science": 2,
        "english": 2,
        "art": 2,
        "music": 1,
        "physical_education": 2
    },
    4: {
        "math": 5,
        "albanian": 5,
        "science": 3,
        "history": 2,
        "geography": 2,
        "english": 2,
        "art": 2,
        "physical_education": 2,
        "music": 1
    },
    5: {
        "math": 5,
        "albanian": 5,
        "science": 3,
        "history": 2,
        "geography": 2,
        "english": 3,
        "art": 2,
        "physical_education": 2,
        "music": 1
    },
    6: {
        "math": 5,
        "albanian": 5,
        "biology": 2,
        "physics": 2,
        "chemistry": 2,
        "history": 2,
        "geography": 2,
        "english": 3,
        "art": 1,
        "physical_education": 2,
        "music": 1
    },
    7: {
        "math": 5,
        "albanian": 4,
        "biology": 2,
        "physics": 2,
        "chemistry": 2,
        "history": 2,
        "geography": 2,
        "english": 3,
        "art": 1,
        "physical_education": 2,
        "music": 1
    },
    8: {
        "math": 5,
        "albanian": 4,
        "biology": 2,
        "physics": 2,
        "chemistry": 2,
        "history": 2,
        "geography": 2,
        "english": 3,
        "physical_education": 2
    },
    9: {
        "math": 5,
        "albanian": 4,
        "biology": 2,
        "physics": 3,
        "chemistry": 2,
        "history": 2,
        "geography": 2,
        "english": 3,
        "physical_education": 2
    },
    10: {
        "math": 5,
        "albanian": 4,
        "biology": 2,
        "physics": 3,
        "chemistry": 3,
        "history": 2,
        "english": 3,
        "physical_education": 2,
        "philosophy": 1
    },
    11: {
        "math": 5,
        "albanian": 4,
        "biology": 2,
        "physics": 3,
        "chemistry": 3,
        "history": 2,
        "english": 3,
        "physical_education": 2,
        "philosophy": 1
    },
    12: {
        "math": 5,
        "albanian": 4,
        "biology": 2,
        "physics": 3,
        "chemistry": 3,
        "history": 2,
        "english": 3,
        "physical_education": 2,
        "philosophy": 1
    }
}


# ============ MESSAGING MODELS ============

class Message(BaseModel):
    """Mesazhi - Communication between parents and teachers"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    sender_id: str  # Parent or Teacher ID
    sender_type: str  # "parent" or "teacher"
    receiver_id: str  # Parent or Teacher ID
    receiver_type: str  # "parent" or "teacher"
    student_id: Optional[str] = None  # Related student
    subject: str  # Message subject
    message: str  # Message content
    read: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class MessageCreate(BaseModel):
    sender_id: str
    sender_type: str
    receiver_id: str
    receiver_type: str
    student_id: Optional[str] = None
    subject: str
    message: str


# ============ APPOINTMENT MODELS ============

class Appointment(BaseModel):
    """Takimi - Appointment between parents and teachers"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    parent_id: str
    teacher_id: str
    student_id: str
    requested_date: datetime  # When parent wants to meet
    requested_time: str  # "10:00-11:00"
    reason: str  # Purpose of meeting
    status: str = "pending"  # "pending", "approved", "rejected", "completed"
    teacher_notes: Optional[str] = None
    location: Optional[str] = None  # "Office Room 12"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class AppointmentCreate(BaseModel):
    parent_id: str
    teacher_id: str
    student_id: str
    requested_date: datetime
    requested_time: str
    reason: str

class AppointmentUpdate(BaseModel):
    status: str  # "approved", "rejected", "completed"
    teacher_notes: Optional[str] = None
    location: Optional[str] = None


# ============ AVATAR & GAMIFICATION MODELS ============

class AvatarItem(BaseModel):
    """Artikuj për avatarë - rroba, aksesorë, dekorime"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name_sq: str  # "Këmishë e Kuqe"
    name_en: str  # "Red Shirt"
    category: str  # "body", "hair", "face", "accessory", "background"
    image_url: Optional[str] = None  # URL or emoji
    cost: int  # Sa monedha kushton
    rarity: str = "common"  # "common", "rare", "epic", "legendary"
    description_sq: Optional[str] = None
    description_en: Optional[str] = None
    emoji: Optional[str] = None  # Emoji representation

class UserAvatar(BaseModel):
    """Avatari i përdoruesit"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    total_coins: int = 0  # Total monedha të fituara
    coins_spent: int = 0  # Monedha të shpenzuara
    available_coins: int = 0  # Monedha të disponueshme
    owned_items: List[str] = []  # Lista e ID-ve të artikujve në pronësi
    equipped_items: Dict[str, str] = {}  # {"body": "item-id", "hair": "item-id", ...}
    level: int = 1
    experience_points: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class AvatarItemPurchase(BaseModel):
    user_id: str
    item_id: str

class AvatarItemEquip(BaseModel):
    user_id: str
    item_id: str
    category: str  # Which slot to equip to

class CoinsTransaction(BaseModel):
    """Transaksion monedhe"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    amount: int  # Positive for earning, negative for spending
    source: str  # "quiz_completion", "times_table", "daily_bonus", "shop_purchase"
    description: str
    quiz_score: Optional[int] = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# ============ ATTENDANCE MODELS ============

class Attendance(BaseModel):
    """Mungesat - Student attendance tracking"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    student_id: str
    class_id: str
    teacher_id: str
    date: str  # "2025-01-15" format
    attendance_type: str  # "daily" for 3-5 age, "hourly" for 5-18 age
    period: Optional[int] = None  # 1-5 for hourly attendance, None for daily
    subject_id: Optional[str] = None  # Only for hourly attendance
    status: str  # "present", "absent", "late", "excused"
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    created_by: str  # Teacher ID who marked attendance

class AttendanceCreate(BaseModel):
    student_id: str
    class_id: str
    teacher_id: str
    date: str
    attendance_type: str
    period: Optional[int] = None
    subject_id: Optional[str] = None
    status: str
    notes: Optional[str] = None


# ============ GRADE MODELS ============

class Grade(BaseModel):
    """Notat - Student grades (1-5 scale)"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    student_id: str
    class_id: str
    teacher_id: str
    subject_id: str
    quiz_id: Optional[str] = None  # If grade is for a quiz
    grade_value: int = Field(ge=1, le=5)  # 1-5 (validation)
    grade_type: str  # "quiz", "test", "homework", "participation", "midterm", "final"
    description: Optional[str] = None  # "Kuizi i parë - Thyesat"
    date: str  # "2025-01-15"
    semester: int  # 1 or 2
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    created_by: str  # Teacher ID who gave the grade

class GradeCreate(BaseModel):
    student_id: str
    class_id: str
    teacher_id: str
    subject_id: str
    quiz_id: Optional[str] = None
    grade_value: int = Field(ge=1, le=5)  # 1-5 (validation)
    grade_type: str
    description: Optional[str] = None
    date: str
    semester: int
    notes: Optional[str] = None


# ============ NOTIFICATION MODELS ============

class Notification(BaseModel):
    """Njoftimet - Notifications for parents"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    recipient_id: str  # Parent ID
    recipient_type: str = "parent"  # "parent", "teacher", "student"
    sender_id: Optional[str] = None  # Teacher/System ID
    notification_type: str  # "absence", "grade", "message", "announcement", "reminder"
    title_sq: str
    title_en: str
    message_sq: str
    message_en: str
    student_id: Optional[str] = None  # Related student
    related_id: Optional[str] = None  # ID of attendance/grade/message
    read: bool = False
    priority: str = "normal"  # "low", "normal", "high", "urgent"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class NotificationCreate(BaseModel):
    recipient_id: str
    recipient_type: str = "parent"
    sender_id: Optional[str] = None
    notification_type: str
    title_sq: str
    title_en: str
    message_sq: str
    message_en: str
    student_id: Optional[str] = None
    related_id: Optional[str] = None
    priority: str = "normal"


# ============ DICTIONARY MODELS ============

class DictionaryEntry(BaseModel):
    """Fjalori Shqip - Albanian Dictionary"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    word: str  # Fjala
    definition: str  # Përkufizimi
    synonyms: List[str] = []  # Sinonime
    antonyms: List[str] = []  # Antonime
    examples: List[str] = []  # Shembuj në fjali
    etymology: Optional[str] = None  # Etimologjia/prejardhja
    part_of_speech: Optional[str] = None  # "emër", "folje", "mbiemër", "ndajfolje"
    pronunciation: Optional[str] = None  # Si shqiptohet


# ============ LESSON MODELS (MyMaths-style) ============

class LessonSlide(BaseModel):
    """Single slide in a lesson"""
    model_config = ConfigDict(extra="ignore")
    slide_number: int  # 1, 2, 3...
    slide_type: str  # "teaching", "example", "question", "practice"
    title_sq: Optional[str] = None
    title_en: Optional[str] = None
    content_sq: str  # Main content/explanation
    content_en: str
    image_url: Optional[str] = None  # Visual aid (dominoes, number line, etc.)
    audio_url: Optional[str] = None  # Audio explanation (play button)
    
    # For question slides
    question_type: Optional[str] = None  # "fill_blank", "multiple_choice", "drag_drop", "sequence"
    question_sq: Optional[str] = None
    question_en: Optional[str] = None
    options: List[str] = []  # For multiple choice
    correct_answer: Optional[str] = None  # The correct answer
    explanation_sq: Optional[str] = None  # Why this is correct
    explanation_en: Optional[str] = None
    
    # Interactive elements
    interactive_data: Optional[Dict] = None  # JSON for dominoes, number lines, etc.

class Lesson(BaseModel):
    """Mësimi - Interactive Lesson (MyMaths style)"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    lesson_id: str  # Unique identifier like "math_2b_doubles"
    subject_id: str  # "math", "albanian", "science"
    grade: int  # 1-12
    chapter_number: str  # "2B", "3A", etc.
    
    # Titles
    title_sq: str  # "Dyfishat"
    title_en: str  # "Doubles"
    
    # Objectives
    objectives_sq: List[str]  # ["Të njohë numrat çiftë", "Të përdorë dominoes"]
    objectives_en: List[str]
    
    # Lesson content
    slides: List[LessonSlide]  # 8-12 slides per lesson
    total_questions: int  # How many practice questions
    
    # Metadata
    difficulty: str = "easy"  # "easy", "medium", "hard"
    estimated_time: int = 20  # Minutes
    requires_calculator: bool = False  # "No calc" mode
    
    # Tracking
    order: int = 1  # Order within chapter
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class LessonProgress(BaseModel):
    """Progresi i mësimit për një student"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    lesson_id: str
    current_slide: int = 1  # Which slide they're on
    completed_slides: List[int] = []  # Which slides they've completed
    answers: Dict[str, str] = {}  # {"slide_5": "answer", ...}
    score: Optional[int] = None  # Final score if completed
    completed: bool = False
    started_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: Optional[datetime] = None


# ============ ENHANCED LESSON PROGRESS MODELS ============

class EnhancedLessonProgressUpdate(BaseModel):
    """Data for updating enhanced lesson progress"""
    current_slide: Optional[int] = None
    current_phase: Optional[str] = None
    slide_progress: Optional[Dict] = None

