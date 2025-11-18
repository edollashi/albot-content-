"""
Create HIGH QUALITY lessons with CLEAR questions
NO missing visualizations - only text and numbers
"""
import asyncio
import os
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def create_quality_math_lesson():
    """
    Create 1 high-quality lesson with 15 CLEAR questions
    """
    print("=" * 70)
    print("📚 KRIJIMI I MËSIMIT CILËSOR - MATEMATIKË KLASA 2")
    print("=" * 70)
    
    lesson = {
        "id": "math_klasa2_pyetje_cilsore",
        "lesson_id": "math_klasa2_pyetje_cilsore",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Matematikë Klasa 2 - Pyetje të Sakta",
        "title_en": "Math Grade 2 - Clear Questions",
        "chapter": "1",
        "difficulty": "beginner",
        "total_questions": 15,
        "estimated_time": 25,
        "objectives": [
            "• Mëso mbledhjen dhe zbritjen",
            "• Identifiko numrat tek dhe çift",
            "• Kupto konceptin e dyfishimit"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # SLIDE 1: Introduction
    lesson["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Mirësevini në Mësimin e Matematikës! 📚",
        "content_sq": "Sot do të praktikojmë mbledhje, zbritje, numra tek dhe çift, dhe dyfisha! Ke gati? Le të fillojmë! 🚀"
    })
    
    # SLIDE 2: Question 1 - Addition
    lesson["slides"].append({
        "id": "q1",
        "type": "question",
        "title_sq": "Pyetja 1: Mbledhje",
        "question_sq": "Sa bën 5 + 3?",
        "question_type": "multiple_choice",
        "options": ["8", "7", "9", "6"],
        "correct_answer": "8",
        "explanation_sq": "5 + 3 = 8. Nëse ke 5 mollë dhe merr edhe 3 të tjera, ke gjithsej 8 mollë! 🍎"
    })
    
    # SLIDE 3: Question 2 - Subtraction
    lesson["slides"].append({
        "id": "q2",
        "type": "question",
        "title_sq": "Pyetja 2: Zbritje",
        "question_sq": "Sa bën 10 - 4?",
        "question_type": "multiple_choice",
        "options": ["6", "5", "7", "4"],
        "correct_answer": "6",
        "explanation_sq": "10 - 4 = 6. Nëse ke 10 karamele dhe ha 4, të mbeten 6! 🍬"
    })
    
    # SLIDE 4: Question 3 - Even/Odd
    lesson["slides"].append({
        "id": "q3",
        "type": "question",
        "title_sq": "Pyetja 3: Numër Tek apo Çift?",
        "question_sq": "A është 8 numër tek apo çift?",
        "question_type": "multiple_choice",
        "options": ["Çift", "Tek"],
        "correct_answer": "Çift",
        "explanation_sq": "8 është numër çift sepse mund të ndahet në 2 grupe të barabarta: 4 + 4 = 8 ✅"
    })
    
    # SLIDE 5: Question 4 - Even/Odd
    lesson["slides"].append({
        "id": "q4",
        "type": "question",
        "title_sq": "Pyetja 4: Numër Tek apo Çift?",
        "question_sq": "A është 7 numër tek apo çift?",
        "question_type": "multiple_choice",
        "options": ["Tek", "Çift"],
        "correct_answer": "Tek",
        "explanation_sq": "7 është numër tek sepse nuk mund të ndahet në 2 grupe të barabarta. 3 + 4 = 7 ✅"
    })
    
    # SLIDE 6: Teaching - Doubles
    lesson["slides"].append({
        "id": "teach_doubles",
        "type": "teaching",
        "title_sq": "Mësojmë: Dyfisha 🎯",
        "content_sq": "Dyfishi i një numri do të thotë ta mbledhësh atë numër me veten e tij! Për shembull: Dyfishi i 3 = 3 + 3 = 6 ✨"
    })
    
    # SLIDE 7: Question 5 - Doubles
    lesson["slides"].append({
        "id": "q5",
        "type": "question",
        "title_sq": "Pyetja 5: Dyfisha",
        "question_sq": "Sa bën dyfishi i 5?",
        "question_type": "multiple_choice",
        "options": ["10", "8", "12", "5"],
        "correct_answer": "10",
        "explanation_sq": "Dyfishi i 5 = 5 + 5 = 10 🎉"
    })
    
    # SLIDE 8: Question 6 - Doubles
    lesson["slides"].append({
        "id": "q6",
        "type": "question",
        "title_sq": "Pyetja 6: Dyfisha",
        "question_sq": "Sa bën dyfishi i 3?",
        "question_type": "multiple_choice",
        "options": ["6", "5", "8", "3"],
        "correct_answer": "6",
        "explanation_sq": "Dyfishi i 3 = 3 + 3 = 6 ⭐"
    })
    
    # SLIDE 9: Question 7 - Comparison
    lesson["slides"].append({
        "id": "q7",
        "type": "question",
        "title_sq": "Pyetja 7: Krahasim",
        "question_sq": "Cili numër është më i madh: 12 apo 15?",
        "question_type": "multiple_choice",
        "options": ["15", "12"],
        "correct_answer": "15",
        "explanation_sq": "15 është më i madh se 12. 15 > 12 ✅"
    })
    
    # SLIDE 10: Question 8 - Comparison
    lesson["slides"].append({
        "id": "q8",
        "type": "question",
        "title_sq": "Pyetja 8: Krahasim",
        "question_sq": "Cili numër është më i vogël: 9 apo 6?",
        "question_type": "multiple_choice",
        "options": ["6", "9"],
        "correct_answer": "6",
        "explanation_sq": "6 është më i vogël se 9. 6 < 9 ✅"
    })
    
    # SLIDE 11: Question 9 - Ordering
    lesson["slides"].append({
        "id": "q9",
        "type": "question",
        "title_sq": "Pyetja 9: Renditje",
        "question_sq": "Renditi nga i vogël te i madh: 5, 2, 8",
        "question_type": "fill_blank",
        "correct_answer": "2, 5, 8",
        "explanation_sq": "Renditja e saktë nga i vogël te i madh: 2, 5, 8 ✨"
    })
    
    # SLIDE 12: Question 10 - Make 10
    lesson["slides"].append({
        "id": "q10",
        "type": "question",
        "title_sq": "Pyetja 10: Çifte për 10",
        "question_sq": "Sa duhet të shtosh te 7 për të marrë 10?",
        "question_type": "multiple_choice",
        "options": ["3", "4", "2", "5"],
        "correct_answer": "3",
        "explanation_sq": "7 + 3 = 10. Kështu që duhet të shtojmë 3! ✅"
    })
    
    # SLIDE 13: Question 11 - Addition
    lesson["slides"].append({
        "id": "q11",
        "type": "question",
        "title_sq": "Pyetja 11: Mbledhje",
        "question_sq": "Sa bën 12 + 5?",
        "question_type": "multiple_choice",
        "options": ["17", "16", "18", "15"],
        "correct_answer": "17",
        "explanation_sq": "12 + 5 = 17. Shumë mirë! 🌟"
    })
    
    # SLIDE 14: Question 12 - Subtraction
    lesson["slides"].append({
        "id": "q12",
        "type": "question",
        "title_sq": "Pyetja 12: Zbritje",
        "question_sq": "Sa bën 15 - 7?",
        "question_type": "multiple_choice",
        "options": ["8", "7", "9", "6"],
        "correct_answer": "8",
        "explanation_sq": "15 - 7 = 8. Shkëlqyeshëm! 🎉"
    })
    
    # SLIDE 15: Question 13 - Doubles
    lesson["slides"].append({
        "id": "q13",
        "type": "question",
        "title_sq": "Pyetja 13: Dyfisha",
        "question_sq": "Sa bën dyfishi i 6?",
        "question_type": "multiple_choice",
        "options": ["12", "10", "14", "6"],
        "correct_answer": "12",
        "explanation_sq": "Dyfishi i 6 = 6 + 6 = 12 🏆"
    })
    
    # SLIDE 16: Question 14 - True/False
    lesson["slides"].append({
        "id": "q14",
        "type": "question",
        "title_sq": "Pyetja 14: E Vërtetë apo E Gabuar?",
        "question_sq": "A është 20 më i madh se 18?",
        "question_type": "true_false",
        "correct_answer": True,
        "explanation_sq": "E vërtetë! 20 është më i madh se 18. 20 > 18 ✅"
    })
    
    # SLIDE 17: Question 15 - Fill blank
    lesson["slides"].append({
        "id": "q15",
        "type": "question",
        "title_sq": "Pyetja 15: Mbush Zbrazëtirën",
        "question_sq": "4 + ___ = 10. Sa është numri që mungon?",
        "question_type": "fill_blank",
        "correct_answer": "6",
        "explanation_sq": "4 + 6 = 10. Përgjigja e saktë është 6! 🎯"
    })
    
    # SLIDE 18: Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! E përfundove mësimin! 🎉",
        "content_sq": "Sot mësove mbledhje, zbritje, numra tek dhe çift, dyfisha dhe krahasime! Je shume i/e zoti/e! Vazhdo kështu! 🌟🏆"
    })
    
    # Save to database
    await db.enhanced_lessons.insert_one(lesson)
    print(f"\n✅ Mësimi u krijua me sukses!")
    print(f"📊 ID: {lesson['id']}")
    print(f"📚 Titulli: {lesson['title_sq']}")
    print(f"🎯 Pyetje: {lesson['total_questions']}")
    print(f"⏱️  Kohë: {lesson['estimated_time']} min")
    print("\n" + "=" * 70)


async def main():
    try:
        await create_quality_math_lesson()
        print("\n🎉 Mësimi cilësor u krijua me sukses!")
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
