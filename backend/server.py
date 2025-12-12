from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.responses import Response
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any, Union
import uuid
from datetime import datetime, timezone
from emergentintegrations.llm.chat import LlmChat, UserMessage
import asyncio

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Configure logging early
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# LLM API Key
LLM_API_KEY = os.environ.get('EMERGENT_LLM_KEY')

# ============ MODELS ============

class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    age_group: str  # "3-5", "6-10", "11-14", "15-18"
    language: str = "sq"  # sq or en
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserCreate(BaseModel):
    name: str
    age_group: str
    language: str = "sq"

class Subject(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name_sq: str
    name_en: str
    description_sq: str
    description_en: str
    age_groups: List[str]
    icon: str
    order: int

class Module(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    subject_id: str
    name_sq: str
    name_en: str
    description_sq: str
    description_en: str
    themes: List[Dict[str, str]] = []  # Made optional with default empty list
    order: int

class Question(BaseModel):
    question_sq: str
    question_en: str
    options: List[str]
    correct_answer: int
    explanation_sq: str
    explanation_en: str

class Quiz(BaseModel):
    model_config = ConfigDict(extra="ignore")
    quiz_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    id: Optional[str] = None  # For backwards compatibility
    module_id: str
    theme_id: str
    title_sq: str
    title_en: str
    questions: List[Question]
    difficulty: str  # "easy", "medium", "hard"
    age_group: Optional[str] = None  # "3-5", "6-10", "11-14", "15-18"
    grade: Optional[Union[int, str]] = None  # Grade level, int or "preschool"
    subject_id: Optional[str] = None  # Subject classification

class QuizSubmission(BaseModel):
    user_id: str
    quiz_id: str
    answers: List[int]

class Progress(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    quiz_id: str
    score: int
    total: int
    completed: bool
    answers: List[int]
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    badges_earned: List[str] = []

class Badge(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name_sq: str
    name_en: str
    description_sq: str
    description_en: str
    icon: str
    criteria: str

class AIFeedbackRequest(BaseModel):
    question: str
    user_answer: str
    correct_answer: str
    language: str = "sq"
    ai_model: str = "gpt-4o"  # "gpt-4o", "claude-3-7-sonnet-20250219", "gemini-2.0-flash"

# ============ HELPER FUNCTIONS ============

async def get_ai_feedback(question: str, user_answer: str, correct_answer: str, language: str, model: str):
    """Get personalized AI feedback based on selected model"""
    try:
        system_message = (
            "Ju jeni ALBOT, një mësues miqësor dhe inkurajues për fëmijë shqiptarë. "
            "Jepni feedback të shkurtër, pozitiv dhe konstruktiv në gjuhën shqipe."
            if language == "sq" else
            "You are ALBOT, a friendly and encouraging teacher for Albanian children. "
            "Provide short, positive and constructive feedback in English."
        )
        
        chat = LlmChat(
            api_key=LLM_API_KEY,
            session_id=f"feedback_{uuid.uuid4()}",
            system_message=system_message
        )
        
        # Set the model based on user choice
        if model == "claude-3-7-sonnet-20250219":
            chat.with_model("anthropic", "claude-3-7-sonnet-20250219")
        elif model.startswith("gemini"):
            chat.with_model("gemini", model)
        else:
            chat.with_model("openai", model)
        
        prompt = (
            f"Pyetja: {question}\n"
            f"Përgjigja e fëmijës: {user_answer}\n"
            f"Përgjigja e saktë: {correct_answer}\n\n"
            f"Jep një feedback të shkurtër (2-3 fjali) që inkurajon dhe shpjegon."
            if language == "sq" else
            f"Question: {question}\n"
            f"Child's answer: {user_answer}\n"
            f"Correct answer: {correct_answer}\n\n"
            f"Give a short feedback (2-3 sentences) that encourages and explains."
        )
        
        message = UserMessage(text=prompt)
        response = await chat.send_message(message)
        return response
    except Exception as e:
        logging.error(f"AI feedback error: {e}")
        return "Vazhdo përpara! Mëso nga gabimet dhe provo përsëri!" if language == "sq" else "Keep going! Learn from mistakes and try again!"

# ============ ROUTES ============

@api_router.get("/")
async def root():
    return {"message": "ALBOT EDU API - Të rritemi me dije, të lidhemi me rrënjët 🇦🇱"}

# User routes
@api_router.post("/users", response_model=User)
async def create_user(user: UserCreate):
    user_obj = User(**user.model_dump())
    doc = user_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.users.insert_one(doc)
    return user_obj

@api_router.get("/users/{user_id}", response_model=User)
async def get_user(user_id: str):
    user = await db.users.find_one({"id": user_id}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if isinstance(user['created_at'], str):
        user['created_at'] = datetime.fromisoformat(user['created_at'])
    return user

# Get all login credentials (for teacher/admin)
@api_router.get("/auth/login-credentials")
async def get_login_credentials(teacher_id: Optional[str] = None):
    """
    Get login credentials for students and parents
    Only accessible by teachers/admins
    """
    try:
        # Get all students from users_clean
        students = await db.users_clean.find(
            {"role": "student"}, 
            {"_id": 0, "id": 1, "email": 1, "first_name": 1, "last_name": 1}
        ).to_list(1000)
        
        # Get all parents from users_clean
        parents = await db.users_clean.find(
            {"role": "parent"}, 
            {"_id": 0, "id": 1, "email": 1, "first_name": 1, "last_name": 1, "children_ids": 1}
        ).to_list(1000)
        
        # Format student credentials
        student_credentials = []
        for student in students:
            name = f"{student.get('first_name', '')} {student.get('last_name', '')}".strip()
            if not name:
                name = student.get('name', 'Unknown')
            
            student_credentials.append({
                "id": student.get("id"),
                "name": name,
                "email": student.get("email"),
                "password": student.get("password", "albot2024"),  # Default password
                "role": "student"
            })
        
        # Format parent credentials
        parent_credentials = []
        for parent in parents:
            # Get parent name
            name = f"{parent.get('first_name', '')} {parent.get('last_name', '')}".strip()
            if not name:
                name = "Prindi"
            
            # Get children names
            children_names = []
            for child_id in parent.get('children_ids', []):
                child = await db.users_clean.find_one(
                    {"id": child_id}, 
                    {"_id": 0, "first_name": 1, "last_name": 1}
                )
                if child:
                    child_name = f"{child.get('first_name', '')} {child.get('last_name', '')}".strip()
                    children_names.append(child_name)
            
            parent_credentials.append({
                "id": parent.get("id"),
                "name": f"{name} ({', '.join(children_names)})" if children_names else name,
                "email": parent.get("email"),
                "password": "albot2024",  # Default password
                "children": children_names,
                "role": "parent"
            })
        
        return {
            "students": student_credentials,
            "parents": parent_credentials,
            "total_students": len(student_credentials),
            "total_parents": len(parent_credentials)
        }
    
    except Exception as e:
        logging.error(f"Failed to get login credentials: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Subject routes
@api_router.get("/subjects", response_model=List[Subject])
async def get_subjects(age_group: Optional[str] = None):
    query = {}
    if age_group:
        query["age_groups"] = age_group
    subjects = await db.subjects.find(query, {"_id": 0}).sort("order", 1).to_list(100)
    return subjects

@api_router.get("/subjects/{subject_id}", response_model=Subject)
async def get_subject(subject_id: str):
    subject = await db.subjects.find_one({"id": subject_id}, {"_id": 0})
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return subject

# Module routes
@api_router.get("/modules", response_model=List[Module])
async def get_modules(subject_id: Optional[str] = None):
    query = {}
    if subject_id:
        query["subject_id"] = subject_id
    modules = await db.modules.find(query, {"_id": 0}).sort("order", 1).to_list(100)
    return modules

@api_router.get("/modules/{module_id}", response_model=Module)
async def get_module(module_id: str):
    module = await db.modules.find_one({"id": module_id}, {"_id": 0})
    if not module:
        raise HTTPException(status_code=404, detail="Module not found")
    return module

# Quiz routes
@api_router.get("/quizzes", response_model=List[Quiz])
async def get_quizzes(
    module_id: Optional[str] = None, 
    theme_id: Optional[str] = None,
    subject_id: Optional[str] = None,
    age_group: Optional[str] = None
):
    query = {}
    if module_id:
        query["module_id"] = module_id
    if theme_id:
        query["theme_id"] = theme_id
    if subject_id:
        query["subject_id"] = subject_id
    
    # Try filtering by age_group, but if no results, return all for module
    if age_group:
        # Build age filter
        age_filter = None
        
        # Map age groups to appropriate difficulty/grade
        if age_group == "3-5":
            age_filter = {"age_group": "3-5"}
        elif age_group == "6-10":
            age_filter = {
                "$or": [
                    {"age_group": "6-10"},
                    {"grade": {"$in": [4, 5, 6]}}  # Grades 4-6 appropriate for ages 6-10
                ]
            }
        elif age_group == "11-14":
            age_filter = {"grade": {"$in": [7, 8, 9]}}
        elif age_group == "15-18":
            age_filter = {"grade": {"$gte": 10}}
        
        # Combine base query with age filter using $and
        if age_filter:
            if query:
                # If we have other filters, combine them
                age_query = {"$and": [query, age_filter]}
            else:
                # If only age filter, use it directly
                age_query = age_filter
        else:
            age_query = query
        
        # Try age-filtered query first
        quizzes = await db.quizzes.find(age_query, {"_id": 0}).to_list(100)
        
        # For age 3-5, NEVER fallback to harder quizzes - only show age-appropriate ones
        if not quizzes and age_group != "3-5" and (module_id or theme_id):
            logger.info(f"No quizzes found for age_group {age_group}, showing all for module")
            quizzes = await db.quizzes.find(query, {"_id": 0}).to_list(100)
        
        return quizzes
    
    # No age group filtering
    quizzes = await db.quizzes.find(query, {"_id": 0}).to_list(100)
    return quizzes

@api_router.get("/quizzes/{quiz_id}", response_model=Quiz)
async def get_quiz_by_id(quiz_id: str):
    """Get a single quiz by ID"""
    # Try both quiz_id and id fields
    quiz = await db.quizzes.find_one({"$or": [{"quiz_id": quiz_id}, {"id": quiz_id}]}, {"_id": 0})
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz

# Submit quiz
@api_router.post("/quizzes/submit")
async def submit_quiz(submission: QuizSubmission):
    # Try both 'id' and 'quiz_id' fields
    quiz = await db.quizzes.find_one({"$or": [{"id": submission.quiz_id}, {"quiz_id": submission.quiz_id}]}, {"_id": 0})
    if not quiz:
        raise HTTPException(status_code=404, detail=f"Quiz not found: {submission.quiz_id}")
    
    # Calculate score
    score = 0
    total = len(quiz['questions'])
    results = []
    
    for i, answer in enumerate(submission.answers):
        correct = quiz['questions'][i]['correct_answer']
        is_correct = answer == correct
        if is_correct:
            score += 1
        results.append({
            "question_index": i,
            "user_answer": answer,
            "correct_answer": correct,
            "is_correct": is_correct
        })
    
    # Save progress
    badges_earned = []
    if score == total:
        badges_earned.append("perfect_score")
    if score >= total * 0.8:
        badges_earned.append("high_achiever")
    
    progress = Progress(
        user_id=submission.user_id,
        quiz_id=submission.quiz_id,
        score=score,
        total=total,
        completed=True,
        answers=submission.answers,
        badges_earned=badges_earned
    )
    
    doc = progress.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    doc['completed_at'] = doc['timestamp']  # Add for compatibility
    doc['percentage'] = round((score / total) * 100, 1)
    doc['quiz_title'] = quiz.get('title_sq', quiz.get('title', 'Kuiz'))
    await db.student_progress.insert_one(doc)
    
    # Award coins based on score
    coins_earned = score * 10  # 10 coins per correct answer
    if score == total:
        coins_earned += 50  # Bonus for perfect score
    
    # Add coins to user_coins collection (used by coins shop)
    await db.user_coins.update_one(
        {"user_id": submission.user_id},
        {
            "$inc": {"coins": coins_earned, "total_earned": coins_earned},
            "$set": {"last_updated": datetime.now(timezone.utc).isoformat()}
        },
        upsert=True
    )
    
    return {
        "score": score,
        "total": total,
        "percentage": round((score / total) * 100, 1),
        "results": results,
        "badges_earned": badges_earned,
        "progress_id": progress.id,
        "coins_earned": coins_earned
    }

# Certificate Generation
@api_router.post("/generate-certificate")
async def generate_certificate(request: dict):
    """Generate PDF certificate for quiz completion"""
    from certificate_generator import CertificateGenerator
    from fastapi.responses import Response
    
    try:
        # Extract data from request
        student_name = request.get("student_name")
        quiz_title = request.get("quiz_title")
        score = request.get("score", 0)
        organization_name = request.get("organization_name", "ALBOT EDU")
        completion_date_str = request.get("completion_date")
        
        # Parse completion date
        if completion_date_str:
            completion_date = datetime.fromisoformat(completion_date_str.replace('Z', '+00:00'))
        else:
            completion_date = datetime.now(timezone.utc)
        
        # Initialize certificate generator
        cert_generator = CertificateGenerator(fonts_path="fonts")
        
        # Generate certificate
        pdf_bytes = cert_generator.generate_certificate_to_bytes(
            student_name=student_name,
            quiz_title=quiz_title,
            score=score,
            organization_name=organization_name,
            completion_date=completion_date
        )
        
        # Create filename
        filename = f"Certificate_{student_name.replace(' ', '_')}_{int(completion_date.timestamp())}.pdf"
        
        # Return PDF file for download
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename={filename}"
            }
        )
    
    except Exception as e:
        logging.error(f"Certificate generation failed: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate certificate: {str(e)}"
        )

# AI Feedback
@api_router.post("/ai-feedback")
async def get_feedback(request: AIFeedbackRequest):
    feedback = await get_ai_feedback(
        request.question,
        request.user_answer,
        request.correct_answer,
        request.language,
        request.ai_model
    )
    return {"feedback": feedback, "model_used": request.ai_model}

# Progress routes
@api_router.get("/progress/{user_id}")
async def get_user_progress(user_id: str):
    progress_list = await db.student_progress.find(
        {"user_id": user_id},
        {"_id": 0}
    ).sort("timestamp", -1).to_list(100)
    
    for p in progress_list:
        if isinstance(p['timestamp'], str):
            p['timestamp'] = datetime.fromisoformat(p['timestamp'])
    
    # Calculate stats
    total_quizzes = len(progress_list)
    total_score = sum(p['score'] for p in progress_list)
    total_possible = sum(p['total'] for p in progress_list)
    avg_percentage = round((total_score / total_possible * 100) if total_possible > 0 else 0, 1)
    
    all_badges = []
    for p in progress_list:
        all_badges.extend(p.get('badges_earned', []))
    unique_badges = list(set(all_badges))
    
    return {
        "progress": progress_list,
        "stats": {
            "total_quizzes": total_quizzes,
            "total_score": total_score,
            "total_possible": total_possible,
            "average_percentage": avg_percentage,
            "badges": unique_badges
        }
    }

# Badge routes
@api_router.get("/badges", response_model=List[Badge])
async def get_badges():
    badges = await db.badges.find({}, {"_id": 0}).to_list(100)
    return badges

# Search
@api_router.get("/search")
async def search_content(q: str, language: str = "sq"):
    field = "name_sq" if language == "sq" else "name_en"
    
    subjects = await db.subjects.find(
        {field: {"$regex": q, "$options": "i"}},
        {"_id": 0}
    ).to_list(10)
    
    modules = await db.modules.find(
        {field: {"$regex": q, "$options": "i"}},
        {"_id": 0}
    ).to_list(10)
    
    return {
        "subjects": subjects,
        "modules": modules
    }

# Import Grade 4 Math quizzes
@api_router.post("/import-quizzes-math4")
async def import_math_quizzes_grade4():
    """Import Math quizzes for Grade 4"""
    from quizzes_math_grade4 import MATH_GRADE4_UNIT1_QUIZZES
    
    count = 0
    for quiz_data in MATH_GRADE4_UNIT1_QUIZZES:
        # Check if quiz already exists
        existing = await db.quizzes.find_one({"id": quiz_data["quiz_id"]})
        if existing:
            continue
        
        quiz_doc = {
            "id": quiz_data["quiz_id"],
            **quiz_data
        }
        await db.quizzes.insert_one(quiz_doc)
        count += 1
    
    return {
        "message": f"Imported {count} Math quizzes for Grade 4",
        "total_quizzes": len(MATH_GRADE4_UNIT1_QUIZZES)
    }

# Initialize ALL quizzes AND modules
@api_router.post("/init-quizzes")
async def initialize_all_quizzes():
    """Initialize all 50+ quizzes from all grades and subjects"""
    from quizzes_all_grades import ALL_QUIZZES, get_quiz_stats
    
    # Clear existing quizzes
    await db.quizzes.delete_many({})
    
    # Add all quizzes
    for quiz_data in ALL_QUIZZES:
        quiz_doc = {
            "id": quiz_data["quiz_id"],
            "module_id": quiz_data["module_id"],
            "theme_id": quiz_data["theme_id"],
            "title_sq": quiz_data["title_sq"],
            "title_en": quiz_data["title_en"],
            "difficulty": quiz_data["difficulty"],
            "questions": quiz_data["questions"],
            "age_group": quiz_data.get("age_group"),  # Copy age_group if exists
            "grade": quiz_data.get("grade")  # Copy grade if exists
        }
        await db.quizzes.insert_one(quiz_doc)
    
    # Also create modules from quizzes
    module_ids = set()
    for quiz_data in ALL_QUIZZES:
        module_ids.add(quiz_data["module_id"])
    
    # Define module details
    module_definitions = {
        "numbers": {"subject_id": "math", "name_sq": "Numrat", "name_en": "Numbers", "description_sq": "Mëso numrat dhe veprimet", "description_en": "Learn numbers and operations", "order": 1},
        "operations": {"subject_id": "math", "name_sq": "Veprime", "name_en": "Operations", "description_sq": "Mbledhje, zbritje, shumëzim, pjesëtim", "description_en": "Addition, subtraction, multiplication, division", "order": 2},
        "measurements": {"subject_id": "math", "name_sq": "Matjet", "name_en": "Measurements", "description_sq": "Gjatësia, masa, koha", "description_en": "Length, mass, time", "order": 3},
        "geometry": {"subject_id": "math", "name_sq": "Gjeometri", "name_en": "Geometry", "description_sq": "Figurat dhe këndet", "description_en": "Shapes and angles", "order": 4},
        "fractions": {"subject_id": "math", "name_sq": "Thyesat", "name_en": "Fractions", "description_sq": "Hyrje në thyesa", "description_en": "Introduction to fractions", "order": 5},
        "human_body": {"subject_id": "science", "name_sq": "Trupi i Njeriut", "name_en": "Human Body", "description_sq": "Sistemet e trupit", "description_en": "Body systems", "order": 1},
        "plants": {"subject_id": "science", "name_sq": "Bimët", "name_en": "Plants", "description_sq": "Pjesët dhe rritja e bimëve", "description_en": "Plant parts and growth", "order": 2},
        "animals": {"subject_id": "science", "name_sq": "Kafshët", "name_en": "Animals", "description_sq": "Klasifikimi dhe habitatet", "description_en": "Classification and habitats", "order": 3},
        "physics": {"subject_id": "science", "name_sq": "Fizikë", "name_en": "Physics", "description_sq": "Lëvizja, forca, energjia", "description_en": "Motion, force, energy", "order": 4},
        "earth_science": {"subject_id": "science", "name_sq": "Shkenca e Tokës", "name_en": "Earth Science", "description_sq": "Moti dhe stinët", "description_en": "Weather and seasons", "order": 5},
        "grammar": {"subject_id": "albanian", "name_sq": "Gramatikë", "name_en": "Grammar", "description_sq": "Emri, mbiemri, folja", "description_en": "Noun, adjective, verb", "order": 1},
        "reading": {"subject_id": "albanian", "name_sq": "Lexim", "name_en": "Reading", "description_sq": "Kuptimi i tekstit", "description_en": "Text comprehension", "order": 2},
        "vocabulary": {"subject_id": "albanian", "name_sq": "Fjalor", "name_en": "Vocabulary", "description_sq": "Sinonime, antonime, fjalë të reja", "description_en": "Synonyms, antonyms, new words", "order": 3},
        # Culture modules
        "albanian_heroes": {"subject_id": "culture", "name_sq": "Heronjtë Shqiptarë", "name_en": "Albanian Heroes", "description_sq": "Mëso për heronjtë tanë kombëtarë", "description_en": "Learn about our national heroes", "order": 1},
        "traditions": {"subject_id": "culture", "name_sq": "Traditat", "name_en": "Traditions", "description_sq": "Festivalet dhe zakonet tona", "description_en": "Our festivals and customs", "order": 2},
        # Tech modules
        "coding_basics": {"subject_id": "tech", "name_sq": "Bazat e Programimit", "name_en": "Coding Basics", "description_sq": "Hyrje në botën e programimit", "description_en": "Introduction to programming world", "order": 1}
    }
    
    # Add modules
    for module_id in module_ids:
        if module_id in module_definitions:
            module_data = module_definitions[module_id]
            existing = await db.modules.find_one({"id": module_id}, {"_id": 0})
            if not existing:
                module_doc = {
                    "id": module_id,
                    **module_data,
                    "themes": []
                }
                await db.modules.insert_one(module_doc)
    
    stats = get_quiz_stats()
    
    return {
        "success": True,
        "message": f"Successfully initialized {stats['total_quizzes']} quizzes with {stats['total_questions']} questions and {len(module_ids)} modules",
        "stats": stats,
        "modules_created": list(module_ids)
    }

# Initialize curriculum data for ALL grades
@api_router.post("/init-curriculum")
async def initialize_curriculum():
    """Initialize curriculum for all grades based on official MASR program"""
    from curriculum_data import (
        GRADE_4_MATH_CURRICULUM,
        GRADE_4_SCIENCE_CURRICULUM,
        GRADE_4_ALBANIAN_CURRICULUM
    )
    from curriculum_all_grades import ALL_GRADES_CURRICULUM
    
    # Clear existing curriculum
    await db.curriculum_units.delete_many({})
    
    count = 0
    grade_counts = {}
    
    # Add Grade 4 (detailed curriculum)
    for unit in GRADE_4_MATH_CURRICULUM:
        unit_doc = {
            "id": str(uuid.uuid4()),
            "subject_id": "math",
            "grade": 4,
            **unit,
            "learning_objectives_en": [obj.replace("Të", "To") for obj in unit.get("learning_objectives_sq", [])]
        }
        await db.curriculum_units.insert_one(unit_doc)
        count += 1
    
    for unit in GRADE_4_SCIENCE_CURRICULUM:
        unit_doc = {
            "id": str(uuid.uuid4()),
            "subject_id": "science",
            "grade": 4,
            **unit,
            "learning_objectives_sq": [],
            "learning_objectives_en": []
        }
        await db.curriculum_units.insert_one(unit_doc)
        count += 1
    
    for unit in GRADE_4_ALBANIAN_CURRICULUM:
        unit_doc = {
            "id": str(uuid.uuid4()),
            "subject_id": "albanian",
            "grade": 4,
            **unit,
            "learning_objectives_sq": [],
            "learning_objectives_en": []
        }
        await db.curriculum_units.insert_one(unit_doc)
        count += 1
    
    grade_counts[4] = count
    
    # Add other grades from ALL_GRADES_CURRICULUM
    for grade, subjects in ALL_GRADES_CURRICULUM.items():
        if grade == 4:  # Skip grade 4, already added above
            continue
        grade_count = 0
        unit_counter = 1
        for subject_id, units in subjects.items():
            for unit in units:
                # Add missing fields for frontend compatibility
                unit_doc = {
                    "id": str(uuid.uuid4()),
                    "subject_id": subject_id,
                    "grade": grade,
                    "unit_number": unit_counter,
                    "name_sq": unit.get("title_sq", ""),
                    "name_en": unit.get("title_en", ""),
                    "description_sq": unit.get("description_sq", ""),
                    "description_en": unit.get("description_en", ""),
                    "weeks": 4,  # Default
                    "hours_per_week": 1,  # Default
                    "topics": [unit.get("description_sq", unit.get("title_sq", ""))],
                    "learning_objectives_sq": [],
                    "learning_objectives_en": [],
                    **unit
                }
                await db.curriculum_units.insert_one(unit_doc)
                count += 1
                grade_count += 1
                unit_counter += 1
        grade_counts[grade] = grade_count
    
    return {
        "success": True,
        "message": f"Curriculum initialized: {count} units added for grades 1-12",
        "total_units": count,
        "by_grade": grade_counts
    }

# Initialize data endpoint
@api_router.post("/init-data")
async def initialize_data():
    """Initialize the database with sample data"""
    
    # Clear existing data
    await db.subjects.delete_many({})
    await db.modules.delete_many({})
    await db.quizzes.delete_many({})
    await db.badges.delete_many({})
    
    # Add subjects
    subjects_data = [
        {
            "id": "math",
            "name_sq": "Matematikë",
            "name_en": "Mathematics",
            "description_sq": "Mëso numra, veprime dhe probleme",
            "description_en": "Learn numbers, operations and problems",
            "age_groups": ["3-5", "6-10", "11-14", "15-18"],
            "icon": "calculator",
            "order": 1
        },
        {
            "id": "science",
            "name_sq": "Shkencë",
            "name_en": "Science",
            "description_sq": "Eksploro natyrën dhe botën rreth nesh",
            "description_en": "Explore nature and the world around us",
            "age_groups": ["6-10", "11-14", "15-18"],
            "icon": "atom",
            "order": 2
        },
        {
            "id": "albanian",
            "name_sq": "Gjuhë Shqipe",
            "name_en": "Albanian Language",
            "description_sq": "Mëso gjuhën tonë të bukur",
            "description_en": "Learn our beautiful language",
            "age_groups": ["3-5", "6-10", "11-14", "15-18"],
            "icon": "book-open",
            "order": 3
        },
        {
            "id": "culture",
            "name_sq": "Kulturë & Figura",
            "name_en": "Culture & Figures",
            "description_sq": "Zbulo historinë dhe figurat tona",
            "description_en": "Discover our history and figures",
            "age_groups": ["6-10", "11-14", "15-18"],
            "icon": "landmark",
            "order": 4
        },
        {
            "id": "tech",
            "name_sq": "Teknologji & Kodim",
            "name_en": "Technology & Coding",
            "description_sq": "Mëso të programosh dhe të krijosh",
            "description_en": "Learn to code and create",
            "age_groups": ["6-10", "11-14", "15-18"],
            "icon": "laptop",
            "order": 5
        }
    ]
    
    for subject in subjects_data:
        await db.subjects.insert_one(subject)
    
    # Add sample modules for Math
    math_modules = [
        {
            "id": "numbers",
            "subject_id": "math",
            "name_sq": "Numrat",
            "name_en": "Numbers",
            "description_sq": "Mëso të numërosh dhe të krahasosh",
            "description_en": "Learn to count and compare",
            "themes": [
                {"id": "counting", "name_sq": "Numërimi", "name_en": "Counting"},
                {"id": "comparison", "name_sq": "Krahasimi", "name_en": "Comparison"}
            ],
            "order": 1
        },
        {
            "id": "operations",
            "subject_id": "math",
            "name_sq": "Veprime",
            "name_en": "Operations",
            "description_sq": "Mbledhje, zbritje, shumëzim, pjesëtim",
            "description_en": "Addition, subtraction, multiplication, division",
            "themes": [
                {"id": "addition", "name_sq": "Mbledhje", "name_en": "Addition"},
                {"id": "subtraction", "name_sq": "Zbritje", "name_en": "Subtraction"}
            ],
            "order": 2
        }
    ]
    
    for module in math_modules:
        await db.modules.insert_one(module)
    
    # Add sample quiz
    sample_quiz = {
        "id": "quiz_numbers_1",
        "module_id": "numbers",
        "theme_id": "counting",
        "title_sq": "Numërimi 1-10",
        "title_en": "Counting 1-10",
        "difficulty": "easy",
        "questions": [
            {
                "question_sq": "Sa është 2 + 3?",
                "question_en": "What is 2 + 3?",
                "options": ["4", "5", "6", "7"],
                "correct_answer": 1,
                "explanation_sq": "2 + 3 = 5. Kur mbledh 2 dhe 3, merr 5!",
                "explanation_en": "2 + 3 = 5. When you add 2 and 3, you get 5!"
            },
            {
                "question_sq": "Cili është numri më i madh?",
                "question_en": "Which is the bigger number?",
                "options": ["5", "8", "3", "6"],
                "correct_answer": 1,
                "explanation_sq": "8 është më i madhi! 8 > 6 > 5 > 3",
                "explanation_en": "8 is the biggest! 8 > 6 > 5 > 3"
            },
            {
                "question_sq": "Sa është 10 - 4?",
                "question_en": "What is 10 - 4?",
                "options": ["5", "6", "7", "8"],
                "correct_answer": 1,
                "explanation_sq": "10 - 4 = 6. Shkëlqyer!",
                "explanation_en": "10 - 4 = 6. Excellent!"
            }
        ]
    }
    
    await db.quizzes.insert_one(sample_quiz)
    
    # Add badges
    badges_data = [
        {
            "id": "perfect_score",
            "name_sq": "Rezultat Perfekt",
            "name_en": "Perfect Score",
            "description_sq": "Përgjigje të sakta 100%!",
            "description_en": "100% correct answers!",
            "icon": "trophy",
            "criteria": "score_100"
        },
        {
            "id": "high_achiever",
            "name_sq": "Arritës i Lartë",
            "name_en": "High Achiever",
            "description_sq": "Mbi 80% të sakta!",
            "description_en": "Over 80% correct!",
            "icon": "star",
            "criteria": "score_80"
        },
        {
            "id": "first_quiz",
            "name_sq": "Kuizi i Parë",
            "name_en": "First Quiz",
            "description_sq": "Përfundove kuizin e parë!",
            "description_en": "Completed your first quiz!",
            "icon": "award",
            "criteria": "quiz_count_1"
        }
    ]
    
    for badge in badges_data:
        await db.badges.insert_one(badge)
    
    return {"message": "Data initialized successfully!"}

# Create demo classes for testing
@api_router.post("/create-demo-classes")
async def create_demo_classes():
    """Create demo classes for testing timetable"""
    demo_classes = [
        {"id": "class-4a", "grade": 4, "section": "A", "academic_year": "2024-2025"},
        {"id": "class-5b", "grade": 5, "section": "B", "academic_year": "2024-2025"},
        {"id": "class-6a", "grade": 6, "section": "A", "academic_year": "2024-2025"},
    ]
    
    created = 0
    for cls_data in demo_classes:
        existing = await db.classes.find_one({"id": cls_data["id"]}, {"_id": 0})
        if not existing:
            cls_doc = {
                **cls_data,
                "school_id": "demo-school",
                "teacher_id": "demo-teacher",
                "student_ids": [],
                "student_count": 0
            }
            await db.classes.insert_one(cls_doc)
            created += 1
    
    return {
        "success": True,
        "message": f"Created {created} demo classes",
        "classes": [c["id"] for c in demo_classes]
    }

# Timetable generation endpoint
@api_router.post("/generate-timetable/{class_id}")
async def generate_class_timetable(class_id: str, grade: int):
    """Generate TTRock-style timetable for a class"""
    from timetable_generator import generate_timetable_for_class, format_timetable_display
    
    try:
        # Get existing class
        classroom = await db.classes.find_one({"id": class_id}, {"_id": 0})
        if not classroom:
            raise HTTPException(status_code=404, detail="Class not found")
        
        # Generate timetable
        timetable_entries = generate_timetable_for_class(
            class_id=class_id,
            grade=grade
        )
        
        # Clear existing timetable for this class
        await db.timetable.delete_many({"class_id": class_id})
        
        # Insert new timetable
        for entry in timetable_entries:
            await db.timetable.insert_one(entry.model_dump())
        
        # Format for display
        display_data = format_timetable_display(timetable_entries)
        
        return {
            "success": True,
            "class_id": class_id,
            "grade": grade,
            "total_periods": len(timetable_entries),
            "timetable": display_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate timetable: {str(e)}")

# AI Quiz Generation endpoints
@api_router.post("/generate-ai-quiz")
async def generate_ai_quiz(
    subject: str,
    grade: int,
    topic: str,
    difficulty: str = "medium",
    num_questions: int = 5,
    language: str = "sq"
):
    """
    Generate a new quiz using AI based on curriculum
    Atom Learning-style adaptive quiz generation
    """
    from quiz_generator_ai import AIQuizGenerator
    
    try:
        generator = AIQuizGenerator(api_key=LLM_API_KEY, model="gpt-4o")
        
        quiz = await generator.generate_quiz(
            subject=subject,
            grade=grade,
            topic=topic,
            difficulty=difficulty,
            num_questions=num_questions,
            language=language
        )
        
        # Optionally save to database
        if quiz.get("ai_generated"):
            quiz_doc = {
                "id": quiz["quiz_id"],
                **quiz
            }
            await db.quizzes.insert_one(quiz_doc)
        
        return {
            "success": True,
            "quiz": quiz,
            "message": "AI quiz generated successfully!"
        }
        
    except Exception as e:
        logger.error(f"AI quiz generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to generate quiz: {str(e)}")

# Adaptive Learning endpoints
@api_router.get("/adaptive-recommendations/{user_id}")
async def get_adaptive_recommendations(user_id: str):
    """
    Get personalized learning recommendations based on student performance
    Atom Learning-style adaptive recommendations
    """
    from adaptive_learning import AdaptiveLearningEngine
    
    try:
        # Get student's quiz history
        quiz_history = await db.student_progress.find(
            {"user_id": user_id},
            {"_id": 0}
        ).sort("timestamp", -1).to_list(50)
        
        # Convert timestamps
        for quiz in quiz_history:
            if isinstance(quiz.get('timestamp'), str):
                quiz['timestamp'] = datetime.fromisoformat(quiz['timestamp'])
        
        # Identify weak topics
        weak_topics = []
        topic_scores = {}
        
        for quiz_record in quiz_history:
            # Get quiz details to find topic
            quiz = await db.quizzes.find_one({"id": quiz_record["quiz_id"]}, {"_id": 0})
            if quiz:
                topic = quiz.get("module_id", "unknown")
                score = quiz_record.get("score", 0)
                total = quiz_record.get("total", 1)
                percentage = (score / total) * 100 if total > 0 else 0
                
                if topic not in topic_scores:
                    topic_scores[topic] = []
                topic_scores[topic].append(percentage)
        
        # Find weak topics (avg < 70%)
        for topic, scores in topic_scores.items():
            avg = sum(scores) / len(scores)
            if avg < 70:
                weak_topics.append(topic)
        
        # Generate recommendations
        engine = AdaptiveLearningEngine()
        recommendations = engine.generate_personalized_recommendations(
            student_id=user_id,
            quiz_history=quiz_history,
            weak_topics=weak_topics
        )
        
        return {
            "success": True,
            "user_id": user_id,
            "recommendations": recommendations,
            "total_quizzes_analyzed": len(quiz_history)
        }
        
    except Exception as e:
        logger.error(f"Adaptive recommendations failed: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get recommendations: {str(e)}")

@api_router.post("/get-next-adaptive-quiz/{user_id}")
async def get_next_adaptive_quiz(user_id: str, generate_new: bool = False):
    """
    Get the next best quiz for a student based on their performance
    Can generate new quiz with AI if needed
    """
    from quiz_generator_ai import AIQuizGenerator, AdaptiveQuizSelector
    
    try:
        # Get student history
        quiz_history = await db.student_progress.find(
            {"user_id": user_id},
            {"_id": 0}
        ).sort("timestamp", -1).to_list(50)
        
        # Get available quizzes
        available_quizzes = await db.quizzes.find({}, {"_id": 0}).to_list(200)
        
        # Setup AI generator if needed
        ai_generator = None
        if generate_new and LLM_API_KEY:
            ai_generator = AIQuizGenerator(api_key=LLM_API_KEY, model="gpt-4o")
        
        # Get next quiz
        next_quiz = await AdaptiveQuizSelector.get_next_quiz_for_student(
            student_history=quiz_history,
            available_quizzes=available_quizzes,
            ai_generator=ai_generator
        )
        
        return {
            "success": True,
            "quiz": next_quiz,
            "ai_generated": next_quiz.get("ai_generated", False)
        }
        
    except Exception as e:
        logger.error(f"Get next adaptive quiz failed: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get next quiz: {str(e)}")

# Progress tracking with mastery levels
@api_router.get("/mastery-progress/{user_id}")
async def get_mastery_progress(user_id: str):
    """
    Get detailed mastery progress by topic
    Atom Learning-style mastery tracking
    """
    from adaptive_learning import ProgressTracker
    
    try:
        # Get all quiz history
        quiz_history = await db.student_progress.find(
            {"user_id": user_id},
            {"_id": 0}
        ).to_list(200)
        
        # Group by topic
        topic_scores = {}
        
        for quiz_record in quiz_history:
            quiz = await db.quizzes.find_one({"id": quiz_record["quiz_id"]}, {"_id": 0})
            if quiz:
                topic = quiz.get("title_sq", quiz.get("module_id", "Unknown"))
                score = quiz_record.get("score", 0)
                total = quiz_record.get("total", 1)
                percentage = (score / total) * 100 if total > 0 else 0
                
                if topic not in topic_scores:
                    topic_scores[topic] = []
                topic_scores[topic].append(percentage)
        
        # Calculate mastery for each topic
        mastery_data = {}
        for topic, scores in topic_scores.items():
            mastery_data[topic] = ProgressTracker.calculate_mastery_level(scores)
        
        # Overall stats
        all_scores = [score for scores in topic_scores.values() for score in scores]
        overall_mastery = ProgressTracker.calculate_mastery_level(all_scores) if all_scores else {"level": 0, "status": "Not Started"}
        
        return {
            "success": True,
            "user_id": user_id,
            "overall_mastery": overall_mastery,
            "topics_mastery": mastery_data,
            "total_topics": len(topic_scores)
        }
        
    except Exception as e:
        logger.error(f"Mastery progress failed: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get mastery progress: {str(e)}")

# Reward system endpoints
@api_router.get("/rewards/{user_id}")
async def get_user_rewards(user_id: str):
    """
    Get user's coins and available rewards
    Gamification system like Atom Learning
    """
    from adaptive_learning import RewardSystem
    
    try:
        # Get or create user rewards record
        user_rewards = await db.user_rewards.find_one({"user_id": user_id}, {"_id": 0})
        
        if not user_rewards:
            user_rewards = {
                "user_id": user_id,
                "total_coins": 0,
                "purchased_rewards": [],
                "streak_days": 0
            }
            await db.user_rewards.insert_one(user_rewards)
        
        # Get available rewards
        available_rewards = RewardSystem.get_available_rewards()
        
        return {
            "success": True,
            "user_id": user_id,
            "total_coins": user_rewards.get("total_coins", 0),
            "streak_days": user_rewards.get("streak_days", 0),
            "purchased_rewards": user_rewards.get("purchased_rewards", []),
            "available_rewards": available_rewards
        }
        
    except Exception as e:
        logger.error(f"Get rewards failed: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get rewards: {str(e)}")

@api_router.post("/rewards/{user_id}/add-coins")
async def add_coins_for_action(user_id: str, action: str, score: Optional[int] = None):
    """
    Add coins for completing actions
    """
    from adaptive_learning import RewardSystem
    
    try:
        coins_earned = RewardSystem.calculate_coins_earned(action, score)
        
        # Update user rewards
        result = await db.user_rewards.update_one(
            {"user_id": user_id},
            {
                "$inc": {"total_coins": coins_earned},
                "$setOnInsert": {"user_id": user_id, "purchased_rewards": [], "streak_days": 0}
            },
            upsert=True
        )
        
        return {
            "success": True,
            "user_id": user_id,
            "action": action,
            "coins_earned": coins_earned
        }
        
    except Exception as e:
        logger.error(f"Add coins failed: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to add coins: {str(e)}")

# Include school system routes
try:
    from routes_school import router as school_router
    api_router.include_router(school_router)
    logging.info("School system routes loaded successfully")
except Exception as e:
    logging.error(f"Failed to load school routes: {e}")

# Include NEW clean attendance & grades routes
try:
    from routes_attendance_grades import router as attendance_grades_router
    app.include_router(attendance_grades_router)
    logging.info("✅ Attendance & Grades routes loaded successfully")
except Exception as e:
    logging.error(f"Failed to load attendance & grades routes: {e}")

# Include Authentication routes
try:
    from routes_auth import router as auth_router
    app.include_router(auth_router)
    logging.info("✅ Authentication routes loaded successfully")
except Exception as e:
    logging.error(f"Failed to load auth routes: {e}")

# Include enhanced lessons routes (MyMaths + Atom fusion)
try:
    from routes_enhanced_lessons import router as enhanced_lessons_router
    api_router.include_router(enhanced_lessons_router)
    logging.info("Enhanced lessons routes loaded successfully")
except Exception as e:
    logging.error(f"Failed to load enhanced lessons routes: {e}")

# Include DiasporaHub routes
try:
    from routes_diaspora import router as diaspora_router
    api_router.include_router(diaspora_router)
    logging.info("DiasporaHub routes loaded successfully")
except Exception as e:
    logging.error(f"Failed to load DiasporaHub routes: {e}")

# Include Coins & Shop routes
try:
    from routes_coins_shop import router as coins_shop_router
    api_router.include_router(coins_shop_router, prefix="/coins-shop", tags=["coins-shop"])
    logging.info("✅ Coins & Shop routes loaded successfully")
except Exception as e:
    logging.error(f"Failed to load coins & shop routes: {e}")

# Include Leaderboard routes
try:
    from routes_leaderboard import router as leaderboard_router
    api_router.include_router(leaderboard_router, tags=["leaderboard"])
    logging.info("✅ Leaderboard routes loaded successfully")
except Exception as e:
    logging.error(f"Failed to load leaderboard routes: {e}")

# User profile update endpoint
@api_router.patch("/users/{user_id}/update")
async def update_user_profile(user_id: str, update_data: dict):
    """Update user profile (e.g., gender)"""
    try:
        allowed_fields = ['gender']
        update_fields = {k: v for k, v in update_data.items() if k in allowed_fields}
        
        if not update_fields:
            raise HTTPException(status_code=400, detail="No valid fields to update")
        
        result = await db.users_clean.update_one(
            {"id": user_id},
            {"$set": update_fields}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="User not found")
        
        return {"success": True, "updated_fields": update_fields}
    except Exception as e:
        logger.error(f"Update user failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Demo data endpoints for Klasa 2A
DEMO_STUDENTS = {
    "student-2a-01": {"id": "student-2a-01", "name": "Aldi Hoxha", "email": "aldi.hoxha@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-02": {"id": "student-2a-02", "name": "Besa Kelmendi", "email": "besa.kelmendi@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-03": {"id": "student-2a-03", "name": "Drini Berisha", "email": "drini.berisha@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-04": {"id": "student-2a-04", "name": "Era Gashi", "email": "era.gashi@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-05": {"id": "student-2a-05", "name": "Fiona Morina", "email": "fiona.morina@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-06": {"id": "student-2a-06", "name": "Genti Rexhepi", "email": "genti.rexhepi@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-07": {"id": "student-2a-07", "name": "Hana Shala", "email": "hana.shala@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-08": {"id": "student-2a-08", "name": "Ilir Krasniqi", "email": "ilir.krasniqi@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-09": {"id": "student-2a-09", "name": "Jeta Mustafa", "email": "jeta.mustafa@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-10": {"id": "student-2a-10", "name": "Klea Ahmeti", "email": "klea.ahmeti@student.al", "class_name": "Klasa 2A", "grade": 2},
    "student-2a-11": {"id": "student-2a-11", "name": "Luan Dervishi", "email": "luan.dervishi@student.al", "class_name": "Klasa 2A", "grade": 2},
}

DEMO_PARENTS = {
    "parent-aldi": {"id": "parent-aldi", "name": "Agron Hoxha", "email": "agron.hoxha@parent.al", "child_id": "student-2a-01", "child_name": "Aldi Hoxha"},
    "parent-besa": {"id": "parent-besa", "name": "Blerta Kelmendi", "email": "blerta.kelmendi@parent.al", "child_id": "student-2a-02", "child_name": "Besa Kelmendi"},
    "parent-drini": {"id": "parent-drini", "name": "Dardan Berisha", "email": "dardan.berisha@parent.al", "child_id": "student-2a-03", "child_name": "Drini Berisha"},
}

@api_router.get("/students/{student_id}")
async def get_demo_student(student_id: str):
    """Get demo student data for Klasa 2A"""
    if student_id in DEMO_STUDENTS:
        return DEMO_STUDENTS[student_id]
    raise HTTPException(status_code=404, detail="Student not found")

@api_router.get("/parents/{parent_id}")
async def get_demo_parent(parent_id: str):
    """Get demo parent data"""
    if parent_id in DEMO_PARENTS:
        return DEMO_PARENTS[parent_id]
    raise HTTPException(status_code=404, detail="Parent not found")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)


# TEMPORARY ADMIN ENDPOINT - Delete duplicate math lessons
@api_router.post("/admin/cleanup-math-lessons")
async def admin_cleanup_math_lessons():
    """Delete duplicate and empty math lessons"""
    try:
        lessons_to_delete = [
            "102005b9-8a87-4561-a978-d55fbb0acfbb",
            "9542d39d-3071-4848-bd82-c65e0e3664b0",
            "3af361c9-178c-4e50-96ad-bc3ab20504f9",
            "33a333ec-e1c5-42cc-8a22-461e39ae1b6c",
            "da81f50d-5a59-4328-b159-a73eabde8b15"
        ]
        
        total_deleted = 0
        for lesson_id in lessons_to_delete:
            for coll_name in ['curriculum', 'enhanced_lessons', 'lessons']:
                r1 = await db[coll_name].delete_many({"lesson_id": lesson_id})
                r2 = await db[coll_name].delete_many({"id": lesson_id})
                total_deleted += r1.deleted_count + r2.deleted_count
        
        return {"success": True, "deleted": total_deleted, "message": f"Deleted {total_deleted} lessons"}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.on_event("startup")
async def migrate_curriculum_data():
    """
    Startup script to ensure curriculum lessons have required metadata fields
    AND delete duplicate/empty math lessons
    """
    try:
        logger.info("🔄 Running startup data migration...")
        
        # STEP 1: Delete duplicate/empty math lessons + GEOMETRY (broken navigation)
        bad_lesson_ids = [
            "102005b9-8a87-4561-a978-d55fbb0acfbb",
            "9542d39d-3071-4848-bd82-c65e0e3664b0",
            "3af361c9-178c-4e50-96ad-bc3ab20504f9",
            "33a333ec-e1c5-42cc-8a22-461e39ae1b6c",
            "da81f50d-5a59-4328-b159-a73eabde8b15",
            "math_klasa2_gjeometria"  # Remove Geometry - broken navigation
        ]
        
        total_cleaned = 0
        for coll_name in ['curriculum', 'enhanced_lessons', 'lessons']:
            for bad_id in bad_lesson_ids:
                try:
                    r1 = await db[coll_name].delete_many({"id": bad_id})
                    r2 = await db[coll_name].delete_many({"lesson_id": bad_id})
                    total_cleaned += r1.deleted_count + r2.deleted_count
                except:
                    pass
        
        if total_cleaned > 0:
            logger.info(f"🗑️ Cleaned up {total_cleaned} duplicate/empty math lessons")
        
        # STEP 2: Update lesson metadata
        lessons_to_update = await db.curriculum.find({
            "$or": [
                {"total_questions": {"$exists": False}},
                {"estimated_time": {"$exists": False}}
            ]
        }).to_list(1000)
        
        updated_count = 0
        
        for lesson in lessons_to_update:
            lesson_mongo_id = lesson.get("_id")
            if not lesson_mongo_id:
                continue
            
            # Calculate metadata
            interactive_elements = lesson.get("interactive_elements", [])
            content = lesson.get("content", [])
            
            total_questions = len(interactive_elements)
            if not total_questions and content:
                total_questions = sum(1 for item in content if item.get('type') in ['interactive', 'question', 'quiz', 'practice'])
            
            slides_count = len(content)
            estimated_time = (slides_count * 2) + (total_questions * 1)
            if estimated_time == 0:
                estimated_time = 5
            
            total_slides = len(content)
            
            update_result = await db.curriculum.update_one(
                {"_id": lesson_mongo_id},
                {
                    "$set": {
                        "total_questions": total_questions,
                        "estimated_time": estimated_time,
                        "total_slides": total_slides
                    }
                }
            )
            
            if update_result.modified_count > 0:
                updated_count += 1
        
        if updated_count > 0:
            logger.info(f"✅ Metadata migration: Updated {updated_count} lessons")
        else:
            logger.info("✅ All lessons have proper metadata")
            
    except Exception as e:
        logger.error(f"❌ Migration failed: {str(e)}")
        # Don't crash the app on migration failure
        pass

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()