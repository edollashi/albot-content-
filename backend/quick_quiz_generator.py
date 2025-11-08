"""
Quick Quiz Generator - Generate essential quizzes for immediate testing
"""

import asyncio
import sys
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
from quiz_generator_ai import AIQuizGenerator
import logging

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# LLM API Key
LLM_API_KEY = os.environ.get('EMERGENT_LLM_KEY')


# Essential quizzes for each age group (5 per age group for quick testing)
ESSENTIAL_QUIZZES = {
    "3-5": {
        "Math": [
            {"topic": "Counting 1-10", "difficulty": "easy", "num_questions": 5, "grade": 0},
            {"topic": "Basic Shapes", "difficulty": "easy", "num_questions": 5, "grade": 0},
        ],
        "Albanian": [
            {"topic": "Albanian Alphabet A-E", "difficulty": "easy", "num_questions": 5, "grade": 0},
        ],
        "Science": [
            {"topic": "Body Parts", "difficulty": "easy", "num_questions": 5, "grade": 0},
            {"topic": "Animal Sounds", "difficulty": "easy", "num_questions": 5, "grade": 0},
        ]
    },
    "6-10": {
        "Math": [
            {"topic": "Addition up to 100", "difficulty": "easy", "num_questions": 8, "grade": 4},
            {"topic": "Multiplication Tables 1-5", "difficulty": "medium", "num_questions": 8, "grade": 4},
        ],
        "Albanian": [
            {"topic": "Nouns and Articles", "difficulty": "easy", "num_questions": 8, "grade": 4},
        ],
        "Science": [
            {"topic": "Plants and Growth", "difficulty": "easy", "num_questions": 8, "grade": 4},
            {"topic": "Animal Habitats", "difficulty": "easy", "num_questions": 8, "grade": 4},
        ]
    },
    "11-14": {
        "Math": [
            {"topic": "Integers Operations", "difficulty": "medium", "num_questions": 10, "grade": 8},
            {"topic": "Basic Algebra", "difficulty": "medium", "num_questions": 10, "grade": 8},
        ],
        "Albanian": [
            {"topic": "Verb Tenses", "difficulty": "medium", "num_questions": 10, "grade": 8},
        ],
        "Science": [
            {"topic": "Cell Structure", "difficulty": "medium", "num_questions": 10, "grade": 8},
            {"topic": "Forces and Motion", "difficulty": "medium", "num_questions": 10, "grade": 8},
        ]
    },
    "15-18": {
        "Math": [
            {"topic": "Quadratic Equations", "difficulty": "hard", "num_questions": 10, "grade": 11},
            {"topic": "Trigonometry Basics", "difficulty": "hard", "num_questions": 10, "grade": 11},
        ],
        "Albanian": [
            {"topic": "Advanced Grammar", "difficulty": "hard", "num_questions": 10, "grade": 11},
        ],
        "Science": [
            {"topic": "Genetics and DNA", "difficulty": "hard", "num_questions": 10, "grade": 11},
            {"topic": "Chemical Reactions", "difficulty": "hard", "num_questions": 10, "grade": 11},
        ]
    }
}


async def generate_essential_quizzes():
    """Generate essential quizzes quickly"""
    
    if not LLM_API_KEY:
        logger.error("EMERGENT_LLM_KEY not found!")
        return
    
    generator = AIQuizGenerator(api_key=LLM_API_KEY, model="gpt-4o")
    
    total_generated = 0
    failed_count = 0
    
    for age_group, subjects in ESSENTIAL_QUIZZES.items():
        logger.info(f"\n{'='*50}")
        logger.info(f"AGE GROUP: {age_group}")
        logger.info(f"{'='*50}")
        
        for subject, topics in subjects.items():
            logger.info(f"\n📚 {subject}")
            
            for topic_info in topics:
                topic = topic_info["topic"]
                difficulty = topic_info["difficulty"]
                num_questions = topic_info["num_questions"]
                grade = topic_info["grade"]
                
                try:
                    logger.info(f"  🔄 Generating: {topic}...")
                    
                    quiz_data = await generator.generate_quiz(
                        subject=subject,
                        grade=grade,
                        topic=topic,
                        difficulty=difficulty,
                        num_questions=num_questions,
                        language="sq"
                    )
                    
                    # Add age_group and grade
                    quiz_data["age_group"] = age_group
                    quiz_data["grade"] = grade
                    
                    # Save to database
                    quiz_doc = {
                        "id": quiz_data["quiz_id"],
                        **quiz_data
                    }
                    
                    existing = await db.quizzes.find_one({"id": quiz_data["quiz_id"]})
                    if not existing:
                        await db.quizzes.insert_one(quiz_doc)
                        total_generated += 1
                        logger.info(f"  ✅ Saved: {topic}")
                    else:
                        logger.info(f"  ⚠️  Exists: {topic}")
                    
                    await asyncio.sleep(0.5)
                    
                except Exception as e:
                    logger.error(f"  ❌ Failed: {topic} - {e}")
                    failed_count += 1
    
    logger.info(f"\n{'='*50}")
    logger.info(f"GENERATION COMPLETE")
    logger.info(f"Generated: {total_generated} | Failed: {failed_count}")
    logger.info(f"{'='*50}\n")
    
    # Stats
    total_in_db = await db.quizzes.count_documents({})
    logger.info(f"📊 Total quizzes in DB: {total_in_db}")
    
    for age_group in ["3-5", "6-10", "11-14", "15-18"]:
        count = await db.quizzes.count_documents({"age_group": age_group})
        logger.info(f"   Age {age_group}: {count} quizzes")


if __name__ == "__main__":
    logger.info("🚀 Quick Quiz Generator - Essential Quizzes\n")
    asyncio.run(generate_essential_quizzes())
    logger.info("\n✅ Done!")
