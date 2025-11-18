"""
Create lessons based on REAL Albanian Grade 2 curriculum
Based on the actual textbook photos provided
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


async def create_curriculum_lesson():
    """
    Create lesson based on REAL Grade 2 Albanian curriculum
    """
    print("=" * 70)
    print("📚 MËSIM BAZUAR NË CURRICULUMIN E KLASËS 2 SHQIPTARE")
    print("=" * 70)
    
    # Delete old lesson first
    await db.enhanced_lessons.delete_many({'id': 'math_klasa2_pyetje_cilsore'})
    print("🗑️  Mësimi i vjetër u fshi")
    
    lesson = {
        "id": "math_klasa2_curriculum_real",
        "lesson_id": "math_klasa2_curriculum_real",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Matematikë Klasa 2 - Sipas Curriculumit Shqiptar",
        "title_en": "Math Grade 2 - Albanian Curriculum",
        "chapter": "1-4",
        "difficulty": "beginner",
        "total_questions": 18,
        "estimated_time": 30,
        "objectives": [
            "• Numëroj me nga 10-të dhe me nga një",
            "• Mbledh dhe zbres numra deri në 100",
            "• Identifikoj numrat tek dhe çift"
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
        "title_sq": "Mirësevini! 🎯",
        "content_sq": "Sot do të punojmë me numra deri në 100! Do të mësojmë të numërojmë me nga 10-të, të mbledhim dhe të zbresim. Gati? Le të fillojmë! 🚀"
    })
    
    # SLIDE 2: Teaching - Counting by 10s
    lesson["slides"].append({
        "id": "teach_10s",
        "type": "teaching",
        "title_sq": "Numërimi me nga 10-të 🔟",
        "content_sq": "Kur numërojmë me nga 10-të, shqo numrat 10, 20, 30, 40, 50... Çdo here shtojmë 10! Shembull: 25, 35, 45, 55 (shtojmë 10 çdo herë) ✨"
    })
    
    # SLIDE 3: Q1 - Counting by 10s (ascending)
    lesson["slides"].append({
        "id": "q1",
        "type": "question",
        "title_sq": "Pyetja 1: Numërimi me nga 10-të",
        "question_sq": "Cili numër vjen pas: 20, 30, 40, ___",
        "question_type": "multiple_choice",
        "options": ["50", "45", "41", "60"],
        "correct_answer": "50",
        "explanation_sq": "Numrat rriten me nga 10-të! 20→30→40→50 ✅"
    })
    
    # SLIDE 4: Q2 - Counting by 10s (descending)
    lesson["slides"].append({
        "id": "q2",
        "type": "question",
        "title_sq": "Pyetja 2: Zbritje me nga 10-të",
        "question_sq": "Cili numër vjen pas: 80, 70, 60, ___",
        "question_type": "multiple_choice",
        "options": ["50", "59", "51", "40"],
        "correct_answer": "50",
        "explanation_sq": "Numrat zbresin me nga 10-të! 80→70→60→50 ✅"
    })
    
    # SLIDE 5: Q3 - Counting by 1s
    lesson["slides"].append({
        "id": "q3",
        "type": "question",
        "title_sq": "Pyetja 3: Numërimi me nga një",
        "question_sq": "Plotëso: 45, 46, 47, ___",
        "question_type": "multiple_choice",
        "options": ["48", "57", "50", "49"],
        "correct_answer": "48",
        "explanation_sq": "Numrat rriten me nga një! 45→46→47→48 ✅"
    })
    
    # SLIDE 6: Q4 - Missing number in sequence
    lesson["slides"].append({
        "id": "q4",
        "type": "question",
        "title_sq": "Pyetja 4: Gjej numrin që mungon",
        "question_sq": "Gjej numrin që mungon: 12, 22, ___, 42",
        "question_type": "fill_blank",
        "correct_answer": "32",
        "explanation_sq": "Numrat rriten me nga 10-të! 12→22→32→42 ✨"
    })
    
    # SLIDE 7: Teaching - Addition
    lesson["slides"].append({
        "id": "teach_addition",
        "type": "teaching",
        "title_sq": "Mbledhja 🧮",
        "content_sq": "Kur mbledhim, bashkojmë numrat! Shembull: 23 + 10 = 33 (shtojmë 10 te 23). Provoje edhe ti! 🎯"
    })
    
    # SLIDE 8: Q5 - Addition with 10
    lesson["slides"].append({
        "id": "q5",
        "type": "question",
        "title_sq": "Pyetja 5: Mbledhje",
        "question_sq": "Sa bën 15 + 10?",
        "question_type": "multiple_choice",
        "options": ["25", "20", "16", "30"],
        "correct_answer": "25",
        "explanation_sq": "15 + 10 = 25. Kur shtojmë 10, shqojmë nga 15 në 25! 🎉"
    })
    
    # SLIDE 9: Q6 - Addition
    lesson["slides"].append({
        "id": "q6",
        "type": "question",
        "title_sq": "Pyetja 6: Mbledhje",
        "question_sq": "Sa bën 34 + 20?",
        "question_type": "multiple_choice",
        "options": ["54", "44", "36", "56"],
        "correct_answer": "54",
        "explanation_sq": "34 + 20 = 54. Mbledhim dhjetëshet: 30 + 20 = 50, pastaj shtojmë 4 = 54! ⭐"
    })
    
    # SLIDE 10: Q7 - Subtraction with 10
    lesson["slides"].append({
        "id": "q7",
        "type": "question",
        "title_sq": "Pyetja 7: Zbritje",
        "question_sq": "Sa bën 45 - 10?",
        "question_type": "multiple_choice",
        "options": ["35", "40", "36", "55"],
        "correct_answer": "35",
        "explanation_sq": "45 - 10 = 35. Zbresim 10 nga 45! ✅"
    })
    
    # SLIDE 11: Q8 - Subtraction
    lesson["slides"].append({
        "id": "q8",
        "type": "question",
        "title_sq": "Pyetja 8: Zbritje",
        "question_sq": "Sa bën 67 - 20?",
        "question_type": "multiple_choice",
        "options": ["47", "57", "65", "87"],
        "correct_answer": "47",
        "explanation_sq": "67 - 20 = 47. Zbresim dhjetëshet: 60 - 20 = 40, pastaj shtojmë 7 = 47! 🌟"
    })
    
    # SLIDE 12: Teaching - Tens and Ones
    lesson["slides"].append({
        "id": "teach_tens_ones",
        "type": "teaching",
        "title_sq": "Dhjetëshe dhe Njëshes 🔢",
        "content_sq": "Çdo numër ka dhjetëshe dhe njëshes! Në numrin 47: 4 dhjetëshe (40) dhe 7 njëshes (7). 40 + 7 = 47 ✨"
    })
    
    # SLIDE 13: Q9 - Tens and Ones
    lesson["slides"].append({
        "id": "q9",
        "type": "question",
        "title_sq": "Pyetja 9: Dhjetëshe dhe Njëshes",
        "question_sq": "Sa dhjetëshe ka numri 56?",
        "question_type": "multiple_choice",
        "options": ["5", "6", "56", "50"],
        "correct_answer": "5",
        "explanation_sq": "56 = 5 dhjetëshe dhe 6 njëshes. Pra ka 5 dhjetëshe! 🎯"
    })
    
    # SLIDE 14: Q10 - Tens and Ones
    lesson["slides"].append({
        "id": "q10",
        "type": "question",
        "title_sq": "Pyetja 10: Dhjetëshe dhe Njëshes",
        "question_sq": "Sa njëshes ka numri 73?",
        "question_type": "multiple_choice",
        "options": ["3", "7", "73", "30"],
        "correct_answer": "3",
        "explanation_sq": "73 = 7 dhjetëshe dhe 3 njëshes. Pra ka 3 njëshes! ⭐"
    })
    
    # SLIDE 15: Q11 - Even/Odd
    lesson["slides"].append({
        "id": "q11",
        "type": "question",
        "title_sq": "Pyetja 11: Numër Tek apo Çift?",
        "question_sq": "A është 24 numër tek apo çift?",
        "question_type": "multiple_choice",
        "options": ["Çift", "Tek"],
        "correct_answer": "Çift",
        "explanation_sq": "24 është numër çift sepse përfundon me 4 (2, 4, 6, 8, 0 janë çift) ✅"
    })
    
    # SLIDE 16: Q12 - Even/Odd
    lesson["slides"].append({
        "id": "q12",
        "type": "question",
        "title_sq": "Pyetja 12: Numër Tek apo Çift?",
        "question_sq": "A është 37 numër tek apo çift?",
        "question_type": "multiple_choice",
        "options": ["Tek", "Çift"],
        "correct_answer": "Tek",
        "explanation_sq": "37 është numër tek sepse përfundon me 7 (1, 3, 5, 7, 9 janë tek) ✅"
    })
    
    # SLIDE 17: Q13 - Comparison
    lesson["slides"].append({
        "id": "q13",
        "type": "question",
        "title_sq": "Pyetja 13: Krahasim",
        "question_sq": "Cili numër është më i madh: 68 apo 86?",
        "question_type": "multiple_choice",
        "options": ["86", "68"],
        "correct_answer": "86",
        "explanation_sq": "86 është më i madh se 68. Shqojmë dhjetëshet: 8 > 6, pra 86 > 68 ✅"
    })
    
    # SLIDE 18: Q14 - Comparison
    lesson["slides"].append({
        "id": "q14",
        "type": "question",
        "title_sq": "Pyetja 14: Krahasim",
        "question_sq": "Cili numër është më i vogël: 45 apo 54?",
        "question_type": "multiple_choice",
        "options": ["45", "54"],
        "correct_answer": "45",
        "explanation_sq": "45 është më i vogël se 54. Shqojmë dhjetëshet: 4 < 5, pra 45 < 54 ✅"
    })
    
    # SLIDE 19: Q15 - Ordering
    lesson["slides"].append({
        "id": "q15",
        "type": "question",
        "title_sq": "Pyetja 15: Renditje",
        "question_sq": "Renditi nga i vogël te i madh: 62, 26, 52",
        "question_type": "fill_blank",
        "correct_answer": "26, 52, 62",
        "explanation_sq": "Renditja e saktë: 26 < 52 < 62 ✨"
    })
    
    # SLIDE 20: Q16 - Make 100
    lesson["slides"].append({
        "id": "q16",
        "type": "question",
        "title_sq": "Pyetja 16: Çifte për 100",
        "question_sq": "Sa duhet të shtosh te 70 për të marrë 100?",
        "question_type": "multiple_choice",
        "options": ["30", "20", "40", "10"],
        "correct_answer": "30",
        "explanation_sq": "70 + 30 = 100. Kështu që duhet të shtojmë 30! 🎯"
    })
    
    # SLIDE 21: Q17 - Addition challenge
    lesson["slides"].append({
        "id": "q17",
        "type": "question",
        "title_sq": "Pyetja 17: Mbledhje (Sfidë)",
        "question_sq": "Sa bën 48 + 25?",
        "question_type": "multiple_choice",
        "options": ["73", "63", "74", "83"],
        "correct_answer": "73",
        "explanation_sq": "48 + 25 = 73. Mbledhim: 40+20=60 dhe 8+5=13, pastaj 60+13=73! 🏆"
    })
    
    # SLIDE 22: Q18 - Subtraction challenge
    lesson["slides"].append({
        "id": "q18",
        "type": "question",
        "title_sq": "Pyetja 18: Zbritje (Sfidë)",
        "question_sq": "Sa bën 85 - 37?",
        "question_type": "multiple_choice",
        "options": ["48", "52", "58", "42"],
        "correct_answer": "48",
        "explanation_sq": "85 - 37 = 48. Zbresim: 85-30=55, pastaj 55-7=48! 🌟"
    })
    
    # SLIDE 23: Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! 🎉 E përfundove mësimin!",
        "content_sq": "Sot mësove të numërosh me nga 10-të, të mbledhësh dhe të zbresësh numra deri në 100, dhe të identifikosh dhjetëshet dhe njëshet! Je shume i/e zoti/e! Vazhdo kështu! 🏆🌟"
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
        await create_curriculum_lesson()
        print("\n🎉 Mësimi sipas curriculumit shqiptar u krijua me sukses!")
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
