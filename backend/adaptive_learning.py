"""
Adaptive Learning System - Similar to Atom Learning
AI-powered personalized learning paths for each student
"""

from typing import List, Dict, Optional
from datetime import datetime
import random

class AdaptiveLearningEngine:
    """
    AI-powered adaptive learning engine that adjusts difficulty based on student performance
    Similar to Atom Learning's adaptive technology
    """
    
    def __init__(self):
        self.difficulty_levels = {
            "easy": {"range": (0, 40), "next_up": "medium"},
            "medium": {"range": (40, 75), "next_up": "hard"},
            "hard": {"range": (75, 100), "next_up": "expert"},
            "expert": {"range": (85, 100), "next_up": "expert"}
        }
    
    def calculate_student_level(self, quiz_history: List[Dict]) -> str:
        """
        Calculate student's current level based on recent performance
        """
        if not quiz_history:
            return "easy"
        
        # Get last 5 quiz results
        recent_quizzes = quiz_history[-5:]
        avg_score = sum(q.get("score", 0) for q in recent_quizzes) / len(recent_quizzes)
        
        if avg_score >= 85:
            return "expert"
        elif avg_score >= 75:
            return "hard"
        elif avg_score >= 60:
            return "medium"
        else:
            return "easy"
    
    def get_next_quiz_difficulty(self, current_score: int, current_level: str) -> str:
        """
        Determine next quiz difficulty based on current performance
        Atom Learning style: adapt in real-time to keep student engaged
        """
        if current_score >= 90:
            # Excellent performance - move up
            return self.difficulty_levels[current_level]["next_up"]
        elif current_score >= 70:
            # Good performance - stay at level
            return current_level
        elif current_score < 50:
            # Struggling - move down if not already at easy
            levels = ["easy", "medium", "hard", "expert"]
            current_idx = levels.index(current_level)
            return levels[max(0, current_idx - 1)]
        else:
            # Average performance - stay at level
            return current_level
    
    def generate_personalized_recommendations(
        self, 
        student_id: str,
        quiz_history: List[Dict],
        weak_topics: List[str]
    ) -> Dict:
        """
        Generate personalized learning recommendations
        Similar to Atom Learning's adaptive path
        """
        current_level = self.calculate_student_level(quiz_history)
        
        recommendations = {
            "current_level": current_level,
            "next_difficulty": current_level,
            "focus_areas": weak_topics[:3] if weak_topics else [],
            "suggested_quizzes": [],
            "practice_time": self._calculate_practice_time(quiz_history),
            "strength_areas": [],
            "improvement_areas": []
        }
        
        # Analyze performance by topic
        topic_performance = self._analyze_topics(quiz_history)
        
        # Identify strengths and weaknesses
        for topic, data in topic_performance.items():
            if data["avg_score"] >= 80:
                recommendations["strength_areas"].append({
                    "topic": topic,
                    "score": data["avg_score"],
                    "message": "Excellent mastery! Keep it up!"
                })
            elif data["avg_score"] < 60:
                recommendations["improvement_areas"].append({
                    "topic": topic,
                    "score": data["avg_score"],
                    "message": "Needs more practice",
                    "suggested_actions": [
                        "Review concept videos",
                        "Try easier quizzes first",
                        "Practice daily for 10 minutes"
                    ]
                })
        
        return recommendations
    
    def _analyze_topics(self, quiz_history: List[Dict]) -> Dict:
        """Analyze performance by topic"""
        topic_data = {}
        
        for quiz in quiz_history:
            topic = quiz.get("module_id", "unknown")
            score = quiz.get("score", 0)
            
            if topic not in topic_data:
                topic_data[topic] = {"scores": [], "count": 0}
            
            topic_data[topic]["scores"].append(score)
            topic_data[topic]["count"] += 1
        
        # Calculate averages
        for topic in topic_data:
            scores = topic_data[topic]["scores"]
            topic_data[topic]["avg_score"] = sum(scores) / len(scores)
        
        return topic_data
    
    def _calculate_practice_time(self, quiz_history: List[Dict]) -> Dict:
        """Calculate recommended practice time"""
        if not quiz_history:
            return {"daily_minutes": 20, "weekly_sessions": 5}
        
        # Analyze recent activity
        avg_score = sum(q.get("score", 0) for q in quiz_history[-10:]) / min(len(quiz_history), 10)
        
        if avg_score >= 85:
            return {"daily_minutes": 15, "weekly_sessions": 4, "message": "Maintain your excellent pace!"}
        elif avg_score >= 70:
            return {"daily_minutes": 20, "weekly_sessions": 5, "message": "Good progress! Keep going!"}
        else:
            return {"daily_minutes": 30, "weekly_sessions": 6, "message": "Extra practice will help you improve!"}


