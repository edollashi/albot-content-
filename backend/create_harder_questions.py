"""
Create HARDER questions based on Grade 2 Albanian curriculum
Based on actual textbook analysis
"""
import asyncio
import os
import random
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


def randomize_options(options, correct_answer):
    """Randomize option positions"""
    shuffled = options.copy()
    random.shuffle(shuffled)
    return shuffled, correct_answer


async def create_harder_lesson():
    """
    Create harder lesson based on Grade 2 curriculum
    """
    print("=" * 70)
    print("📚 MËSIM MË I VËSHTIRË - KLASA 2 SHQIPTARE")
    print("=" * 70)
    
    # Delete old lesson
    await db.enhanced_lessons.delete_many({'id': 'math_klasa2_curriculum_real'})
    print("🗑️  Mësimi i vjetër u fshi")
    
    lesson = {
        "id": "math_klasa2_harder",
        "lesson_id": "math_klasa2_harder",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Matematikë Klasa 2 - Niveli i Vërtetë",
        "title_en": "Math Grade 2 - Real Level",
        "chapter": "1-6",
        "difficulty": "intermediate",
        "total_questions": 20,
        "estimated_time": 35,
        "objectives": [
            "• Mbledh dhe zbres numra dyshifrorë",
            "• Punon me dhjetëshe dhe njëshes",
            "• Zgjidh probleme me numra deri në 100"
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
        "title_sq": "Gati për Sfidë? 🎯",
        "content_sq": "Sot do të zgjidhim probleme me numra deri në 100! Do të punojmë me mbledhje, zbritje, dhe dhjetëshe. A je gati? Le të fillojmë! 💪"
    })
    
    # Q1: Addition with carrying
    opts, ans = randomize_options(["64", "54", "74", "44"], "64")
    lesson["slides"].append({
        "id": "q1",
        "type": "question",
        "title_sq": "Pyetja 1: Mbledhje",
        "question_sq": "Sa bën 37 + 27?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "37 + 27 = 64. Mbledhim: 30+20=50 dhe 7+7=14, pastaj 50+14=64! 🎯"
    })
    
    # Q2: Subtraction with borrowing
    opts, ans = randomize_options(["18", "28", "22", "32"], "18")
    lesson["slides"].append({
        "id": "q2",
        "type": "question",
        "title_sq": "Pyetja 2: Zbritje",
        "question_sq": "Sa bën 52 - 34?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "52 - 34 = 18. Zbresim: 52-30=22, pastaj 22-4=18! ✅"
    })
    
    # Q3: Missing number (by 10s)
    lesson["slides"].append({
        "id": "q3",
        "type": "question",
        "title_sq": "Pyetja 3: Gjej Numrin që Mungon",
        "question_sq": "Gjej numrin që mungon: 23, 33, ___, 53, 63",
        "question_type": "multiple_choice",
        "options": ["43", "44", "42", "34"],
        "correct_answer": "43",
        "explanation_sq": "Numrat rriten me nga 10-të! 23→33→43→53→63 ✨"
    })
    
    # Q4: Word problem
    opts, ans = randomize_options(["17", "27", "7", "37"], "17")
    lesson["slides"].append({
        "id": "q4",
        "type": "question",
        "title_sq": "Pyetja 4: Problemi",
        "question_sq": "Eni ka 45 karamele. Ai i jep 28 shokëve. Sa i mbeten?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "45 - 28 = 17 karamele. Enit i mbeten 17 karamele! 🍬"
    })
    
    # Q5: Tens and Ones decomposition
    opts, ans = randomize_options(["80 dhe 6", "8 dhe 6", "8 dhe 60", "86 dhe 0"], "80 dhe 6")
    lesson["slides"].append({
        "id": "q5",
        "type": "question",
        "title_sq": "Pyetja 5: Dhjetëshe dhe Njëshes",
        "question_sq": "Numri 86 mund të shkruhet si:",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "86 = 80 + 6 = 8 dhjetëshe dhe 6 njëshes! 🎯"
    })
    
    # Q6: Comparison with 2-digit numbers
    opts, ans = randomize_options(["74", "47"], "74")
    lesson["slides"].append({
        "id": "q6",
        "type": "question",
        "title_sq": "Pyetja 6: Krahasim",
        "question_sq": "Cili numër është më i madh: 74 apo 47?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "74 është më i madh se 47. Shqojmë dhjetëshet: 7 > 4 ✅"
    })
    
    # Q7: Pattern recognition (harder)
    opts, ans = randomize_options(["52", "42", "62", "50"], "52")
    lesson["slides"].append({
        "id": "q7",
        "type": "question",
        "title_sq": "Pyetja 7: Sekuencë",
        "question_sq": "Cili numër vjen pas: 72, 62, ___, 42?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "Numrat zbresin me nga 10-të! 72→62→52→42 ✨"
    })
    
    # Q8: Addition word problem
    opts, ans = randomize_options(["78", "68", "88", "58"], "78")
    lesson["slides"].append({
        "id": "q8",
        "type": "question",
        "title_sq": "Pyetja 8: Problemi",
        "question_sq": "Në klasë ka 43 fëmijë. Vijnë edhe 35 të tjerë. Sa fëmijë janë gjithsej?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "43 + 35 = 78 fëmijë gjithsej! 👫"
    })
    
    # Q9: Which number is smaller
    opts, ans = randomize_options(["39", "93"], "39")
    lesson["slides"].append({
        "id": "q9",
        "type": "question",
        "title_sq": "Pyetja 9: Krahasim",
        "question_sq": "Cili numër është më i vogël: 93 apo 39?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "39 është më i vogël se 93. Shqojmë dhjetëshet: 3 < 9 ✅"
    })
    
    # Q10: Even/Odd with bigger numbers
    opts, ans = randomize_options(["Tek", "Çift"], "Çift")
    lesson["slides"].append({
        "id": "q10",
        "type": "question",
        "title_sq": "Pyetja 10: Tek apo Çift?",
        "question_sq": "A është 68 numër tek apo çift?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "68 është çift sepse përfundon me 8 (numrat çift: 0, 2, 4, 6, 8) ✅"
    })
    
    # Teaching: Make 100
    lesson["slides"].append({
        "id": "teach_100",
        "type": "teaching",
        "title_sq": "Çifte për 100 🎯",
        "content_sq": "Kur mblidhim dy numra që japin 100, i quajmë 'çifte për 100'. Shembull: 60 + 40 = 100. Gjej edhe ti çifte të tjera! 💯"
    })
    
    # Q11: Make 100
    opts, ans = randomize_options(["35", "25", "45", "55"], "35")
    lesson["slides"].append({
        "id": "q11",
        "type": "question",
        "title_sq": "Pyetja 11: Çifte për 100",
        "question_sq": "Sa duhet të shtosh te 65 për të marrë 100?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "65 + 35 = 100. Duhet të shtojmë 35! 🎯"
    })
    
    # Q12: Subtraction word problem
    opts, ans = randomize_options(["26", "36", "16", "24"], "26")
    lesson["slides"].append({
        "id": "q12",
        "type": "question",
        "title_sq": "Pyetja 12: Problemi",
        "question_sq": "Lira ka 83 lule. Ajo i jep 57 nënës. Sa i mbeten?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "83 - 57 = 26 lule. Lirës i mbeten 26 lule! 🌹"
    })
    
    # Q13: Counting by 5s
    opts, ans = randomize_options(["60", "50", "70", "55"], "60")
    lesson["slides"].append({
        "id": "q13",
        "type": "question",
        "title_sq": "Pyetja 13: Numërimi me nga 5-të",
        "question_sq": "Cili numër vjen pas: 45, 50, 55, ___?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "Numrat rriten me nga 5-të! 45→50→55→60 ✨"
    })
    
    # Q14: Descending by 2s
    opts, ans = randomize_options(["46", "44", "42", "40"], "46")
    lesson["slides"].append({
        "id": "q14",
        "type": "question",
        "title_sq": "Pyetja 14: Numërimi me nga 2-të",
        "question_sq": "Cili numër vjen para: ___, 48, 50, 52?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "Numrat rriten me nga 2-të! 46→48→50→52 ✅"
    })
    
    # Q15: Complex addition
    opts, ans = randomize_options(["91", "81", "92", "71"], "91")
    lesson["slides"].append({
        "id": "q15",
        "type": "question",
        "title_sq": "Pyetja 15: Mbledhje (Sfidë)",
        "question_sq": "Sa bën 56 + 35?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "56 + 35 = 91. Mbledhim: 50+30=80 dhe 6+5=11, pastaj 80+11=91! 🏆"
    })
    
    # Q16: Complex subtraction
    opts, ans = randomize_options(["39", "29", "49", "31"], "39")
    lesson["slides"].append({
        "id": "q16",
        "type": "question",
        "title_sq": "Pyetja 16: Zbritje (Sfidë)",
        "question_sq": "Sa bën 74 - 35?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "74 - 35 = 39. Zbresim: 74-30=44, pastaj 44-5=39! 🌟"
    })
    
    # Q17: True/False
    lesson["slides"].append({
        "id": "q17",
        "type": "question",
        "title_sq": "Pyetja 17: E Vërtetë apo E Gabuar?",
        "question_sq": "A është e vërtetë që 89 është më i vogël se 98?",
        "question_type": "true_false",
        "correct_answer": True,
        "explanation_sq": "E vërtetë! 89 < 98. Shqojmë dhjetëshet: 8 < 9 ✅"
    })
    
    # Q18: Ordering (harder)
    lesson["slides"].append({
        "id": "q18",
        "type": "question",
        "title_sq": "Pyetja 18: Renditje",
        "question_sq": "Renditi nga i vogël te i madh: 78, 87, 71",
        "question_type": "multiple_choice",
        "options": ["71, 78, 87", "78, 87, 71", "87, 78, 71", "71, 87, 78"],
        "correct_answer": "71, 78, 87",
        "explanation_sq": "Renditja e saktë: 71 < 78 < 87 ✨"
    })
    
    # Q19: Tens place value
    opts, ans = randomize_options(["7", "4", "74", "70"], "7")
    lesson["slides"].append({
        "id": "q19",
        "type": "question",
        "title_sq": "Pyetja 19: Dhjetëshe",
        "question_sq": "Numri 74 ka sa dhjetëshe? (Shembull: 74 = 7 dhjetëshe + 4 njëshes)",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "74 = 7 dhjetëshe dhe 4 njëshes. Përgjigja: 7 dhjetëshe! 🎯"
    })
    
    # Q20: Word problem final
    opts, ans = randomize_options(["95", "85", "75", "105"], "95")
    lesson["slides"].append({
        "id": "q20",
        "type": "question",
        "title_sq": "Pyetja 20: Problemi Final 🏆",
        "question_sq": "Mësuesi ka 60 libra. Ai blen edhe 35 libra të tjerë. Sa libra ka tani?",
        "question_type": "multiple_choice",
        "options": opts,
        "correct_answer": ans,
        "explanation_sq": "60 + 35 = 95 libra. Mësuesi ka gjithsej 95 libra! 📚"
    })
    
    # Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! 🎉 Ia dale!",
        "content_sq": "Zgjidhe 20 pyetje të vështira! Punove me mbledhje, zbritje, dhjetëshe, probleme dhe shumë më tepër! Je kampion/e i/e vërtetë! 🏆🌟💪"
    })
    
    # Save
    await db.enhanced_lessons.insert_one(lesson)
    print(f"\n✅ Mësimi u krijua!")
    print(f"📊 ID: {lesson['id']}")
    print(f"📚 Titulli: {lesson['title_sq']}")
    print(f"🎯 Pyetje: {lesson['total_questions']}")
    print(f"⏱️  Kohë: {lesson['estimated_time']} min")
    print(f"💪 Vështirësi: {lesson['difficulty']}")
    print("\n" + "=" * 70)


async def main():
    try:
        await create_harder_lesson()
        print("\n🎉 Mësimi më i vështirë u krijua me sukses!")
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
