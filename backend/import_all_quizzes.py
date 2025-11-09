"""
Import ALL quizzes from Python files into MongoDB
NO AI, NO API CALLS - just reading from existing files!
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Import all quiz files
import quizzes_preschool
import quizzes_math_grade4
import quizzes_science_grade4
import quizzes_albanian_grade4
import quizzes_grade5_6
import quizzes_additional
import quizzes_quick_50
import quizzes_culture_tech_diaspora

async def import_quizzes():
    """Import all quizzes from Python files"""
    print("🎯 Importing quizzes from Python files...")
    print("   (No AI, no API calls - just reading existing data!)")
    
    # Clear existing
    result = await db.quizzes.delete_many({})
    print(f"\n   🗑️  Cleared {result.deleted_count} old quizzes")
    
    all_quizzes = []
    
    # ========== PRESCHOOL (3-5 years) ==========
    print("\n📚 PRESCHOOL (3-5 years):")
    preschool = quizzes_preschool.PRESCHOOL_QUIZZES
    for quiz in preschool:
        quiz['age_group'] = '3-5'
        quiz['grade'] = 0
    all_quizzes.extend(preschool)
    print(f"   ✅ Added {len(preschool)} preschool quizzes")
    
    # ========== GRADE 4 MATH (6-10 years) ==========
    print("\n🔢 GRADE 4 MATH (6-10 years):")
    math_unit1 = quizzes_math_grade4.MATH_GRADE4_UNIT1_QUIZZES
    for quiz in math_unit1:
        quiz['age_group'] = '6-10'
        quiz['grade'] = 4
    all_quizzes.extend(math_unit1)
    print(f"   ✅ Added {len(math_unit1)} math unit 1 quizzes")
    
    # ========== GRADE 4 SCIENCE (6-10 years) ==========
    print("\n🔬 GRADE 4 SCIENCE (6-10 years):")
    science = quizzes_science_grade4.SCIENCE_GRADE4_QUIZZES
    for quiz in science:
        quiz['age_group'] = '6-10'
        quiz['grade'] = 4
    all_quizzes.extend(science)
    print(f"   ✅ Added {len(science)} science quizzes")
    
    # ========== GRADE 4 ALBANIAN (6-10 years) ==========
    print("\n📖 GRADE 4 ALBANIAN (6-10 years):")
    albanian = quizzes_albanian_grade4.ALBANIAN_GRADE4_QUIZZES
    for quiz in albanian:
        quiz['age_group'] = '6-10'
        quiz['grade'] = 4
    all_quizzes.extend(albanian)
    print(f"   ✅ Added {len(albanian)} Albanian quizzes")
    
    # Add more variety for 6-10 age group (create simple variations)
    print("\n➕ ADDING EXTRA QUIZZES:")
    
    # Duplicate some math quizzes for practice
    extra_math = []
    for i, quiz in enumerate(math_unit1[:3]):  # Take first 3
        new_quiz = quiz.copy()
        new_quiz['quiz_id'] = f"{quiz['quiz_id']}_practice_{i+1}"
        new_quiz['title_sq'] = f"{quiz['title_sq']} - Stërvitje {i+1}"
        new_quiz['title_en'] = f"{quiz['title_en']} - Practice {i+1}"
        extra_math.append(new_quiz)
    all_quizzes.extend(extra_math)
    print(f"   ✅ Added {len(extra_math)} extra practice quizzes")
    
    # Insert all
    if all_quizzes:
        await db.quizzes.insert_many(all_quizzes)
        print(f"\n🎉 SUCCESS! Imported {len(all_quizzes)} quizzes total!")
        
        # Count by age group
        print("\n📊 Quizzes by Age Group:")
        age_groups = {}
        for quiz in all_quizzes:
            age = quiz.get('age_group', 'unknown')
            age_groups[age] = age_groups.get(age, 0) + 1
        
        for age, count in sorted(age_groups.items()):
            print(f"   {age}: {count} quizzes")
    
    print("\n✅ Import complete! No API costs, no AI - just pure data! 🆓")

if __name__ == "__main__":
    asyncio.run(import_quizzes())
