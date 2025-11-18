"""
Generate ALL Grade 2 Math Lessons from Albanian Textbook
Based on the book chapters analysis
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from enhanced_lesson_models import EnhancedLesson, TeachingSlide, QuestionSlide, GameSlide, InteractiveElement
from datetime import datetime, timezone

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Kreu 2: Rregullsitë numerike dhe vetitë e numrave

LESSONS_GRADE_2 = [
    # ========== 2A: Numra tek dhe numra çift ==========
    {
        "lesson_id": "math_2a_odd_even",
        "subject_id": "math",
        "grade": 2,
        "chapter_number": "2A",
        "title_sq": "Numra Tek dhe Numra Çift",
        "title_en": "Odd and Even Numbers",
        "subtitle_sq": "Mësojmë të dallojmë numrat tek nga çift",
        "subtitle_en": "Learning to distinguish odd from even numbers",
        "objectives_sq": [
            "Të kuptojë konceptin e numrave tek dhe çift",
            "Të identifikojë numrat tek dhe çift deri në 20",
            "Të zbatojë rregullat në situata të ndryshme"
        ],
        "objectives_en": ["Understand odd/even concept", "Identify odd/even to 20", "Apply rules"],
        "teaching_slides": [
            {
                "slide_number": 1,
                "title_sq": "Çfarë janë Numrat Çift?",
                "title_en": "What are Even Numbers?",
                "content_sq": "Numrat çift janë numrat që mund të ndahen në dy grupe të barabarta. Për shembull, 4 = 2 + 2.",
                "content_en": "Even numbers can be divided into two equal groups.",
                "visual_type": "diagram",
                "visual_data": {"type": "pairs", "examples": [2, 4, 6, 8, 10]},
                "steps": [
                    {"step_sq": "Merre numrin (si 6)", "step_en": "Take a number (like 6)"},
                    {"step_sq": "Ndaje në dy grupe të barabarta", "step_en": "Divide into two equal groups"},
                    {"step_sq": "Nëse ndahet saktë, është çift!", "step_en": "If it divides evenly, it's even!"}
                ],
                "examples": [{"problem": "6 mund të ndahet si 3 + 3", "visual": "dots"}]
            },
            {
                "slide_number": 2,
                "title_sq": "Çfarë janë Numrat Tek?",
                "title_en": "What are Odd Numbers?",
                "content_sq": "Numrat tek janë numrat që NUK mund të ndahen në dy grupe të barabarta. Mbetet gjithmonë 1.",
                "content_en": "Odd numbers cannot be divided into two equal groups.",
                "visual_type": "diagram",
                "visual_data": {"type": "unequal_pairs", "examples": [1, 3, 5, 7, 9]},
                "steps": [
                    {"step_sq": "Merre numrin (si 7)", "step_en": "Take a number (like 7)"},
                    {"step_sq": "Përpiqu ta ndash në dy grupe të barabarta", "step_en": "Try to divide equally"},
                    {"step_sq": "Nëse mbetet 1, është tek!", "step_en": "If 1 remains, it's odd!"}
                ]
            }
        ],
        "practice_slides": [
            {
                "slide_number": 3,
                "question_type": "multiple_choice",
                "question_sq": "Cili numër është ÇIFT?",
                "question_en": "Which number is EVEN?",
                "options": [
                    {"id": "A", "text": "7"},
                    {"id": "B", "text": "8"},
                    {"id": "C", "text": "9"}
                ],
                "correct_answer": "B",
                "feedback_correct_sq": "Shumë mirë! 8 është çift sepse 8 = 4 + 4 ✅",
                "feedback_incorrect_sq": "Jo saktë. Provo përsëri!",
                "explanation_sq": "8 mund të ndahet në dy grupe të barabarta: 4 + 4",
                "hints": ["A mund të ndahet në dy grupe të barabarta?"],
                "points": 10
            },
            {
                "slide_number": 4,
                "question_type": "drag_drop",
                "question_sq": "Vendos numrat në kutinë e duhur: TEK ose ÇIFT",
                "question_en": "Place numbers in correct box: ODD or EVEN",
                "interactive_element": {
                    "element_type": "drag_drop",
                    "draggable_items": [
                        {"id": "n1", "content": "2", "position": "bank"},
                        {"id": "n2", "content": "5", "position": "bank"},
                        {"id": "n3", "content": "8", "position": "bank"},
                        {"id": "n4", "content": "11", "position": "bank"}
                    ],
                    "drop_zones": [
                        {"id": "even", "label": "ÇIFT", "accepts": ["n1", "n3"]},
                        {"id": "odd", "label": "TEK", "accepts": ["n2", "n4"]}
                    ]
                },
                "correct_answer": "{\"even\": [\"n1\", \"n3\"], \"odd\": [\"n2\", \"n4\"]}",
                "feedback_correct_sq": "Perfekt! I ke vendosur të gjithë saktë! 🎉",
                "points": 20
            }
        ],
        "game_slides": [
            {
                "slide_number": 5,
                "game_type": "beat_clock",
                "title_sq": "Mund Kohën - Tek apo Çift?",
                "title_en": "Beat the Clock - Odd or Even?",
                "instructions_sq": "Sa shpejt mund t'i identifikosh?",
                "instructions_en": "How fast can you identify them?",
                "theme": "space",
                "challenges": [
                    {"slide_number": 51, "question_type": "multiple_choice", "question_sq": "4 është:", "question_en": "4 is:", "options": [{"id": "A", "text": "Tek"}, {"id": "B", "text": "Çift"}], "correct_answer": "B", "points": 5},
                    {"slide_number": 52, "question_type": "multiple_choice", "question_sq": "7 është:", "question_en": "7 is:", "options": [{"id": "A", "text": "Tek"}, {"id": "B", "text": "Çift"}], "correct_answer": "A", "points": 5},
                    {"slide_number": 53, "question_type": "multiple_choice", "question_sq": "12 është:", "question_en": "12 is:", "options": [{"id": "A", "text": "Tek"}, {"id": "B", "text": "Çift"}], "correct_answer": "B", "points": 5}
                ],
                "is_timed": True,
                "total_time": 45,
                "completion_reward": 40
            }
        ],
        "total_slides": 5,
        "total_questions": 2,
        "total_games": 1,
        "difficulty": "easy",
        "estimated_time": 15,
        "color_theme": "orange",
        "tags": ["odd_even", "place_value", "grade_2"],
        "order": 1
    },
    
    # ========== 2C: Renditim dhe numrat ndërmjet ==========
    {
        "lesson_id": "math_2c_ordering_between",
        "subject_id": "math",
        "grade": 2,
        "chapter_number": "2C",
        "title_sq": "Renditim dhe Numrat Ndërmjet",
        "title_en": "Ordering and Numbers Between",
        "subtitle_sq": "Mësojmë të renditim numrat dhe të gjejmë numrat ndërmjet",
        "subtitle_en": "Learning to order numbers and find numbers between",
        "objectives_sq": [
            "Të renditë numrat nga më i vogël te më i madh",
            "Të gjejë numrat që janë ndërmjet dy numrave",
            "Të kuptojë konceptin e vargut numerik"
        ],
        "objectives_en": ["Order numbers ascending", "Find numbers between", "Understand number line"],
        "teaching_slides": [
            {
                "slide_number": 1,
                "title_sq": "Vargu Numerik",
                "title_en": "Number Line",
                "content_sq": "Numrat janë si një varg që shkon nga e majta në të djathtë. Sa më djathtas, aq më i madh!",
                "content_en": "Numbers are like a line from left to right.",
                "visual_type": "number_line",
                "visual_data": {"start": 0, "end": 20, "highlight": [5, 10, 15]},
                "steps": [
                    {"step_sq": "Shiko vargun e numrave", "step_en": "Look at the number line"},
                    {"step_sq": "Numrat në të majtë janë më të vegjël", "step_en": "Left numbers are smaller"},
                    {"step_sq": "Numrat në të djathtë janë më të mëdhenj", "step_en": "Right numbers are bigger"}
                ]
            }
        ],
        "practice_slides": [
            {
                "slide_number": 2,
                "question_type": "fill_blank",
                "question_sq": "Cili numër vjen ndërmjet 7 dhe 9?",
                "question_en": "Which number comes between 7 and 9?",
                "blanks": [{"id": "b1", "answer": "8"}],
                "correct_answer": "8",
                "feedback_correct_sq": "Saktë! 8 është ndërmjet 7 dhe 9! ✅",
                "hints": ["Numëro: 7, ?, 9"],
                "points": 10
            }
        ],
        "game_slides": [],
        "total_slides": 2,
        "total_questions": 1,
        "total_games": 0,
        "difficulty": "easy",
        "estimated_time": 12,
        "color_theme": "teal",
        "tags": ["ordering", "number_line", "grade_2"],
        "order": 3
    },
    
    # ========== 2D: Më i vogël se, më i madh se ==========
    {
        "lesson_id": "math_2d_greater_less",
        "subject_id": "math",
        "grade": 2,
        "chapter_number": "2D",
        "title_sq": "Më i Vogël Se, Më i Madh Se",
        "title_en": "Less Than, Greater Than",
        "subtitle_sq": "Krahasojmë numrat me simbolet < dhe >",
        "subtitle_en": "Comparing numbers with < and > symbols",
        "objectives_sq": [
            "Të përdorë simbolet < dhe > saktë",
            "Të krahasojë dy numra",
            "Të kuptojë se si funksionon krahaso"
        ],
        "objectives_en": ["Use < and > symbols", "Compare two numbers", "Understand comparison"],
        "teaching_slides": [
            {
                "slide_number": 1,
                "title_sq": "Simboli < (më i vogël se)",
                "title_en": "The < (less than) symbol",
                "content_sq": "Simboli < tregon se numri në të majtë është më i vogël. Për shembull: 3 < 5",
                "content_en": "The < symbol shows left number is smaller.",
                "visual_type": "comparison",
                "visual_data": {"example": "3 < 5", "visual": "alligator_mouth"},
                "steps": [
                    {"step_sq": "Goja e madhe hap nga numri më i madh", "step_en": "Big mouth opens to bigger number"},
                    {"step_sq": "3 < 5 (3 është më i vogël se 5)", "step_en": "3 < 5 (3 is less than 5)"}
                ]
            }
        ],
        "practice_slides": [
            {
                "slide_number": 2,
                "question_type": "multiple_choice",
                "question_sq": "Plotëso: 7 ___ 9",
                "question_en": "Complete: 7 ___ 9",
                "options": [
                    {"id": "A", "text": "<"},
                    {"id": "B", "text": ">"},
                    {"id": "C", "text": "="}
                ],
                "correct_answer": "A",
                "feedback_correct_sq": "Saktë! 7 < 9 ✅",
                "explanation_sq": "7 është më i vogël se 9, prandaj përdorim <",
                "points": 10
            }
        ],
        "game_slides": [],
        "total_slides": 2,
        "total_questions": 1,
        "total_games": 0,
        "difficulty": "easy",
        "estimated_time": 12,
        "color_theme": "purple",
        "tags": ["comparison", "symbols", "grade_2"],
        "order": 4
    },
    
    # ========== 3A: Mbledhja dhe Zbritja deri në 20 ==========
    {
        "lesson_id": "math_3a_add_subtract_20",
        "subject_id": "math",
        "grade": 2,
        "chapter_number": "3A",
        "title_sq": "Mbledhja dhe Zbritja deri në 20",
        "title_en": "Addition and Subtraction to 20",
        "subtitle_sq": "Mësojmë të mbledhim dhe zbresim numra deri në 20",
        "subtitle_en": "Learning to add and subtract numbers to 20",
        "objectives_sq": [
            "Të mbledhë numra deri në 20",
            "Të zbresë numra deri në 20",
            "Të përdorë strategji të ndryshme"
        ],
        "objectives_en": ["Add to 20", "Subtract to 20", "Use strategies"],
        "teaching_slides": [
            {
                "slide_number": 1,
                "title_sq": "Mbledhja me Kërcim në 10",
                "title_en": "Addition by Jumping to 10",
                "content_sq": "Kur mbledh, mund të kërcesh në 10 fillimisht për ta bërë më të lehtë. Për shembull: 8 + 5 = 8 + 2 + 3 = 10 + 3 = 13",
                "content_en": "Jump to 10 first to make addition easier.",
                "visual_type": "number_line",
                "visual_data": {"start": 8, "jump1": 2, "jump2": 3},
                "steps": [
                    {"step_sq": "Fillo nga 8", "step_en": "Start at 8"},
                    {"step_sq": "Shto 2 për të arritur në 10", "step_en": "Add 2 to reach 10"},
                    {"step_sq": "Shto 3 më shumë = 13", "step_en": "Add 3 more = 13"}
                ]
            }
        ],
        "practice_slides": [
            {
                "slide_number": 2,
                "question_type": "multiple_choice",
                "question_sq": "Sa është 9 + 6?",
                "question_en": "What is 9 + 6?",
                "options": [
                    {"id": "A", "text": "14"},
                    {"id": "B", "text": "15"},
                    {"id": "C", "text": "16"}
                ],
                "correct_answer": "B",
                "feedback_correct_sq": "Saktë! 9 + 6 = 15 ✅",
                "explanation_sq": "9 + 1 = 10, pastaj 10 + 5 = 15",
                "hints": ["Përpiqu të arrish në 10 fillimisht"],
                "points": 10
            }
        ],
        "game_slides": [],
        "total_slides": 2,
        "total_questions": 1,
        "total_games": 0,
        "difficulty": "medium",
        "estimated_time": 18,
        "color_theme": "teal",
        "tags": ["addition", "subtraction", "grade_2"],
        "order": 5
    },
    
    # ========== 4A: Njësitë e matjes ==========
    {
        "lesson_id": "math_4a_measurement",
        "subject_id": "math",
        "grade": 2,
        "chapter_number": "4A",
        "title_sq": "Njësitë e Matjes - Gjatësia",
        "title_en": "Units of Measurement - Length",
        "subtitle_sq": "Mësojmë për cm, m dhe si të matim",
        "subtitle_en": "Learning about cm, m and how to measure",
        "objectives_sq": [
            "Të njihet me njësitë cm dhe m",
            "Të matë objekte me vizore",
            "Të krahasojë gjatësi të ndryshme"
        ],
        "objectives_en": ["Know cm and m units", "Measure with ruler", "Compare lengths"],
        "teaching_slides": [
            {
                "slide_number": 1,
                "title_sq": "Centimetri (cm)",
                "title_en": "Centimeter (cm)",
                "content_sq": "Centimetri është njësi e vogël matjeje. Përdoret për objekte të vogla si lapsa.",
                "content_en": "Centimeter is a small unit of measurement.",
                "visual_type": "ruler",
                "visual_data": {"object": "pencil", "length": 15},
                "steps": [
                    {"step_sq": "Vendose objektin në fillim të vizores", "step_en": "Place object at ruler start"},
                    {"step_sq": "Shiko ku mbaron objekti", "step_en": "See where object ends"},
                    {"step_sq": "Lexo numrin në cm", "step_en": "Read the number in cm"}
                ]
            }
        ],
        "practice_slides": [
            {
                "slide_number": 2,
                "question_type": "multiple_choice",
                "question_sq": "Sa cm është i gjatë një laps zakonisht?",
                "question_en": "How many cm is a pencil usually?",
                "options": [
                    {"id": "A", "text": "5 cm"},
                    {"id": "B", "text": "15 cm"},
                    {"id": "C", "text": "50 cm"}
                ],
                "correct_answer": "B",
                "feedback_correct_sq": "Saktë! Një laps është rreth 15 cm ✅",
                "points": 10
            }
        ],
        "game_slides": [],
        "total_slides": 2,
        "total_questions": 1,
        "total_games": 0,
        "difficulty": "medium",
        "estimated_time": 15,
        "color_theme": "orange",
        "tags": ["measurement", "length", "grade_2"],
        "order": 6
    }
]


async def insert_all_lessons():
    """Insert all Grade 2 lessons"""
    print("🚀 Starting Grade 2 Math Lessons Generation...")
    print("=" * 60)
    
    inserted_count = 0
    
    for lesson_data in LESSONS_GRADE_2:
        # Check if lesson already exists
        existing = await db.enhanced_lessons.find_one({"lesson_id": lesson_data["lesson_id"]})
        
        if not existing:
            lesson = EnhancedLesson(**lesson_data)
            lesson_dict = lesson.model_dump()
            
            await db.enhanced_lessons.insert_one(lesson_dict)
            inserted_count += 1
            
            print(f"✅ Created: {lesson.title_sq} ({lesson.chapter_number})")
            print(f"   - Teaching slides: {len(lesson.teaching_slides)}")
            print(f"   - Practice slides: {len(lesson.practice_slides)}")
            print(f"   - Game slides: {len(lesson.game_slides)}")
            print()
        else:
            print(f"⏭️  Skipped: {lesson_data['title_sq']} (already exists)")
    
    print("=" * 60)
    print(f"✅ Generation complete! {inserted_count} new lessons added.")
    
    total_lessons = await db.enhanced_lessons.count_documents({"grade": 2})
    print(f"📊 Total Grade 2 lessons: {total_lessons}")


async def main():
    try:
        await insert_all_lessons()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
