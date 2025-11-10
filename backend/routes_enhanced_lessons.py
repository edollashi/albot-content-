"""
Enhanced Lessons API Routes - ALBOT EDU
MyMaths + Atom Learning Fusion
"""
from fastapi import APIRouter, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional
from datetime import datetime, timezone
import os

from enhanced_lesson_models import (
    EnhancedLesson, EnhancedLessonProgress, SlideProgress,
    WeeklyActivitySummary, StudentPerformanceAnalytics,
    LessonCreate, LessonUpdate
)

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'albot_edu')]

router = APIRouter(prefix="/school/enhanced-lessons", tags=["Enhanced Lessons"])


# ============ LESSON ROUTES ============

@router.get("/", response_model=List[EnhancedLesson])
async def get_enhanced_lessons(
    subject_id: Optional[str] = None,
    grade: Optional[int] = None,
    chapter: Optional[str] = None,
    difficulty: Optional[str] = None
):
    """
    Get all enhanced lessons with optional filters
    Example: /api/enhanced-lessons?subject_id=math&grade=2
    """
    try:
        query = {}
        if subject_id:
            query["subject_id"] = subject_id
        if grade:
            query["grade"] = grade
        if chapter:
            query["chapter_number"] = chapter
        if difficulty:
            query["difficulty"] = difficulty
        
        lessons_cursor = db.enhanced_lessons.find(query, {"_id": 0}).sort("order", 1)
        lessons = await lessons_cursor.to_list(length=100)
        
        return [EnhancedLesson(**lesson) for lesson in lessons]
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching lessons: {str(e)}")


@router.get("/{lesson_id}", response_model=EnhancedLesson)
async def get_lesson_by_id(lesson_id: str):
    """
    Get a specific enhanced lesson by ID
    Example: /api/enhanced-lessons/math_2b_doubles_enhanced
    """
    try:
        lesson = await db.enhanced_lessons.find_one({"lesson_id": lesson_id}, {"_id": 0})
        
        if not lesson:
            raise HTTPException(status_code=404, detail=f"Lesson {lesson_id} not found")
        
        return EnhancedLesson(**lesson)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching lesson: {str(e)}")


@router.post("/", response_model=EnhancedLesson)
async def create_enhanced_lesson(lesson: LessonCreate):
    """Create a new enhanced lesson"""
    try:
        # Convert to EnhancedLesson model
        new_lesson = EnhancedLesson(
            lesson_id=lesson.lesson_id,
            subject_id=lesson.subject_id,
            grade=lesson.grade,
            chapter_number=lesson.chapter_number,
            title_sq=lesson.title_sq,
            title_en=lesson.title_en,
            objectives_sq=lesson.objectives_sq,
            objectives_en=lesson.objectives_en,
            teaching_slides=lesson.teaching_slides,
            practice_slides=lesson.practice_slides,
            game_slides=lesson.game_slides,
            total_slides=len(lesson.teaching_slides) + len(lesson.practice_slides) + len(lesson.game_slides),
            total_questions=len(lesson.practice_slides),
            total_games=len(lesson.game_slides)
        )
        
        # Insert into database
        lesson_dict = new_lesson.model_dump()
        await db.enhanced_lessons.insert_one(lesson_dict)
        
        return new_lesson
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating lesson: {str(e)}")


# ============ PROGRESS TRACKING ROUTES ============

@router.get("/progress/{user_id}", response_model=List[EnhancedLessonProgress])
async def get_user_progress(
    user_id: str,
    subject_id: Optional[str] = None,
    completed_only: bool = False
):
    """
    Get user's progress across all lessons
    Example: /api/enhanced-lessons/progress/student123?subject_id=math
    """
    try:
        query = {"user_id": user_id}
        
        if completed_only:
            query["completed"] = True
        
        progress_cursor = db.enhanced_lesson_progress.find(query).sort("last_activity", -1)
        progress_list = await progress_cursor.to_list(length=100)
        
        # If subject filter, get lessons first then filter
        if subject_id and progress_list:
            lesson_ids = [p["lesson_id"] for p in progress_list]
            lessons = await db.enhanced_lessons.find({
                "lesson_id": {"$in": lesson_ids},
                "subject_id": subject_id
            }).to_list(length=100)
            
            matching_lesson_ids = [l["lesson_id"] for l in lessons]
            progress_list = [p for p in progress_list if p["lesson_id"] in matching_lesson_ids]
        
        return [EnhancedLessonProgress(**progress) for progress in progress_list]
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching progress: {str(e)}")


