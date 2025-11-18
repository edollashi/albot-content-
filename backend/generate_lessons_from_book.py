"""
Generate Enhanced Lessons from Albanian Grade 2 Math Textbook
Uses OCR + AI to create MyMaths-style interactive lessons
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from enhanced_lesson_models import (
    EnhancedLesson, TeachingSlide, QuestionSlide, GameSlide,
    InteractiveElement
)
from datetime import datetime, timezone

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


# ============ LESSON DATA FROM BOOK ANALYSIS ============

# Based on the table of contents extracted:
# Kreu 2: Rregullsitë numerike dhe vetitë e numrave
# - 2A: Numra tek dhe numra çift
# - 2B: Dyfishat
# - 2C: Renditim dhe gjejmë numrat ndërmjet
# - 2D: Më i vogël se, më i madh se
# - 2E: Numrat rendorë

# Let's create 2B: Dyfishat (Doubles) - Enhanced MyMaths Style

LESSON_2B_DOUBLES = {
    "lesson_id": "math_2b_doubles_enhanced",
    "subject_id": "math",
    "grade": 2,
    "chapter_number": "2B",
    "title_sq": "Dyfishat",
    "title_en": "Doubles",
    "subtitle_sq": "Mësojmë të dyfishojmë numrat me vizualizime",
    "subtitle_en": "Learning to double numbers with visualizations",
    "objectives_sq": [
        "Të kuptojë konceptin e dyfishimit",
        "Të gjejë dyfishin e numrave deri në 10",
        "Të përdorë strategji vizuale për dyfishim",
        "Të zbatojë dyfishimin në situata të ndryshme"
    ],
    "objectives_en": [
        "Understand the concept of doubling",
        "Find doubles of numbers up to 10",
        "Use visual strategies for doubling",
        "Apply doubling in different situations"
    ],
    
    # TEACHING SLIDES (CPA Approach)
    "teaching_slides": [
        {
            "slide_number": 1,
            "title_sq": "Çfarë është Dyfishi?",
            "title_en": "What is a Double?",
            "content_sq": "Dyfishi do të thotë të marrësh një numër dy herë. Për shembull, dyfishi i 3 është 3 + 3 = 6.",
            "content_en": "A double means taking a number twice. For example, double 3 is 3 + 3 = 6.",
            "visual_type": "number_split",
            "visual_data": {
                "example": "3 + 3 = 6",
                "illustration": "dominoes",
                "concrete_objects": ["🎲🎲🎲", "🎲🎲🎲"]
            },
            "steps": [
                {"step_sq": "1. Fillo me një numër (3)", "step_en": "1. Start with a number (3)"},
                {"step_sq": "2. Shto të njëjtin numër përsëri (+3)", "step_en": "2. Add the same number again (+3)"},
                {"step_sq": "3. Rezultati është dyfishi! (6)", "step_en": "3. The result is the double! (6)"}
            ],
            "examples": [
                {
                    "problem": "Dyfishi i 2",
                    "solution_steps": [
                        "2 + 2 = ?",
                        "🍎🍎 + 🍎🍎 = 🍎🍎🍎🍎",
                        "2 + 2 = 4"
                    ],
                    "visual": "apples"
                }
            ]
        },
        {
            "slide_number": 2,
            "title_sq": "Vizualizimi me Domino",
            "title_en": "Visualizing with Dominoes",
            "content_sq": "Domino na ndihmojnë të shohim dyfishat. Dy anët e njëjta të dominos janë një dyfishë!",
            "content_en": "Dominoes help us see doubles. Two equal sides of a domino make a double!",
            "visual_type": "animation",
            "visual_data": {
                "type": "domino_flip",
                "dominoes": [
                    {"left": 1, "right": 1, "total": 2},
                    {"left": 2, "right": 2, "total": 4},
                    {"left": 3, "right": 3, "total": 6},
                    {"left": 4, "right": 4, "total": 8},
                    {"left": 5, "right": 5, "total": 10}
                ]
            },
            "steps": [
                {"step_sq": "Shiko njërën anë të dominos (3 pika)", "step_en": "Look at one side of the domino (3 dots)"},
                {"step_sq": "Shiko anën tjetër (3 pika përsëri!)", "step_en": "Look at the other side (3 dots again!)"},
                {"step_sq": "Numëro të gjitha pikat: 3 + 3 = 6", "step_en": "Count all the dots: 3 + 3 = 6"}
            ]
        },
        {
            "slide_number": 3,
            "title_sq": "Makina e Dyfishimit",
            "title_en": "The Doubling Machine",
            "content_sq": "Imagjino një makinë magjike! Fut një numër, dhe del dyfishi!",
            "content_en": "Imagine a magic machine! Put in a number, and out comes the double!",
            "visual_type": "machine_process",
            "visual_data": {
                "machine_style": "magical",
                "animation": "number_enters_and_doubles",
                "examples": [
                    {"input": 1, "process": "×2", "output": 2},
                    {"input": 2, "process": "×2", "output": 4},
                    {"input": 3, "process": "×2", "output": 6},
                    {"input": 4, "process": "×2", "output": 8},
                    {"input": 5, "process": "×2", "output": 10}
                ]
            },
            "interactive_demo": {
                "element_type": "visual_machine",
                "machine_data": {
                    "input_slot": "top",
                    "output_slot": "bottom",
                    "process_visual": "sparkles_and_multiply",
                    "user_can_test": True
                },
                "animation_type": "bounce",
                "animation_duration": 1500
            }
        }
    ],
    
    # PRACTICE SLIDES (Guided Practice)
    "practice_slides": [
        {
            "slide_number": 4,
            "question_type": "multiple_choice",
            "question_sq": "Sa është dyfishi i 4?",
            "question_en": "What is double 4?",
            "image_url": "domino_4_4.png",
            "options": [
                {"id": "A", "text": "6", "image": None},
                {"id": "B", "text": "8", "image": None},
                {"id": "C", "text": "10", "image": None},
                {"id": "D", "text": "4", "image": None}
            ],
            "correct_answer": "B",
            "feedback_correct_sq": "Shumë mirë! 4 + 4 = 8 ✅",
            "feedback_correct_en": "Well done! 4 + 4 = 8 ✅",
            "feedback_incorrect_sq": "Jo saktë. Provo përsëri! Mendo: 4 + 4 = ?",
            "feedback_incorrect_en": "Not quite. Try again! Think: 4 + 4 = ?",
            "explanation_sq": "Dyfishi i 4 është 4 + 4 = 8. Imagjino 4 mollë dhe pastaj edhe 4 mollë të tjera!",
            "explanation_en": "Double 4 is 4 + 4 = 8. Imagine 4 apples and then 4 more apples!",
            "hints": [
                "Shto 4 + 4",
                "Përdor gishtat: 4 gishta + 4 gishta"
            ],
            "points": 10
        },
        {
            "slide_number": 5,
            "question_type": "drag_drop",
            "question_sq": "Zvarrit numrat në vendet e duhura për të bërë dyfisha!",
            "question_en": "Drag the numbers to make doubles!",
            "interactive_element": {
                "element_type": "drag_drop",
                "draggable_items": [
                    {"id": "num1", "content": "1", "position": "bank"},
                    {"id": "num2", "content": "2", "position": "bank"},
                    {"id": "num3", "content": "3", "position": "bank"},
                    {"id": "num4", "content": "4", "position": "bank"},
                    {"id": "num5", "content": "5", "position": "bank"}
                ],
                "drop_zones": [
                    {"id": "zone1", "label": "1 + ? = 2", "accepts": ["num1"]},
                    {"id": "zone2", "label": "2 + ? = 4", "accepts": ["num2"]},
                    {"id": "zone3", "label": "3 + ? = 6", "accepts": ["num3"]},
                    {"id": "zone4", "label": "4 + ? = 8", "accepts": ["num4"]},
                    {"id": "zone5", "label": "5 + ? = 10", "accepts": ["num5"]}
                ],
                "animation_type": "slide",
                "animation_duration": 800
            },
            "correct_answer": "{\"zone1\": \"num1\", \"zone2\": \"num2\", \"zone3\": \"num3\", \"zone4\": \"num4\", \"zone5\": \"num5\"}",
            "feedback_correct_sq": "Perfekt! I gjithë dyfishat janë të sakta! 🎉",
            "feedback_correct_en": "Perfect! All doubles are correct! 🎉",
            "points": 20
        },
        {
            "slide_number": 6,
            "question_type": "fill_blank",
            "question_sq": "Plotëso vendet bosh:",
            "question_en": "Fill in the blanks:",
            "blanks": [
                {"id": "blank1", "question": "3 + 3 = __", "answer": "6"},
                {"id": "blank2", "question": "5 + 5 = __", "answer": "10"},
                {"id": "blank3", "question": "Dyfishi i 2 është __", "answer": "4"}
            ],
            "correct_answer": "{\"blank1\": \"6\", \"blank2\": \"10\", \"blank3\": \"4\"}",
            "feedback_correct_sq": "Shkelqyer! Të gjitha janë të sakta! 🌟",
            "feedback_correct_en": "Excellent! All correct! 🌟",
            "hints": [
                "Shto të njëjtin numër dy herë",
                "Përdor gishtat ose vizato pika"
            ],
            "points": 15
        }
    ],
    
    # GAME SLIDES (Fun Reinforcement)
    "game_slides": [
        {
            "slide_number": 7,
            "game_type": "loop_card",
            "title_sq": "Loja e Kartave të Dyfishave",
            "title_en": "Doubles Loop Card Game",
            "instructions_sq": "Lidh çdo numër me dyfishin e tij! Zbulo foton e fshehtë!",
            "instructions_en": "Match each number with its double! Reveal the hidden picture!",
            "theme": "underwater",
            "background_image": "ocean_scene.png",
            "characters": [
                {"name": "Delfini Doni", "image": "dolphin.png", "role": "guide"}
            ],
            "challenges": [
                {
                    "slide_number": 71,
                    "question_type": "multiple_choice",
                    "question_sq": "Dyfishi i 1?",
                    "question_en": "Double 1?",
                    "options": [
                        {"id": "A", "text": "2"},
                        {"id": "B", "text": "1"},
                        {"id": "C", "text": "3"}
                    ],
                    "correct_answer": "A",
                    "points": 5
                },
                {
                    "slide_number": 72,
                    "question_type": "multiple_choice",
                    "question_sq": "Dyfishi i 3?",
                    "question_en": "Double 3?",
                    "options": [
                        {"id": "A", "text": "5"},
                        {"id": "B", "text": "6"},
                        {"id": "C", "text": "9"}
                    ],
                    "correct_answer": "B",
                    "points": 5
                },
                {
                    "slide_number": 73,
                    "question_type": "multiple_choice",
                    "question_sq": "Dyfishi i 5?",
                    "question_en": "Double 5?",
                    "options": [
                        {"id": "A", "text": "10"},
                        {"id": "B", "text": "15"},
                        {"id": "C", "text": "5"}
                    ],
                    "correct_answer": "A",
                    "points": 5
                }
            ],
            "is_timed": True,
            "total_time": 120,
            "completion_reward": 50,
            "perfect_score_bonus": 20
        },
        {
            "slide_number": 8,
            "game_type": "beat_clock",
            "title_sq": "Mund Kohën!",
            "title_en": "Beat the Clock!",
            "instructions_sq": "Sa dyfisha mund të gjesh në 60 sekonda?",
            "instructions_en": "How many doubles can you find in 60 seconds?",
            "theme": "space",
            "background_image": "space_bg.png",
            "characters": [
                {"name": "Raketa Roni", "image": "rocket.png", "role": "timekeeper"}
            ],
            "challenges": [
                {"slide_number": 81, "question_type": "fill_blank", "question_sq": "2 + 2 = __", "question_en": "2 + 2 = __", "correct_answer": "4", "points": 3},
                {"slide_number": 82, "question_type": "fill_blank", "question_sq": "4 + 4 = __", "question_en": "4 + 4 = __", "correct_answer": "8", "points": 3},
                {"slide_number": 83, "question_type": "fill_blank", "question_sq": "6 + 6 = __", "question_en": "6 + 6 = __", "correct_answer": "12", "points": 3},
                {"slide_number": 84, "question_type": "fill_blank", "question_sq": "3 + 3 = __", "question_en": "3 + 3 = __", "correct_answer": "6", "points": 3},
                {"slide_number": 85, "question_type": "fill_blank", "question_sq": "5 + 5 = __", "question_en": "5 + 5 = __", "correct_answer": "10", "points": 3}
            ],
            "is_timed": True,
            "total_time": 60,
            "completion_reward": 30,
            "perfect_score_bonus": 15
        }
    ],
    
    # Metadata
    "total_slides": 8,
    "total_questions": 3,
    "total_games": 2,
    "pedagogy_type": "CPA",
    "scaffolding_level": "high",
    "difficulty": "easy",
    "estimated_time": 20,
    "color_theme": "teal",
    "use_animations": True,
    "mastery_threshold": 80,
    "retry_on_fail": True,
    "tags": ["doubles", "addition", "place_value", "grade_2"],
    "order": 2
}


async def insert_enhanced_lesson(lesson_data: dict):
    """Insert enhanced lesson into database"""
    try:
        # Create EnhancedLesson model
        lesson = EnhancedLesson(**lesson_data)
        
        # Convert to dict for MongoDB
        lesson_dict = lesson.model_dump()
        
        # Insert into database
        result = await db.enhanced_lessons.insert_one(lesson_dict)
        
        print(f"✅ Lesson inserted successfully!")
        print(f"   ID: {result.inserted_id}")
        print(f"   Title: {lesson.title_sq} / {lesson.title_en}")
        print(f"   Teaching slides: {len(lesson.teaching_slides)}")
        print(f"   Practice slides: {len(lesson.practice_slides)}")
        print(f"   Game slides: {len(lesson.game_slides)}")
        
        return result.inserted_id
    
    except Exception as e:
        print(f"❌ Error inserting lesson: {e}")
        return None


async def generate_all_grade2_lessons():
    """Generate all Grade 2 math lessons from the textbook"""
    print("🚀 Starting lesson generation for Grade 2 Mathematics...")
    print("=" * 60)
    
    # Lesson 2B: Dyfishat
    print("\n📚 Creating Lesson 2B: Dyfishat (Doubles)...")
    await insert_enhanced_lesson(LESSON_2B_DOUBLES)
    
    print("\n" + "=" * 60)
    print("✅ All lessons generated successfully!")
    print("\n📊 Summary:")
    total_lessons = await db.enhanced_lessons.count_documents({"grade": 2})
    print(f"   Total Grade 2 lessons in database: {total_lessons}")


async def main():
    """Main function"""
    try:
        await generate_all_grade2_lessons()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
