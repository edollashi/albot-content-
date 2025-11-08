"""
Targeted Quiz Generation for Missing Subjects
Focus: Technology, Science, Culture, Albanian Language with age-specific content
"""

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
from enhanced_quiz_generator import EnhancedAIQuizGenerator
import logging

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

LLM_API_KEY = os.environ.get('EMERGENT_LLM_KEY')


# Targeted curriculum for missing subjects
TARGETED_QUIZZES = {
    "Albanian": {
        "3-5": [
            {"topic": "Alfabeti Shqip - Zanore", "difficulty": "easy", "questions": 5, "grade": 0},
            {"topic": "Alfabeti Shqip - Bashkëtingëllore", "difficulty": "easy", "questions": 5, "grade": 0},
            {"topic": "Fjalë të Para - Familja", "difficulty": "easy", "questions": 5, "grade": 0},
            {"topic": "Fjalë të Para - Ngjyrat", "difficulty": "easy", "questions": 5, "grade": 0},
            {"topic": "Fjalë të Para - Kafshët", "difficulty": "easy", "questions": 5, "grade": 0},
        ],
        "6-10": [
            {"topic": "Emri - Gjinia dhe Numri", "difficulty": "easy", "questions": 8, "grade": 3},
            {"topic": "Mbiemri - Cilësorë", "difficulty": "easy", "questions": 8, "grade": 3},
            {"topic": "Folja - Koha Tashme", "difficulty": "medium", "questions": 8, "grade": 4},
            {"topic": "Folja - Koha e Shkuar", "difficulty": "medium", "questions": 8, "grade": 4},
            {"topic": "Fjalia e Thjeshtë", "difficulty": "medium", "questions": 8, "grade": 5},
            {"topic": "Përemrat Vetorë", "difficulty": "medium", "questions": 8, "grade": 5},
            {"topic": "Lidhëzat", "difficulty": "medium", "questions": 8, "grade": 5},
            {"topic": "Sinonime dhe Antonime", "difficulty": "medium", "questions": 8, "grade": 5},
        ],
        "11-14": [
            {"topic": "Mënyra Dëftore - Të gjitha kohët", "difficulty": "hard", "questions": 10, "grade": 7},
            {"topic": "Mënyra Kushtore", "difficulty": "hard", "questions": 10, "grade": 8},
            {"topic": "Fjalia e Përbërë", "difficulty": "hard", "questions": 10, "grade": 8},
            {"topic": "Stili i Drejtpërdrejtë dhe i Tërthortë", "difficulty": "hard", "questions": 10, "grade": 8},
            {"topic": "Figura Stilistike", "difficulty": "hard", "questions": 10, "grade": 9},
            {"topic": "Letërsia Shqiptare - Rilindja", "difficulty": "hard", "questions": 10, "grade": 9},
        ],
        "15-18": [
            {"topic": "Sintaksa e Avancuar", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Semantika", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Letërsia Moderne Shqiptare", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Analiza Letrare - Romane", "difficulty": "expert", "questions": 10, "grade": 12},
            {"topic": "Ese Argumentuese", "difficulty": "expert", "questions": 10, "grade": 12},
        ]
    },
    "Science": {
        "6-10": [
            {"topic": "Bimët - Pjesët dhe Rritja", "difficulty": "easy", "questions": 8, "grade": 3},
            {"topic": "Kafshët - Klasifikimi", "difficulty": "easy", "questions": 8, "grade": 3},
            {"topic": "Trupi i Njeriut - Sistemet", "difficulty": "medium", "questions": 8, "grade": 4},
            {"topic": "Ciklist i Ujit", "difficulty": "medium", "questions": 8, "grade": 4},
            {"topic": "Energjia - Llojet", "difficulty": "medium", "questions": 8, "grade": 5},
            {"topic": "Materiali - Ndryshimet Fizike dhe Kimike", "difficulty": "medium", "questions": 8, "grade": 5},
        ],
        "11-14": [
            {"topic": "Qeliza - Struktura", "difficulty": "medium", "questions": 10, "grade": 7},
            {"topic": "Fotosinteza dhe Frymëmarrja", "difficulty": "hard", "questions": 10, "grade": 7},
            {"topic": "Forcat dhe Lëvizja", "difficulty": "hard", "questions": 10, "grade": 8},
            {"topic": "Reaksionet Kimike", "difficulty": "hard", "questions": 10, "grade": 8},
            {"topic": "Elektriciteti dhe Magnetizmi", "difficulty": "hard", "questions": 10, "grade": 9},
            {"topic": "Toka dhe Kozmosi", "difficulty": "hard", "questions": 10, "grade": 9},
        ],
        "15-18": [
            {"topic": "Gjenetika dhe ADN-ja", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Evolucioni", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Kimia Organike - Hidrokarburet", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Fizika Bërthamore", "difficulty": "expert", "questions": 10, "grade": 12},
            {"topic": "Bioteknologjia", "difficulty": "expert", "questions": 10, "grade": 12},
        ]
    },
    "Technology": {
        "6-10": [
            {"topic": "Hyrje në Kompjuter - Pjesët Bazë", "difficulty": "easy", "questions": 8, "grade": 4},
            {"topic": "Interneti - Siguria Online", "difficulty": "easy", "questions": 8, "grade": 5},
            {"topic": "Algoritme të Thjeshtë", "difficulty": "medium", "questions": 8, "grade": 5},
        ],
        "11-14": [
            {"topic": "Programimi - Koncepte Bazë", "difficulty": "medium", "questions": 10, "grade": 7},
            {"topic": "HTML dhe CSS Bazë", "difficulty": "medium", "questions": 10, "grade": 8},
            {"topic": "Scratch - Lojëra të Thjeshta", "difficulty": "medium", "questions": 10, "grade": 8},
            {"topic": "Python - Sintaksa Bazë", "difficulty": "hard", "questions": 10, "grade": 9},
            {"topic": "Databazat - Koncepte", "difficulty": "hard", "questions": 10, "grade": 9},
        ],
        "15-18": [
            {"topic": "Python - Funksione dhe Klasa", "difficulty": "hard", "questions": 10, "grade": 10},
            {"topic": "JavaScript - Bazat", "difficulty": "hard", "questions": 10, "grade": 10},
            {"topic": "Strukturat e të Dhënave", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Algoritme - Sorting dhe Searching", "difficulty": "expert", "questions": 10, "grade": 11},
            {"topic": "Web Development - React Bazë", "difficulty": "expert", "questions": 10, "grade": 12},
            {"topic": "Inteligjenca Artificiale - Hyrje", "difficulty": "expert", "questions": 10, "grade": 12},
        ]
    },
    "Culture": {
        "6-10": [
            {"topic": "Flamuri dhe Himni Kombëtar", "difficulty": "easy", "questions": 8, "grade": 3},
            {"topic": "Gjergj Kastrioti Skënderbeu", "difficulty": "easy", "questions": 8, "grade": 4},
            {"topic": "Qytetet Kryesore të Shqipërisë", "difficulty": "easy", "questions": 8, "grade": 4},
            {"topic": "Festa Kombëtare - 28 Nëntori", "difficulty": "easy", "questions": 8, "grade": 5},
        ],
        "11-14": [
            {"topic": "Rilindja Kombëtare", "difficulty": "medium", "questions": 10, "grade": 7},
            {"topic": "Pavarësia e Shqipërisë 1912", "difficulty": "medium", "questions": 10, "grade": 8},
            {"topic": "Nënë Tereza - Jeta dhe Vepra", "difficulty": "medium", "questions": 10, "grade": 8},
            {"topic": "Muzika dhe Vallja Shqiptare", "difficulty": "medium", "questions": 10, "grade": 9},
        ],
        "15-18": [
            {"topic": "Historia e Shqipërisë - Shekulli 20", "difficulty": "hard", "questions": 10, "grade": 11},
            {"topic": "Letërsia e Rilindjes", "difficulty": "hard", "questions": 10, "grade": 11},
            {"topic": "Arti dhe Arkitektura Shqiptare", "difficulty": "hard", "questions": 10, "grade": 12},
        ]
    }
}


async def generate_targeted_quizzes():
    """Generate quizzes for subjects that are lacking"""
    
    if not LLM_API_KEY:
        logger.error("EMERGENT_LLM_KEY not found!")
        return
    
    generator = EnhancedAIQuizGenerator(api_key=LLM_API_KEY, model="gpt-4o")
    
    total_generated = 0
    failed = 0
    
    for subject, age_groups in TARGETED_QUIZZES.items():
        logger.info(f"\n{'='*60}")
        logger.info(f"📚 SUBJECT: {subject}")
        logger.info(f"{'='*60}")
        
        for age_group, quizzes in age_groups.items():
            logger.info(f"\n  👥 Age Group: {age_group} ({len(quizzes)} quizzes)")
            
            for quiz_info in quizzes:
                try:
                    topic = quiz_info["topic"]
                    difficulty = quiz_info["difficulty"]
                    num_questions = quiz_info["questions"]
                    grade = quiz_info["grade"]
                    
                    logger.info(f"    🔄 {topic} ({difficulty})...")
                    
                    quiz_data = await generator.generate_curriculum_aligned_quiz(
                        subject=subject,
                        grade=grade,
                        topic=topic,
                        difficulty=difficulty,
                        num_questions=num_questions,
                        language="sq"
                    )
                    
                    # Check if exists
                    existing = await db.quizzes.find_one({
                        "title_sq": quiz_data["title_sq"],
                        "age_group": age_group
                    })
                    
                    if existing:
                        logger.info(f"      ⚠️  Already exists")
                        continue
                    
                    # Save
                    quiz_doc = {
                        "id": quiz_data["quiz_id"],
                        **quiz_data
                    }
                    await db.quizzes.insert_one(quiz_doc)
                    total_generated += 1
                    logger.info(f"      ✅ Saved!")
                    
                    await asyncio.sleep(1)
                    
                except Exception as e:
                    logger.error(f"      ❌ Failed: {e}")
                    failed += 1
    
    logger.info(f"\n{'='*60}")
    logger.info(f"TARGETED GENERATION COMPLETE")
    logger.info(f"{'='*60}")
    logger.info(f"✅ Generated: {total_generated}")
    logger.info(f"❌ Failed: {failed}")
    
    # Final stats
    total = await db.quizzes.count_documents({})
    logger.info(f"\n📊 Total quizzes in DB: {total}")
    
    for subject in ["Albanian", "Science", "Technology", "Culture"]:
        count = await db.quizzes.count_documents({"module_id": subject.lower()})
        logger.info(f"   {subject}: {count} quizzes")
    
    for age_group in ["3-5", "6-10", "11-14", "15-18"]:
        count = await db.quizzes.count_documents({"age_group": age_group})
        logger.info(f"   Age {age_group}: {count} quizzes")
    
    client.close()


if __name__ == "__main__":
    logger.info("🚀 Targeted Quiz Generation - Missing Subjects")
    logger.info("   Albanian, Science, Technology, Culture\n")
    
    asyncio.run(generate_targeted_quizzes())
    
    logger.info("\n✅ Generation complete!")