@router.get("/progress/{user_id}/{lesson_id}", response_model=EnhancedLessonProgress)
async def get_lesson_progress(user_id: str, lesson_id: str):
    """
    Get user's progress for a specific lesson
    Example: /api/enhanced-lessons/progress/student123/math_2b_doubles_enhanced
    """
    try:
        progress = await db.enhanced_lesson_progress.find_one({
            "user_id": user_id,
            "lesson_id": lesson_id
        })
        
        if not progress:
            # Create new progress entry
            new_progress = EnhancedLessonProgress(
                user_id=user_id,
                lesson_id=lesson_id
            )
            progress_dict = new_progress.model_dump()
            await db.enhanced_lesson_progress.insert_one(progress_dict)
            return new_progress
        
        return EnhancedLessonProgress(**progress)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching lesson progress: {str(e)}")


@router.post("/progress/{user_id}/{lesson_id}/update")
async def update_lesson_progress(
    user_id: str,
    lesson_id: str,
    current_slide: int,
    current_phase: str,
    slide_progress: Optional[SlideProgress] = None
):
    """
    Update user's progress in a lesson
    Example: POST /api/enhanced-lessons/progress/student123/math_2b_doubles_enhanced/update
    Body: {"current_slide": 3, "current_phase": "practice", "slide_progress": {...}}
    """
    try:
        # Find or create progress
        progress = await db.enhanced_lesson_progress.find_one({
            "user_id": user_id,
            "lesson_id": lesson_id
        })
        
        if not progress:
            progress = EnhancedLessonProgress(
                user_id=user_id,
                lesson_id=lesson_id
            ).model_dump()
        
        # Update fields
        progress["current_slide"] = current_slide
        progress["current_phase"] = current_phase
        progress["last_activity"] = datetime.now(timezone.utc)
        
        # Add slide progress if provided
        if slide_progress:
            slide_progress_dict = slide_progress.model_dump() if hasattr(slide_progress, 'model_dump') else slide_progress
            
            # Find existing slide progress or append new
            slide_progress_list = progress.get("slide_progress", [])
            existing_index = next(
                (i for i, sp in enumerate(slide_progress_list) if sp.get("slide_number") == slide_progress_dict.get("slide_number")),
                None
            )
            
            if existing_index is not None:
                slide_progress_list[existing_index] = slide_progress_dict
            else:
                slide_progress_list.append(slide_progress_dict)
            
            progress["slide_progress"] = slide_progress_list
            
            # Update metrics
            total_attempted = sum(1 for sp in slide_progress_list if sp.get("attempts", 0) > 0)
            total_correct = sum(1 for sp in slide_progress_list if sp.get("correct", False))
            progress["total_attempted"] = total_attempted
            progress["total_correct"] = total_correct
            
            if total_attempted > 0:
                progress["accuracy_percentage"] = (total_correct / total_attempted) * 100
            
            progress["total_time_spent"] = sum(sp.get("time_spent", 0) for sp in slide_progress_list)
            progress["hints_used_total"] = sum(sp.get("hints_used", 0) for sp in slide_progress_list)
        
        # Update or insert
        await db.enhanced_lesson_progress.update_one(
            {"user_id": user_id, "lesson_id": lesson_id},
            {"$set": progress},
            upsert=True
        )
        
        return {"success": True, "message": "Progress updated"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating progress: {str(e)}")


@router.post("/progress/{user_id}/{lesson_id}/complete")
async def complete_lesson(user_id: str, lesson_id: str):
    """
    Mark a lesson as completed
    Example: POST /api/enhanced-lessons/progress/student123/math_2b_doubles_enhanced/complete
    """
    try:
        progress = await db.enhanced_lesson_progress.find_one({
            "user_id": user_id,
            "lesson_id": lesson_id
        })
        
        if not progress:
            raise HTTPException(status_code=404, detail="Progress not found")
        
        # Get lesson to check mastery threshold
        lesson = await db.enhanced_lessons.find_one({"lesson_id": lesson_id})
        
        if not lesson:
            raise HTTPException(status_code=404, detail="Lesson not found")
        
        # Check if mastery achieved
        accuracy = progress.get("accuracy_percentage", 0)
        mastery_threshold = lesson.get("mastery_threshold", 80)
        mastery_achieved = accuracy >= mastery_threshold
        
        # Update completion status
        update_data = {
            "completed": True,
            "completed_at": datetime.now(timezone.utc),
            "mastery_achieved": mastery_achieved
        }
        
        await db.enhanced_lesson_progress.update_one(
            {"user_id": user_id, "lesson_id": lesson_id},
            {"$set": update_data}
        )
        
        # Award coins (from existing system)
        coins_earned = 50 if mastery_achieved else 30
        time_bonus = 10 if progress.get("total_time_spent", 999) < lesson.get("estimated_time", 20) * 60 else 0
        
        total_coins = coins_earned + time_bonus
        
        # Update user's coins (if avatar system exists)
        await db.user_avatars.update_one(
            {"user_id": user_id},
            {"$inc": {"coins": total_coins}},
            upsert=True
        )
        
        return {
            "success": True,
            "completed": True,
            "mastery_achieved": mastery_achieved,
            "coins_earned": total_coins,
            "accuracy": accuracy
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error completing lesson: {str(e)}")


# ============ ANALYTICS ROUTES (Atom Learning Style) ============

@router.get("/analytics/weekly/{user_id}", response_model=WeeklyActivitySummary)
async def get_weekly_summary(user_id: str):
    """
    Get weekly activity summary for a student (Atom Learning dashboard style)
    Example: /api/enhanced-lessons/analytics/weekly/student123
    """
    try:
        from datetime import timedelta
        
        # Get current week
        now = datetime.now(timezone.utc)
        week_start = now - timedelta(days=now.weekday())
        week_end = week_start + timedelta(days=7)
        
        # Get all progress for this week
        progress_cursor = db.enhanced_lesson_progress.find({
            "user_id": user_id,
            "last_activity": {"$gte": week_start, "$lt": week_end}
        })
        progress_list = await progress_cursor.to_list(length=100)
        
        # Calculate metrics
        lessons_started = len(progress_list)
        lessons_completed = sum(1 for p in progress_list if p.get("completed", False))
        lessons_in_progress = lessons_started - lessons_completed
        
        total_questions = sum(p.get("total_attempted", 0) for p in progress_list)
        total_correct = sum(p.get("total_correct", 0) for p in progress_list)
        average_accuracy = (total_correct / total_questions * 100) if total_questions > 0 else 0
        
        total_time_seconds = sum(p.get("total_time_spent", 0) for p in progress_list)
        total_time_minutes = total_time_seconds // 60
        average_session_minutes = (total_time_minutes / lessons_started) if lessons_started > 0 else 0
        
        # Subject breakdown
        lesson_ids = [p["lesson_id"] for p in progress_list]
        lessons = await db.enhanced_lessons.find({"lesson_id": {"$in": lesson_ids}}).to_list(length=100)
        
        subjects_practiced = {}
        for lesson in lessons:
            subject = lesson.get("subject_id", "unknown")
            subjects_practiced[subject] = subjects_practiced.get(subject, 0) + 1
        
        # Topics mastered
        new_topics_mastered = [
            lessons_dict["title_sq"]
            for lessons_dict in lessons
            for p in progress_list
            if p["lesson_id"] == lessons_dict["lesson_id"] and p.get("mastery_achieved", False)
        ]
        
        # Coins earned
        coins_earned = lessons_completed * 50  # Simplified
        
        # Streak (simplified - would need more complex logic)
        streak_days = 3  # Placeholder
        
        summary = WeeklyActivitySummary(
            user_id=user_id,
            week_start=week_start,
            week_end=week_end,
            lessons_started=lessons_started,
            lessons_completed=lessons_completed,
            lessons_in_progress=lessons_in_progress,
            total_questions_answered=total_questions,
            total_correct=total_correct,
            average_accuracy=average_accuracy,
            total_time_minutes=total_time_minutes,
            average_session_minutes=average_session_minutes,
            subjects_practiced=subjects_practiced,
            new_topics_mastered=new_topics_mastered,
            coins_earned=coins_earned,
            streak_days=streak_days
        )
        
        return summary
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching weekly summary: {str(e)}")


@router.get("/analytics/performance/{student_id}", response_model=StudentPerformanceAnalytics)
async def get_student_performance(student_id: str):
    """
    Get detailed performance analytics for a student (Teacher Dashboard)
    Example: /api/enhanced-lessons/analytics/performance/student123
    """
    try:
        # Get all progress
        progress_cursor = db.enhanced_lesson_progress.find({"user_id": student_id})
        progress_list = await progress_cursor.to_list(length=500)
        
        if not progress_list:
            raise HTTPException(status_code=404, detail="No progress found for this student")
        
        # Overall stats
        total_lessons_completed = sum(1 for p in progress_list if p.get("completed", False))
        total_questions_answered = sum(p.get("total_attempted", 0) for p in progress_list)
        total_correct = sum(p.get("total_correct", 0) for p in progress_list)
        overall_accuracy = (total_correct / total_questions_answered * 100) if total_questions_answered > 0 else 0
        
        # Subject-wise breakdown
        lesson_ids = [p["lesson_id"] for p in progress_list]
        lessons = await db.enhanced_lessons.find({"lesson_id": {"$in": lesson_ids}}).to_list(length=500)
        
        subject_performance = {}
        for lesson in lessons:
            subject = lesson.get("subject_id", "unknown")
            if subject not in subject_performance:
                subject_performance[subject] = {
                    "accuracy": 0,
                    "lessons_done": 0,
                    "time_spent": 0,
                    "total_questions": 0,
                    "correct_answers": 0
                }
            
            # Find corresponding progress
            lesson_progress = next((p for p in progress_list if p["lesson_id"] == lesson["lesson_id"]), None)
            if lesson_progress and lesson_progress.get("completed"):
                subject_performance[subject]["lessons_done"] += 1
                subject_performance[subject]["time_spent"] += lesson_progress.get("total_time_spent", 0)
                subject_performance[subject]["total_questions"] += lesson_progress.get("total_attempted", 0)
                subject_performance[subject]["correct_answers"] += lesson_progress.get("total_correct", 0)
        
        # Calculate accuracy per subject
        for subject in subject_performance:
            total_q = subject_performance[subject]["total_questions"]
            correct = subject_performance[subject]["correct_answers"]
            subject_performance[subject]["accuracy"] = (correct / total_q * 100) if total_q > 0 else 0
        
        # Identify strengths and weaknesses
        strong_topics = [
            subj for subj, data in subject_performance.items()
            if data["accuracy"] >= 80
        ]
        weak_topics = [
            subj for subj, data in subject_performance.items()
            if data["accuracy"] < 60
        ]
        
        # Recent activity
        progress_list_sorted = sorted(
            progress_list,
            key=lambda x: x.get("last_activity", datetime.min.replace(tzinfo=timezone.utc)),
            reverse=True
        )
        last_activity_date = progress_list_sorted[0].get("last_activity") if progress_list_sorted else None
        
        recent_lessons = []
        for p in progress_list_sorted[:5]:
            lesson = next((l for l in lessons if l["lesson_id"] == p["lesson_id"]), None)
            if lesson:
                recent_lessons.append({
                    "lesson_title": lesson.get("title_sq", "Unknown"),
                    "accuracy": p.get("accuracy_percentage", 0),
                    "completed": p.get("completed", False),
                    "date": p.get("last_activity")
                })
        
        # Accuracy trend (last 10 activities)
        accuracy_trend = [p.get("accuracy_percentage", 0) for p in progress_list_sorted[:10]]
        
        # Get student name
        student = await db.students.find_one({"id": student_id})
        student_name = student.get("name", "Unknown Student") if student else "Unknown Student"
        
        analytics = StudentPerformanceAnalytics(
            student_id=student_id,
            student_name=student_name,
            total_lessons_completed=total_lessons_completed,
            total_questions_answered=total_questions_answered,
            overall_accuracy=overall_accuracy,
            subject_performance=subject_performance,
            strong_topics=strong_topics,
            weak_topics=weak_topics,
            last_activity_date=last_activity_date,
            recent_lessons=recent_lessons,
            accuracy_trend=accuracy_trend,
            engagement_trend=[]  # Placeholder
        )
        
        return analytics
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching performance analytics: {str(e)}")


# ============ HELPER ROUTES ============

@router.get("/subjects/list")
async def get_available_subjects():
    """Get list of all subjects with enhanced lessons"""
    try:
        subjects = await db.enhanced_lessons.distinct("subject_id")
        return {"subjects": subjects}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching subjects: {str(e)}")


@router.get("/grades/list")
async def get_available_grades():
    """Get list of all grades with enhanced lessons"""
    try:
        grades = await db.enhanced_lessons.distinct("grade")
        return {"grades": sorted(grades)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching grades: {str(e)}")
