"""
Leaderboard Routes
Renditja e studentëve bazuar në XP, coins, achievements, quiz performance
"""
from fastapi import APIRouter, HTTPException
from motor.motor_asyncio import AsyncIOMotorClient
import os
from typing import List, Optional
from pydantic import BaseModel

router = APIRouter()
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")

class LeaderboardEntry(BaseModel):
    user_id: str
    name: str
    grade: int
    xp: int
    level: int
    coins: int
    achievements_count: int
    quizzes_completed: int
    average_grade: float
    rank: int
    avatar: Optional[str] = "🎓"

@router.get("/leaderboard/global")
async def get_global_leaderboard(limit: int = 50):
    """Get global leaderboard - all students ranked by XP"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")
    db = client[DB_NAME]
    
    try:
        # Get all students
        students = await db.users.find({"role": "student"}).to_list(length=1000)
        
        leaderboard = []
        
        for student in students:
            user_id = str(student.get('_id'))
            
            # Get coins
            user_coins = await db.user_coins.find_one({"user_id": user_id})
            coins = user_coins.get("coins", 0) if user_coins else 0
            total_earned = user_coins.get("total_earned", 0) if user_coins else 0
            
            # Get inventory for avatar
            inventory = await db.user_inventory.find_one({"user_id": user_id})
            avatar_id = inventory.get("equipped_avatar") if inventory else None
            
            # Map avatar_id to emoji
            avatar_map = {
                "avatar_rocket": "🚀",
                "avatar_star": "⭐",
                "avatar_crown": "👑",
                "avatar_trophy": "🏆",
                "avatar_wizard": "🧙",
                "avatar_robot": "🤖"
            }
            avatar = avatar_map.get(avatar_id, "🎓")
            
            # Get grades for quiz count and average
            grades = await db.grades.find({"student_id": user_id}).to_list(length=1000)
            quizzes_completed = len(grades)
            avg_grade = sum([g.get('grade_value', 0) for g in grades]) / len(grades) if grades else 0
            
            # Calculate XP (same logic as dashboard)
            xp = quizzes_completed * 20  # Base XP
            
            # Check achievements
            has_perfect = any(g.get('grade_value', 0) == 5.0 for g in grades)
            if has_perfect:
                xp += 100
            
            if quizzes_completed >= 5:
                xp += 150
            
            if avg_grade >= 4.0:
                xp += 200
            
            if quizzes_completed >= 10:
                xp += 300
            
            # Count achievements
            achievements_count = 0
            if has_perfect:
                achievements_count += 1
            if quizzes_completed >= 5:
                achievements_count += 1
            if avg_grade >= 4.0:
                achievements_count += 1
            if quizzes_completed >= 10:
                achievements_count += 1
            
            level = (xp // 100) + 1
            
            entry = {
                "user_id": user_id,
                "name": f"{student.get('first_name', '')} {student.get('last_name', '')}".strip() or "Nxënës",
                "grade": student.get('grade', 0),
                "xp": xp,
                "level": level,
                "coins": total_earned,  # Use total earned for leaderboard
                "achievements_count": achievements_count,
                "quizzes_completed": quizzes_completed,
                "average_grade": round(avg_grade, 2),
                "avatar": avatar
            }
            
            leaderboard.append(entry)
        
        # Sort by XP (descending)
        leaderboard.sort(key=lambda x: x['xp'], reverse=True)
        
        # Add ranks
        for i, entry in enumerate(leaderboard[:limit], 1):
            entry['rank'] = i
        
        return leaderboard[:limit]
    
    finally:
        client.close()

@router.get("/leaderboard/grade/{grade}")
async def get_grade_leaderboard(grade: int, limit: int = 20):
    """Get leaderboard for specific grade"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    try:
        # Get students in this grade
        students = await db.users.find({"role": "student", "grade": grade}).to_list(length=1000)
        
        leaderboard = []
        
        for student in students:
            user_id = str(student.get('_id'))
            
            # Get coins
            user_coins = await db.user_coins.find_one({"user_id": user_id})
            coins = user_coins.get("total_earned", 0) if user_coins else 0
            
            # Get inventory for avatar
            inventory = await db.user_inventory.find_one({"user_id": user_id})
            avatar_id = inventory.get("equipped_avatar") if inventory else None
            
            avatar_map = {
                "avatar_rocket": "🚀",
                "avatar_star": "⭐",
                "avatar_crown": "👑",
                "avatar_trophy": "🏆",
                "avatar_wizard": "🧙",
                "avatar_robot": "🤖"
            }
            avatar = avatar_map.get(avatar_id, "🎓")
            
            # Get grades
            grades = await db.grades.find({"student_id": user_id}).to_list(length=1000)
            quizzes_completed = len(grades)
            avg_grade = sum([g.get('grade_value', 0) for g in grades]) / len(grades) if grades else 0
            
            # Calculate XP
            xp = quizzes_completed * 20
            has_perfect = any(g.get('grade_value', 0) == 5.0 for g in grades)
            if has_perfect:
                xp += 100
            if quizzes_completed >= 5:
                xp += 150
            if avg_grade >= 4.0:
                xp += 200
            if quizzes_completed >= 10:
                xp += 300
            
            achievements_count = sum([
                has_perfect,
                quizzes_completed >= 5,
                avg_grade >= 4.0,
                quizzes_completed >= 10
            ])
            
            level = (xp // 100) + 1
            
            entry = {
                "user_id": user_id,
                "name": f"{student.get('first_name', '')} {student.get('last_name', '')}".strip() or "Nxënës",
                "grade": grade,
                "xp": xp,
                "level": level,
                "coins": coins,
                "achievements_count": achievements_count,
                "quizzes_completed": quizzes_completed,
                "average_grade": round(avg_grade, 2),
                "avatar": avatar
            }
            
            leaderboard.append(entry)
        
        # Sort by XP
        leaderboard.sort(key=lambda x: x['xp'], reverse=True)
        
        # Add ranks
        for i, entry in enumerate(leaderboard[:limit], 1):
            entry['rank'] = i
        
        return leaderboard[:limit]
    
    finally:
        client.close()

@router.get("/leaderboard/user-rank/{user_id}")
async def get_user_rank(user_id: str):
    """Get specific user's rank in global leaderboard"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    try:
        # Get global leaderboard
        global_lb = await get_global_leaderboard(limit=1000)
        
        # Find user
        user_entry = next((entry for entry in global_lb if entry['user_id'] == user_id), None)
        
        if not user_entry:
            return {"rank": None, "message": "User not found in leaderboard"}
        
        # Get surrounding users (3 above, user, 3 below)
        user_rank = user_entry['rank']
        start_idx = max(0, user_rank - 4)
        end_idx = min(len(global_lb), user_rank + 3)
        
        surrounding = global_lb[start_idx:end_idx]
        
        return {
            "user_rank": user_rank,
            "user_entry": user_entry,
            "surrounding": surrounding,
            "total_users": len(global_lb)
        }
    
    finally:
        client.close()