class ProgressTracker:
    """
    Track student progress with detailed insights
    Similar to Atom Learning's progress tracking
    """
    
    @staticmethod
    def calculate_mastery_level(topic_scores: List[int]) -> Dict:
        """
        Calculate mastery level for a topic (0-100)
        Atom Learning style mastery tracking
        """
        if not topic_scores:
            return {"level": 0, "status": "Not Started", "badge": None}
        
        avg_score = sum(topic_scores) / len(topic_scores)
        consistency = len([s for s in topic_scores if s >= 70]) / len(topic_scores)
        
        # Mastery formula: 70% average + 30% consistency
        mastery = (avg_score * 0.7) + (consistency * 100 * 0.3)
        
        if mastery >= 90:
            return {"level": mastery, "status": "Mastered", "badge": "gold", "emoji": "🏆"}
        elif mastery >= 75:
            return {"level": mastery, "status": "Proficient", "badge": "silver", "emoji": "⭐"}
        elif mastery >= 60:
            return {"level": mastery, "status": "Developing", "badge": "bronze", "emoji": "📈"}
        else:
            return {"level": mastery, "status": "Learning", "badge": None, "emoji": "📚"}
    
    @staticmethod
    def generate_progress_report(student_data: Dict) -> Dict:
        """
        Generate comprehensive progress report
        Atom Learning style detailed insights
        """
        return {
            "overall_progress": student_data.get("overall_progress", 0),
            "strengths": student_data.get("strengths", []),
            "areas_for_improvement": student_data.get("improvements", []),
            "recent_achievements": student_data.get("achievements", []),
            "time_spent_learning": student_data.get("time_spent", 0),
            "quizzes_completed": student_data.get("quizzes_completed", 0),
            "accuracy_rate": student_data.get("accuracy", 0),
            "streak_days": student_data.get("streak", 0),
            "next_milestone": student_data.get("next_milestone", "Complete 10 quizzes")
        }


class RewardSystem:
    """
    Gamification system to keep students motivated
    Similar to Atom Learning's coin and reward system
    """
    
    COIN_REWARDS = {
        "quiz_completion": 10,
        "perfect_score": 50,
        "daily_streak": 5,
        "weekly_goal": 100,
        "topic_mastery": 200
    }
    
    @staticmethod
    def calculate_coins_earned(action: str, score: Optional[int] = None) -> int:
        """Calculate coins earned for an action"""
        base_coins = RewardSystem.COIN_REWARDS.get(action, 0)
        
        if action == "quiz_completion" and score:
            # Bonus coins based on score
            if score >= 90:
                return base_coins + 20
            elif score >= 80:
                return base_coins + 10
            elif score >= 70:
                return base_coins + 5
        
        return base_coins
    
    @staticmethod
    def get_available_rewards() -> List[Dict]:
        """Get list of rewards students can purchase with coins"""
        return [
            {"id": "avatar_1", "name": "Shqiponja Avatar", "cost": 100, "emoji": "🦅"},
            {"id": "avatar_2", "name": "Robot Avatar", "cost": 100, "emoji": "🤖"},
            {"id": "theme_1", "name": "Blue Theme", "cost": 150, "emoji": "🔵"},
            {"id": "theme_2", "name": "Red Theme", "cost": 150, "emoji": "🔴"},
            {"id": "badge_1", "name": "Super Student Badge", "cost": 200, "emoji": "🏅"},
            {"id": "certificate_1", "name": "Excellence Certificate", "cost": 500, "emoji": "📜"}
        ]


class PeerComparison:
    """
    Compare student performance with peers
    Atom Learning style benchmarking (anonymized)
    """
    
    @staticmethod
    def get_percentile_rank(student_score: int, all_scores: List[int]) -> Dict:
        """
        Calculate student's percentile rank compared to peers
        """
        if not all_scores:
            return {"percentile": 50, "message": "Average"}
        
        sorted_scores = sorted(all_scores)
        position = sum(1 for s in sorted_scores if s <= student_score)
        percentile = (position / len(sorted_scores)) * 100
        
        if percentile >= 90:
            message = "Top 10%! Outstanding! 🌟"
        elif percentile >= 75:
            message = "Top 25%! Excellent! ⭐"
        elif percentile >= 50:
            message = "Above Average! Keep going! 📈"
        else:
            message = "Keep practicing! You're improving! 💪"
        
        return {
            "percentile": round(percentile, 1),
            "message": message,
            "rank": position,
            "total_students": len(sorted_scores)
        }
