"""
Krijoj kuize të lehta për Klasën 2 (7-8 vjeç)
Matematikë bazë: mbledhje dhe zbritje deri në 100
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from datetime import datetime

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')

async def create_grade2_quizzes():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client.albot_edu
    
    # Kuiz 1: Mbledhja deri në 20
    quiz1 = {
        "quiz_id": "math_grade2_addition_20",
        "title_en": "Addition up to 20",
        "title_sq": "Mbledhja deri në 20",
        "subject_id": "math",
        "module_id": "grade2_basics",
        "theme_id": "addition",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 10,
        "questions": [
            {
                "question_sq": "Sa është 5 + 3?",
                "question_en": "What is 5 + 3?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": "8",
                "explanation_sq": "5 + 3 = 8",
                "explanation_en": "5 + 3 = 8"
            },
            {
                "question_sq": "Sa është 7 + 6?",
                "question_en": "What is 7 + 6?",
                "options": ["13", "12", "14", "11"],
                "correct_answer": "13",
                "explanation_sq": "7 + 6 = 13",
                "explanation_en": "7 + 6 = 13"
            },
            {
                "question_sq": "Sa është 9 + 8?",
                "question_en": "What is 9 + 8?",
                "options": ["17", "16", "18", "15"],
                "correct_answer": "17",
                "explanation_sq": "9 + 8 = 17",
                "explanation_en": "9 + 8 = 17"
            },
            {
                "question_sq": "Sa është 4 + 5?",
                "question_en": "What is 4 + 5?",
                "options": ["9", "8", "10", "7"],
                "correct_answer": "9",
                "explanation_sq": "4 + 5 = 9",
                "explanation_en": "4 + 5 = 9"
            },
            {
                "question_sq": "Sa është 8 + 7?",
                "question_en": "What is 8 + 7?",
                "options": ["15", "14", "16", "13"],
                "correct_answer": "15",
                "explanation_sq": "8 + 7 = 15",
                "explanation_en": "8 + 7 = 15"
            },
            {
                "question_sq": "Sa është 6 + 9?",
                "question_en": "What is 6 + 9?",
                "options": ["15", "14", "16", "13"],
                "correct_answer": "15",
                "explanation_sq": "6 + 9 = 15",
                "explanation_en": "6 + 9 = 15"
            },
            {
                "question_sq": "Sa është 10 + 5?",
                "question_en": "What is 10 + 5?",
                "options": ["15", "14", "16", "20"],
                "correct_answer": "15",
                "explanation_sq": "10 + 5 = 15",
                "explanation_en": "10 + 5 = 15"
            },
            {
                "question_sq": "Sa është 3 + 8?",
                "question_en": "What is 3 + 8?",
                "options": ["11", "10", "12", "9"],
                "correct_answer": "11",
                "explanation_sq": "3 + 8 = 11",
                "explanation_en": "3 + 8 = 11"
            },
            {
                "question_sq": "Sa është 12 + 4?",
                "question_en": "What is 12 + 4?",
                "options": ["16", "15", "17", "14"],
                "correct_answer": "16",
                "explanation_sq": "12 + 4 = 16",
                "explanation_en": "12 + 4 = 16"
            },
            {
                "question_sq": "Sa është 7 + 7?",
                "question_en": "What is 7 + 7?",
                "options": ["14", "13", "15", "12"],
                "correct_answer": "14",
                "explanation_sq": "7 + 7 = 14",
                "explanation_en": "7 + 7 = 14"
            }
        ],
        "created_at": datetime.utcnow()
    }
    
    # Kuiz 2: Zbritja deri në 20
    quiz2 = {
        "quiz_id": "math_grade2_subtraction_20",
        "title_en": "Subtraction up to 20",
        "title_sq": "Zbritja deri në 20",
        "subject_id": "math",
        "module_id": "grade2_basics",
        "theme_id": "subtraction",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 10,
        "questions": [
            {
                "question_sq": "Sa është 10 - 3?",
                "question_en": "What is 10 - 3?",
                "options": ["7", "6", "8", "5"],
                "correct_answer": "7",
                "explanation_sq": "10 - 3 = 7",
                "explanation_en": "10 - 3 = 7"
            },
            {
                "question_sq": "Sa është 15 - 7?",
                "question_en": "What is 15 - 7?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": "8",
                "explanation_sq": "15 - 7 = 8",
                "explanation_en": "15 - 7 = 8"
            },
            {
                "question_sq": "Sa është 12 - 5?",
                "question_en": "What is 12 - 5?",
                "options": ["7", "6", "8", "5"],
                "correct_answer": "7",
                "explanation_sq": "12 - 5 = 7",
                "explanation_en": "12 - 5 = 7"
            },
            {
                "question_sq": "Sa është 18 - 9?",
                "question_en": "What is 18 - 9?",
                "options": ["9", "8", "10", "7"],
                "correct_answer": "9",
                "explanation_sq": "18 - 9 = 9",
                "explanation_en": "18 - 9 = 9"
            },
            {
                "question_sq": "Sa është 14 - 6?",
                "question_en": "What is 14 - 6?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": "8",
                "explanation_sq": "14 - 6 = 8",
                "explanation_en": "14 - 6 = 8"
            },
            {
                "question_sq": "Sa është 16 - 8?",
                "question_en": "What is 16 - 8?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": "8",
                "explanation_sq": "16 - 8 = 8",
                "explanation_en": "16 - 8 = 8"
            },
            {
                "question_sq": "Sa është 13 - 4?",
                "question_en": "What is 13 - 4?",
                "options": ["9", "8", "10", "7"],
                "correct_answer": "9",
                "explanation_sq": "13 - 4 = 9",
                "explanation_en": "13 - 4 = 9"
            },
            {
                "question_sq": "Sa është 17 - 9?",
                "question_en": "What is 17 - 9?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": "8",
                "explanation_sq": "17 - 9 = 8",
                "explanation_en": "17 - 9 = 8"
            },
            {
                "question_sq": "Sa është 11 - 3?",
                "question_en": "What is 11 - 3?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": "8",
                "explanation_sq": "11 - 3 = 8",
                "explanation_en": "11 - 3 = 8"
            },
            {
                "question_sq": "Sa është 20 - 5?",
                "question_en": "What is 20 - 5?",
                "options": ["15", "14", "16", "13"],
                "correct_answer": "15",
                "explanation_sq": "20 - 5 = 15",
                "explanation_en": "20 - 5 = 15"
            }
        ],
        "created_at": datetime.utcnow()
    }
    
    # Kuiz 3: Mbledhja deri në 100
    quiz3 = {
        "quiz_id": "math_grade2_addition_100",
        "title_en": "Addition up to 100",
        "title_sq": "Mbledhja deri në 100",
        "subject_id": "math",
        "module_id": "grade2_basics",
        "theme_id": "addition_100",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 10,
        "questions": [
            {
                "question_sq": "Sa është 20 + 30?",
                "question_en": "What is 20 + 30?",
                "options": ["50", "40", "60", "45"],
                "correct_answer": "50",
                "explanation_sq": "20 + 30 = 50",
                "explanation_en": "20 + 30 = 50"
            },
            {
                "question_sq": "Sa është 35 + 15?",
                "question_en": "What is 35 + 15?",
                "options": ["50", "45", "55", "40"],
                "correct_answer": "50",
                "explanation_sq": "35 + 15 = 50",
                "explanation_en": "35 + 15 = 50"
            },
            {
                "question_sq": "Sa është 40 + 25?",
                "question_en": "What is 40 + 25?",
                "options": ["65", "60", "70", "55"],
                "correct_answer": "65",
                "explanation_sq": "40 + 25 = 65",
                "explanation_en": "40 + 25 = 65"
            },
            {
                "question_sq": "Sa është 50 + 30?",
                "question_en": "What is 50 + 30?",
                "options": ["80", "70", "90", "75"],
                "correct_answer": "80",
                "explanation_sq": "50 + 30 = 80",
                "explanation_en": "50 + 30 = 80"
            },
            {
                "question_sq": "Sa është 45 + 20?",
                "question_en": "What is 45 + 20?",
                "options": ["65", "60", "70", "55"],
                "correct_answer": "65",
                "explanation_sq": "45 + 20 = 65",
                "explanation_en": "45 + 20 = 65"
            },
            {
                "question_sq": "Sa është 30 + 40?",
                "question_en": "What is 30 + 40?",
                "options": ["70", "60", "80", "65"],
                "correct_answer": "70",
                "explanation_sq": "30 + 40 = 70",
                "explanation_en": "30 + 40 = 70"
            },
            {
                "question_sq": "Sa është 55 + 25?",
                "question_en": "What is 55 + 25?",
                "options": ["80", "75", "85", "70"],
                "correct_answer": "80",
                "explanation_sq": "55 + 25 = 80",
                "explanation_en": "55 + 25 = 80"
            },
            {
                "question_sq": "Sa është 60 + 15?",
                "question_en": "What is 60 + 15?",
                "options": ["75", "70", "80", "65"],
                "correct_answer": "75",
                "explanation_sq": "60 + 15 = 75",
                "explanation_en": "60 + 15 = 75"
            },
            {
                "question_sq": "Sa është 25 + 35?",
                "question_en": "What is 25 + 35?",
                "options": ["60", "55", "65", "50"],
                "correct_answer": "60",
                "explanation_sq": "25 + 35 = 60",
                "explanation_en": "25 + 35 = 60"
            },
            {
                "question_sq": "Sa është 70 + 20?",
                "question_en": "What is 70 + 20?",
                "options": ["90", "85", "95", "80"],
                "correct_answer": "90",
                "explanation_sq": "70 + 20 = 90",
                "explanation_en": "70 + 20 = 90"
            }
        ],
        "created_at": datetime.utcnow()
    }
    
    # Insert kuize në databazë
    try:
        # Delete existing if any
        await db.quizzes.delete_many({
            "quiz_id": {"$in": ["math_grade2_addition_20", "math_grade2_subtraction_20", "math_grade2_addition_100"]}
        })
        
        # Insert new
        result = await db.quizzes.insert_many([quiz1, quiz2, quiz3])
        print(f"✅ Created {len(result.inserted_ids)} Grade 2 math quizzes!")
        print(f"   - Mbledhja deri në 20")
        print(f"   - Zbritja deri në 20")
        print(f"   - Mbledhja deri në 100")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(create_grade2_quizzes())
