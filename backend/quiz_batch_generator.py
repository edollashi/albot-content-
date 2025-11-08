"""
Batch Quiz Generator for ALBOT EDU Platform
Systematically generates comprehensive quiz content for all age groups and subjects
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


# Define comprehensive curriculum for all age groups
QUIZ_CURRICULUM = {
    "3-5": {  # Preschool
        "Math": [
            {"topic": "Counting 1-10", "difficulty": "easy", "num_questions": 5},
            {"topic": "Counting 11-20", "difficulty": "easy", "num_questions": 5},
            {"topic": "Basic Shapes - Circle, Square, Triangle", "difficulty": "easy", "num_questions": 5},
            {"topic": "Colors - Primary Colors", "difficulty": "easy", "num_questions": 5},
            {"topic": "Bigger and Smaller", "difficulty": "easy", "num_questions": 5},
            {"topic": "Simple Patterns", "difficulty": "easy", "num_questions": 5},
            {"topic": "Counting Objects", "difficulty": "easy", "num_questions": 5},
        ],
        "Albanian": [
            {"topic": "Albanian Alphabet Sounds", "difficulty": "easy", "num_questions": 5},
            {"topic": "Simple Words - Family", "difficulty": "easy", "num_questions": 5},
            {"topic": "Simple Words - Animals", "difficulty": "easy", "num_questions": 5},
            {"topic": "Simple Words - Food", "difficulty": "easy", "num_questions": 5},
            {"topic": "Greetings in Albanian", "difficulty": "easy", "num_questions": 5},
        ],
        "Science": [
            {"topic": "Body Parts", "difficulty": "easy", "num_questions": 5},
            {"topic": "Animal Sounds", "difficulty": "easy", "num_questions": 5},
            {"topic": "Day and Night", "difficulty": "easy", "num_questions": 5},
            {"topic": "Weather - Sun, Rain, Snow", "difficulty": "easy", "num_questions": 5},
        ]
    },
    "6-10": {  # Elementary - Grades 1-5
        "Math": [
            {"topic": "Addition up to 100", "difficulty": "easy", "num_questions": 8},
            {"topic": "Subtraction up to 100", "difficulty": "easy", "num_questions": 8},
            {"topic": "Multiplication Tables 1-5", "difficulty": "medium", "num_questions": 8},
            {"topic": "Multiplication Tables 6-10", "difficulty": "medium", "num_questions": 8},
            {"topic": "Division Basics", "difficulty": "medium", "num_questions": 8},
            {"topic": "Place Value - Hundreds", "difficulty": "medium", "num_questions": 8},
            {"topic": "Place Value - Thousands", "difficulty": "medium", "num_questions": 8},
            {"topic": "Fractions - Halves and Quarters", "difficulty": "medium", "num_questions": 8},
            {"topic": "Basic Geometry - Angles", "difficulty": "medium", "num_questions": 8},
            {"topic": "Measurement - Length and Mass", "difficulty": "medium", "num_questions": 8},
            {"topic": "Time - Hours and Minutes", "difficulty": "medium", "num_questions": 8},
            {"topic": "Money - Leke Calculations", "difficulty": "medium", "num_questions": 8},
        ],
        "Albanian": [
            {"topic": "Nouns and Articles", "difficulty": "easy", "num_questions": 8},
            {"topic": "Adjectives", "difficulty": "easy", "num_questions": 8},
            {"topic": "Verbs - Present Tense", "difficulty": "medium", "num_questions": 8},
            {"topic": "Reading Comprehension - Short Stories", "difficulty": "medium", "num_questions": 8},
            {"topic": "Synonyms and Antonyms", "difficulty": "medium", "num_questions": 8},
            {"topic": "Sentence Structure", "difficulty": "medium", "num_questions": 8},
            {"topic": "Albanian Folklore Tales", "difficulty": "easy", "num_questions": 8},
        ],
        "Science": [
            {"topic": "Plants - Parts and Growth", "difficulty": "easy", "num_questions": 8},
            {"topic": "Animals - Habitats", "difficulty": "easy", "num_questions": 8},
            {"topic": "Human Body - Organs", "difficulty": "medium", "num_questions": 8},
            {"topic": "Water Cycle", "difficulty": "medium", "num_questions": 8},
            {"topic": "Seasons and Weather", "difficulty": "easy", "num_questions": 8},
            {"topic": "Simple Machines", "difficulty": "medium", "num_questions": 8},
            {"topic": "Matter - Solids, Liquids, Gases", "difficulty": "medium", "num_questions": 8},
        ],
        "Culture": [
            {"topic": "Albanian Flag and Symbols", "difficulty": "easy", "num_questions": 8},
            {"topic": "Albanian Heroes - Skanderbeg", "difficulty": "medium", "num_questions": 8},
            {"topic": "Traditional Albanian Clothing", "difficulty": "easy", "num_questions": 8},
            {"topic": "Albanian Festivals", "difficulty": "easy", "num_questions": 8},
        ]
    },
    "11-14": {  # Middle School - Grades 6-9
        "Math": [
            {"topic": "Integers - Addition and Subtraction", "difficulty": "medium", "num_questions": 10},
            {"topic": "Integers - Multiplication and Division", "difficulty": "medium", "num_questions": 10},
            {"topic": "Fractions - Operations", "difficulty": "medium", "num_questions": 10},
            {"topic": "Decimals and Percentages", "difficulty": "medium", "num_questions": 10},
            {"topic": "Algebraic Expressions", "difficulty": "hard", "num_questions": 10},
            {"topic": "Linear Equations", "difficulty": "hard", "num_questions": 10},
            {"topic": "Geometry - Area and Perimeter", "difficulty": "medium", "num_questions": 10},
            {"topic": "Geometry - Volume", "difficulty": "hard", "num_questions": 10},
            {"topic": "Ratios and Proportions", "difficulty": "medium", "num_questions": 10},
            {"topic": "Basic Statistics - Mean, Median, Mode", "difficulty": "medium", "num_questions": 10},
            {"topic": "Coordinate Geometry", "difficulty": "hard", "num_questions": 10},
        ],
        "Albanian": [
            {"topic": "Verb Tenses - Past and Future", "difficulty": "medium", "num_questions": 10},
            {"topic": "Complex Sentences", "difficulty": "hard", "num_questions": 10},
            {"topic": "Literature - Albanian Poets", "difficulty": "medium", "num_questions": 10},
            {"topic": "Essay Writing Techniques", "difficulty": "hard", "num_questions": 10},
            {"topic": "Albanian Dialects", "difficulty": "medium", "num_questions": 10},
        ],
        "Science": [
            {"topic": "Cell Structure and Function", "difficulty": "medium", "num_questions": 10},
            {"topic": "Photosynthesis", "difficulty": "medium", "num_questions": 10},
            {"topic": "Human Body Systems", "difficulty": "hard", "num_questions": 10},
            {"topic": "Chemical Reactions", "difficulty": "hard", "num_questions": 10},
            {"topic": "Forces and Motion", "difficulty": "medium", "num_questions": 10},
            {"topic": "Energy Types and Transformation", "difficulty": "medium", "num_questions": 10},
            {"topic": "Earth Layers and Plate Tectonics", "difficulty": "hard", "num_questions": 10},
            {"topic": "Solar System and Astronomy", "difficulty": "medium", "num_questions": 10},
        ],
        "Technology": [
            {"topic": "Introduction to Coding - Algorithms", "difficulty": "easy", "num_questions": 10},
            {"topic": "Basic Programming Concepts", "difficulty": "medium", "num_questions": 10},
            {"topic": "Internet and Web Safety", "difficulty": "easy", "num_questions": 10},
            {"topic": "Computer Hardware Basics", "difficulty": "easy", "num_questions": 10},
        ],
        "Culture": [
            {"topic": "Albanian Independence History", "difficulty": "medium", "num_questions": 10},
            {"topic": "Famous Albanian Writers", "difficulty": "medium", "num_questions": 10},
            {"topic": "Albanian Traditional Music", "difficulty": "easy", "num_questions": 10},
            {"topic": "Mother Teresa - Life and Legacy", "difficulty": "medium", "num_questions": 10},
        ]
    },
    "15-18": {  # High School - Grades 10-12
        "Math": [
            {"topic": "Quadratic Equations", "difficulty": "hard", "num_questions": 10},
            {"topic": "Functions and Graphs", "difficulty": "hard", "num_questions": 10},
            {"topic": "Trigonometry Basics", "difficulty": "hard", "num_questions": 10},
            {"topic": "Logarithms and Exponents", "difficulty": "expert", "num_questions": 10},
            {"topic": "Calculus - Derivatives", "difficulty": "expert", "num_questions": 10},
            {"topic": "Calculus - Integrals", "difficulty": "expert", "num_questions": 10},
            {"topic": "Probability", "difficulty": "hard", "num_questions": 10},
            {"topic": "Sequences and Series", "difficulty": "hard", "num_questions": 10},
            {"topic": "Matrices", "difficulty": "expert", "num_questions": 10},
        ],
        "Albanian": [
            {"topic": "Advanced Grammar - Conditional Mood", "difficulty": "hard", "num_questions": 10},
            {"topic": "Albanian Literature Analysis", "difficulty": "hard", "num_questions": 10},
            {"topic": "Rhetorical Devices", "difficulty": "expert", "num_questions": 10},
            {"topic": "Academic Writing", "difficulty": "hard", "num_questions": 10},
        ],
        "Science": [
            {"topic": "Genetics and DNA", "difficulty": "hard", "num_questions": 10},
            {"topic": "Evolution and Natural Selection", "difficulty": "hard", "num_questions": 10},
            {"topic": "Organic Chemistry", "difficulty": "expert", "num_questions": 10},
            {"topic": "Acids, Bases and pH", "difficulty": "hard", "num_questions": 10},
            {"topic": "Electricity and Magnetism", "difficulty": "hard", "num_questions": 10},
            {"topic": "Nuclear Physics", "difficulty": "expert", "num_questions": 10},
            {"topic": "Climate Change", "difficulty": "medium", "num_questions": 10},
        ],
        "Technology": [
            {"topic": "Advanced Programming - Python", "difficulty": "hard", "num_questions": 10},
            {"topic": "Web Development Basics", "difficulty": "medium", "num_questions": 10},
            {"topic": "Data Structures", "difficulty": "expert", "num_questions": 10},
            {"topic": "Artificial Intelligence Basics", "difficulty": "hard", "num_questions": 10},
        ]
    }
}


async def generate_and_save_quizzes():
    """Generate all quizzes systematically and save to database"""
    
    if not LLM_API_KEY:
        logger.error("EMERGENT_LLM_KEY not found in environment!")
        return
    
    generator = AIQuizGenerator(api_key=LLM_API_KEY, model="gpt-4o")
    
    total_generated = 0
    failed_count = 0
    
    # Map age groups to grades for better curriculum alignment
    age_to_grade_map = {
        "3-5": 0,  # Preschool represented as 0
        "6-10": 4,  # Representative grade
        "11-14": 8,  # Representative grade
        "15-18": 11  # Representative grade
    }
    
    for age_group, subjects in QUIZ_CURRICULUM.items():
        logger.info(f"\n{'='*60}")
        logger.info(f"GENERATING QUIZZES FOR AGE GROUP: {age_group}")
        logger.info(f"{'='*60}\n")
        
        representative_grade = age_to_grade_map[age_group]
        
        for subject, topics in subjects.items():
            logger.info(f"\n📚 Subject: {subject}")
            logger.info(f"   Topics to generate: {len(topics)}")
            
            for topic_info in topics:
                topic = topic_info["topic"]
                difficulty = topic_info["difficulty"]
                num_questions = topic_info["num_questions"]
                
                try:
                    logger.info(f"   🔄 Generating: {topic} ({difficulty})...")
                    
                    # Generate quiz with AI
                    quiz_data = await generator.generate_quiz(
                        subject=subject,
                        grade=representative_grade if isinstance(representative_grade, int) else 0,
                        topic=topic,
                        difficulty=difficulty,
                        num_questions=num_questions,
                        language="sq"
                    )
                    
                    # Add age_group and grade fields
                    quiz_data["age_group"] = age_group
                    if isinstance(representative_grade, int):
                        quiz_data["grade"] = representative_grade
                    else:
                        quiz_data["grade"] = "preschool"
                    
                    # Save to database
                    quiz_doc = {
                        "id": quiz_data["quiz_id"],
                        **quiz_data
                    }
                    
                    # Check if quiz already exists
                    existing = await db.quizzes.find_one({"id": quiz_data["quiz_id"]})
                    if not existing:
                        await db.quizzes.insert_one(quiz_doc)
                        total_generated += 1
                        logger.info(f"   ✅ Generated & saved: {topic}")
                    else:
                        logger.info(f"   ⚠️  Already exists: {topic}")
                    
                    # Small delay to avoid rate limiting
                    await asyncio.sleep(1)
                    
                except Exception as e:
                    logger.error(f"   ❌ Failed to generate {topic}: {e}")
                    failed_count += 1
                    continue
    
    logger.info(f"\n{'='*60}")
    logger.info(f"BATCH GENERATION COMPLETE")
    logger.info(f"{'='*60}")
    logger.info(f"✅ Total quizzes generated: {total_generated}")
    logger.info(f"❌ Failed: {failed_count}")
    logger.info(f"{'='*60}\n")
    
    # Get final stats
    total_in_db = await db.quizzes.count_documents({})
    logger.info(f"📊 Total quizzes in database: {total_in_db}")
    
    # Count by age group
    for age_group in ["3-5", "6-10", "11-14", "15-18"]:
        count = await db.quizzes.count_documents({"age_group": age_group})
        logger.info(f"   Age {age_group}: {count} quizzes")


async def verify_quiz_coverage():
    """Verify quiz coverage across age groups"""
    logger.info("\n" + "="*60)
    logger.info("VERIFYING QUIZ COVERAGE")
    logger.info("="*60 + "\n")
    
    for age_group in ["3-5", "6-10", "11-14", "15-18"]:
        quizzes = await db.quizzes.find({"age_group": age_group}, {"_id": 0}).to_list(None)
        
        logger.info(f"\n📊 Age Group: {age_group}")
        logger.info(f"   Total quizzes: {len(quizzes)}")
        
        # Group by subject
        subjects = {}
        for quiz in quizzes:
            subject = quiz.get("module_id", "unknown")
            if subject not in subjects:
                subjects[subject] = 0
            subjects[subject] += 1
        
        for subject, count in subjects.items():
            logger.info(f"   - {subject}: {count} quizzes")


if __name__ == "__main__":
    logger.info("🚀 Starting ALBOT EDU Batch Quiz Generator")
    logger.info("   Using GPT-4o with Emergent LLM Key\n")
    
    # Run generation
    asyncio.run(generate_and_save_quizzes())
    
    # Verify coverage
    asyncio.run(verify_quiz_coverage())
    
    logger.info("\n✅ Batch generation complete!")
