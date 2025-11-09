"""
Populate Demo Lessons for Grade 2 Math (Klasa 2 Matematikë)
Based on Albanian curriculum textbook
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os

# Lesson 1: 2B Dyfishat (Doubles)
LESSON_2B_DOUBLES = {
    "lesson_id": "math_2b_doubles",
    "subject_id": "math",
    "grade": 2,
    "chapter_number": "2B",
    "title_sq": "Dyfishat",
    "title_en": "Doubles",
    "objectives_sq": [
        "Të njohë numrat çiftë nga 1 deri në 20",
        "Të përdorë dominos për të kuptuar dyfishat",
        "Të njohë sekuencat me numra çiftë"
    ],
    "objectives_en": [
        "Recognize even numbers from 1 to 20",
        "Use dominoes to understand doubles",
        "Recognize sequences with even numbers"
    ],
    "slides": [
        {
            "slide_number": 1,
            "slide_type": "teaching",
            "title_sq": "Çfarë janë dyfishat?",
            "title_en": "What are doubles?",
            "content_sq": "Dyfishat janë numra që marrim kur mbledhim një numër me veten e tij. Për shembull: 1 + 1 = 2, 2 + 2 = 4, 3 + 3 = 6",
            "content_en": "Doubles are numbers we get when we add a number to itself. For example: 1 + 1 = 2, 2 + 2 = 4, 3 + 3 = 6",
            "image_url": "/images/lessons/dominoes.png"
        },
        {
            "slide_number": 2,
            "slide_type": "example",
            "title_sq": "Shembull me dominos",
            "title_en": "Example with dominoes",
            "content_sq": "Një domino ka dy anë. Nëse secila anë ka 3 pika, sa pika ka gjithsej? 3 + 3 = 6",
            "content_en": "A domino has two sides. If each side has 3 dots, how many dots in total? 3 + 3 = 6",
            "image_url": "/images/lessons/domino_3_3.png"
        },
        {
            "slide_number": 3,
            "slide_type": "question",
            "question_type": "fill_blank",
            "question_sq": "Plotëso: 4 + 4 = __",
            "question_en": "Fill in: 4 + 4 = __",
            "content_sq": "Mendoni: Sa është dyfishi i 4?",
            "content_en": "Think: What is double 4?",
            "correct_answer": "8",
            "explanation_sq": "Dyfishi i 4 është 8. Sepse 4 + 4 = 8",
            "explanation_en": "Double 4 is 8. Because 4 + 4 = 8"
        },
        {
            "slide_number": 4,
            "slide_type": "question",
            "question_type": "multiple_choice",
            "question_sq": "Cili është dyfishi i 5?",
            "question_en": "What is double 5?",
            "content_sq": "Zgjidhni përgjigjen e saktë:",
            "content_en": "Choose the correct answer:",
            "options": ["8", "10", "12", "15"],
            "correct_answer": "10",
            "explanation_sq": "Dyfishi i 5 është 10, sepse 5 + 5 = 10",
            "explanation_en": "Double 5 is 10, because 5 + 5 = 10"
        },
        {
            "slide_number": 5,
            "slide_type": "practice",
            "title_sq": "Praktikë: Gjej dyfishat",
            "title_en": "Practice: Find the doubles",
            "content_sq": "Plotësoni këto dyfisha:",
            "content_en": "Complete these doubles:",
            "question_type": "fill_blank",
            "question_sq": "2 + 2 = __",
            "correct_answer": "4"
        },
        {
            "slide_number": 6,
            "slide_type": "practice",
            "question_type": "fill_blank",
            "question_sq": "7 + 7 = __",
            "question_en": "7 + 7 = __",
            "content_sq": "",
            "content_en": "",
            "correct_answer": "14",
            "explanation_sq": "7 + 7 = 14",
            "explanation_en": "7 + 7 = 14"
        },
        {
            "slide_number": 7,
            "slide_type": "practice",
            "question_type": "sequence",
            "content_sq": "Plotëso sekuencën e dyfishave:",
            "content_en": "Complete the doubles sequence:",
            "question_sq": "2, 4, 6, __, 10, __",
            "correct_answer": "8, 12",
            "explanation_sq": "Numrat çiftë: 2, 4, 6, 8, 10, 12",
            "explanation_en": "Even numbers: 2, 4, 6, 8, 10, 12"
        },
        {
            "slide_number": 8,
            "slide_type": "question",
            "question_type": "multiple_choice",
            "question_sq": "Cili nga këta numra NUK është dyfishim?",
            "question_en": "Which of these numbers is NOT a double?",
            "content_sq": "",
            "content_en": "",
            "options": ["4", "7", "10", "12"],
            "correct_answer": "7",
            "explanation_sq": "7 nuk është dyfishim sepse nuk mund ta marrim duke mbledhur një numër me veten",
            "explanation_en": "7 is not a double because we cannot get it by adding a number to itself"
        }
    ],
    "total_questions": 5,
    "difficulty": "easy",
    "estimated_time": 20,
    "requires_calculator": False,
    "order": 1
}

# Lesson 2: 2C Renditim (Ordering)
LESSON_2C_ORDERING = {
    "lesson_id": "math_2c_ordering",
    "subject_id": "math",
    "grade": 2,
    "chapter_number": "2C",
    "title_sq": "Renditim dhe numrat ndërmjet",
    "title_en": "Ordering and numbers between",
    "objectives_sq": [
        "Të renditë numrat nga i vogël te i madh",
        "Të gjejë numrat që mungojnë në sekuencë",
        "Të përdorë konceptin 'ndërmjet'"
    ],
    "objectives_en": [
        "Order numbers from smallest to largest",
        "Find missing numbers in sequence",
        "Use the concept of 'between'"
    ],
    "slides": [
        {
            "slide_number": 1,
            "slide_type": "teaching",
            "title_sq": "Renditimi i numrave",
            "title_en": "Ordering numbers",
            "content_sq": "Numrat mund të renditen nga i vogël te i madh ose nga i madh te i vogël. Për shembull: 3, 5, 7, 9 janë nga i vogël te i madh.",
            "content_en": "Numbers can be ordered from smallest to largest or largest to smallest. For example: 3, 5, 7, 9 are from smallest to largest.",
            "image_url": "/images/lessons/number_line.png"
        },
        {
            "slide_number": 2,
            "slide_type": "example",
            "content_sq": "Shih këtë sekuencë: 10, 15, 20, __. Numri tjetër është 25",
            "content_en": "Look at this sequence: 10, 15, 20, __. The next number is 25",
            "image_url": "/images/lessons/sequence_5s.png"
        },
        {
            "slide_number": 3,
            "slide_type": "question",
            "question_type": "fill_blank",
            "question_sq": "Plotëso: 12, 13, 14, __, 16",
            "question_en": "Fill in: 12, 13, 14, __, 16",
            "content_sq": "Numri që mungon është:",
            "content_en": "The missing number is:",
            "correct_answer": "15",
            "explanation_sq": "Pas 14 vjen 15, pastaj 16",
            "explanation_en": "After 14 comes 15, then 16"
        },
        {
            "slide_number": 4,
            "slide_type": "question",
            "question_type": "multiple_choice",
            "question_sq": "Cili numër është ndërmjet 17 dhe 19?",
            "question_en": "Which number is between 17 and 19?",
            "content_sq": "",
            "content_en": "",
            "options": ["16", "18", "20", "21"],
            "correct_answer": "18",
            "explanation_sq": "18 është ndërmjet 17 dhe 19",
            "explanation_en": "18 is between 17 and 19"
        },
        {
            "slide_number": 5,
            "slide_type": "practice",
            "question_type": "sequence",
            "question_sq": "Plotëso: 20, 25, 30, __, 40",
            "content_sq": "Kjo sekuencë rritet me 5",
            "content_en": "This sequence increases by 5",
            "correct_answer": "35",
            "explanation_sq": "30 + 5 = 35",
            "explanation_en": "30 + 5 = 35"
        },
        {
            "slide_number": 6,
            "slide_type": "practice",
            "question_type": "fill_blank",
            "question_sq": "Renditi nga i vogël te i madh: 18, 12, 15",
            "question_en": "Order from smallest to largest: 18, 12, 15",
            "correct_answer": "12, 15, 18",
            "explanation_sq": "12 < 15 < 18",
            "explanation_en": "12 < 15 < 18"
        }
    ],
    "total_questions": 4,
    "difficulty": "easy",
    "estimated_time": 18,
    "requires_calculator": False,
    "order": 2
}

# Lesson 3: 2D Më i vogël se, më i madh se (Greater/Less than)
LESSON_2D_COMPARISON = {
    "lesson_id": "math_2d_comparison",
    "subject_id": "math",
    "grade": 2,
    "chapter_number": "2D",
    "title_sq": "Më i vogël se, më i madh se",
    "title_en": "Less than, Greater than",
    "objectives_sq": [
        "Të përdorë simbolet < dhe >",
        "Të krahasojë numra 2-shifrorë",
        "Të identifikojë numrin më të madh dhe më të vogël"
    ],
    "objectives_en": [
        "Use symbols < and >",
        "Compare 2-digit numbers",
        "Identify largest and smallest numbers"
    ],
    "slides": [
        {
            "slide_number": 1,
            "slide_type": "teaching",
            "title_sq": "Simbolet e krahasimit",
            "title_en": "Comparison symbols",
            "content_sq": "< do të thotë 'më i vogël se'. > do të thotë 'më i madh se'. Për shembull: 5 < 8 (5 është më i vogël se 8)",
            "content_en": "< means 'less than'. > means 'greater than'. For example: 5 < 8 (5 is less than 8)",
            "image_url": "/images/lessons/comparison_symbols.png"
        },
        {
            "slide_number": 2,
            "slide_type": "example",
            "content_sq": "Krahaso: 12 __ 18. Përgjigja: 12 < 18 (12 është më i vogël se 18)",
            "content_en": "Compare: 12 __ 18. Answer: 12 < 18 (12 is less than 18)"
        },
        {
            "slide_number": 3,
            "slide_type": "question",
            "question_type": "multiple_choice",
            "question_sq": "Plotëso: 15 __ 10",
            "question_en": "Fill in: 15 __ 10",
            "content_sq": "Cili simbol duhet vendosur?",
            "content_en": "Which symbol should be placed?",
            "options": ["<", ">", "="],
            "correct_answer": ">",
            "explanation_sq": "15 > 10 sepse 15 është më i madh se 10",
            "explanation_en": "15 > 10 because 15 is greater than 10"
        },
        {
            "slide_number": 4,
            "slide_type": "question",
            "question_type": "multiple_choice",
            "question_sq": "Cili është numri më i vogël: 23, 19, 27?",
            "question_en": "Which is the smallest number: 23, 19, 27?",
            "options": ["23", "19", "27"],
            "content_sq": "",
            "content_en": "",
            "correct_answer": "19",
            "explanation_sq": "19 është më i vogël se 23 dhe 27",
            "explanation_en": "19 is smaller than 23 and 27"
        },
        {
            "slide_number": 5,
            "slide_type": "practice",
            "question_type": "fill_blank",
            "question_sq": "Plotëso: 14 __ 20",
            "content_sq": "Vendos <, > ose =",
            "content_en": "Place <, > or =",
            "correct_answer": "<",
            "explanation_sq": "14 < 20",
            "explanation_en": "14 < 20"
        },
        {
            "slide_number": 6,
            "slide_type": "practice",
            "question_type": "fill_blank",
            "question_sq": "Plotëso: 25 __ 18",
            "correct_answer": ">",
            "content_sq": "",
            "content_en": "",
            "explanation_sq": "25 > 18",
            "explanation_en": "25 > 18"
        }
    ],
    "total_questions": 4,
    "difficulty": "easy",
    "estimated_time": 15,
    "requires_calculator": False,
    "order": 3
}

ALL_DEMO_LESSONS = [
    LESSON_2B_DOUBLES,
    LESSON_2C_ORDERING,
    LESSON_2D_COMPARISON
]

async def populate_demo_lessons():
    """Populate demo lessons for Grade 2 Math"""
    mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
    db_name = os.environ.get('DB_NAME', 'albot_edu')
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    print(f"📦 Using database: {db_name}")
    print(f"📚 Populating Demo Lessons for Grade 2 Math...")
    
    # Clear existing demo lessons
    result = await db.lessons.delete_many({"grade": 2, "subject_id": "math"})
    print(f"   🗑️  Cleared {result.deleted_count} old Grade 2 math lessons")
    
    # Insert all lessons
    if ALL_DEMO_LESSONS:
        # Add IDs to each lesson
        for lesson in ALL_DEMO_LESSONS:
            lesson['id'] = lesson['lesson_id']
        
        await db.lessons.insert_many(ALL_DEMO_LESSONS)
        print(f"\n🎉 SUCCESS! {len(ALL_DEMO_LESSONS)} demo lessons created!")
        
        for lesson in ALL_DEMO_LESSONS:
            print(f"   ✅ {lesson['chapter_number']}: {lesson['title_sq']} ({lesson['total_questions']} pyetje, {lesson['estimated_time']} min)")
    
    print("\n✅ Demo lessons populated! 📖")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(populate_demo_lessons())
