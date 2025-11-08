"""
Generate 100+ High-Quality MASR-Aligned Quizzes
"""

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
from enhanced_quiz_generator import EnhancedAIQuizGenerator, MASR_CURRICULUM
import logging

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# MongoDB
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

LLM_API_KEY = os.environ.get('EMERGENT_LLM_KEY')


async def generate_masr_quizzes():
    """Generate comprehensive MASR curriculum quizzes"""
    
    if not LLM_API_KEY:
        logger.error("EMERGENT_LLM_KEY not found!")
        return
    
    generator = EnhancedAIQuizGenerator(api_key=LLM_API_KEY, model="gpt-4o")
    
    total_generated = 0
    failed = 0
    
    # Generate for each subject and grade
    for subject, grade_topics in MASR_CURRICULUM.items():
        logger.info(f"\n{'='*60}")
        logger.info(f"📚 SUBJECT: {subject}")
        logger.info(f"{'='*60}")
        
        for grade, topics in grade_topics.items():
            logger.info(f"\n  📖 Grade {grade}: {len(topics)} topics")
            
            # Determine difficulty based on grade
            if grade <= 3:
                difficulties = ["easy", "easy", "medium"]  # Mostly easy
            elif grade <= 6:
                difficulties = ["easy", "medium", "medium"]  # Mixed
            elif grade <= 9:
                difficulties = ["medium", "medium", "hard"]  # Medium-hard
            else:
                difficulties = ["medium", "hard", "hard"]  # Mostly hard
            
            for topic in topics:
                # Generate 2-3 quizzes per topic with different difficulties
                for difficulty in difficulties[:2]:  # 2 quizzes per topic
                    try:
                        logger.info(f"    🔄 Generating: {topic} ({difficulty})...")
                        
                        quiz_data = await generator.generate_curriculum_aligned_quiz(
                            subject=subject,
                            grade=grade,
                            topic=topic,
                            difficulty=difficulty,
                            num_questions=8 if grade >= 4 else 5,
                            language="sq"
                        )
                        
                        # Check if already exists
                        existing = await db.quizzes.find_one({
                            "title_sq": quiz_data["title_sq"],
                            "difficulty": difficulty
                        })
                        
                        if existing:
                            logger.info(f"    ⚠️  Already exists")
                            continue
                        
                        # Save
                        quiz_doc = {
                            "id": quiz_data["quiz_id"],
                            **quiz_data
                        }
                        await db.quizzes.insert_one(quiz_doc)
                        total_generated += 1
                        logger.info(f"    ✅ Generated & saved")
                        
                        # Small delay
                        await asyncio.sleep(1)
                        
                    except Exception as e:
                        logger.error(f"    ❌ Failed: {e}")
                        failed += 1
                        continue
    
    logger.info(f"\n{'='*60}")
    logger.info(f"BATCH GENERATION COMPLETE")
    logger.info(f"{'='*60}")
    logger.info(f"✅ Generated: {total_generated}")
    logger.info(f"❌ Failed: {failed}")
    logger.info(f"{'='*60}\n")
    
    # Final stats
    total_in_db = await db.quizzes.count_documents({})
    logger.info(f"📊 Total quizzes in database: {total_in_db}")
    
    masr_aligned = await db.quizzes.count_documents({"masr_aligned": True})
    logger.info(f"   MASR-aligned quizzes: {masr_aligned}")
    
    for age_group in ["3-5", "6-10", "11-14", "15-18"]:
        count = await db.quizzes.count_documents({"age_group": age_group})
        logger.info(f"   Age {age_group}: {count} quizzes")
    
    client.close()


if __name__ == "__main__":
    logger.info("🚀 ALBOT EDU - Enhanced MASR Quiz Generator")
    logger.info("   Generating 100+ curriculum-aligned quizzes\n")
    
    asyncio.run(generate_masr_quizzes())
    
    logger.info("\n✅ Generation complete!")
