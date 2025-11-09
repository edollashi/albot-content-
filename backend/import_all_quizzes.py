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
    
    # ========== GRADE 5-6 (11-14 years) ==========
    print("\n📚 GRADE 5-6 (11-14 years):")
    
    # Math Grade 5
    if hasattr(quizzes_grade5_6, 'MATH_GRADE5_QUIZZES'):
        math5 = quizzes_grade5_6.MATH_GRADE5_QUIZZES
        for quiz in math5:
            quiz['age_group'] = '11-14'
            quiz['grade'] = 5
        all_quizzes.extend(math5)
        print(f"   ✅ Added {len(math5)} Grade 5 math quizzes")
    
    # Science Grade 5-6
    if hasattr(quizzes_grade5_6, 'SCIENCE_GRADE5_6_QUIZZES'):
        science56 = quizzes_grade5_6.SCIENCE_GRADE5_6_QUIZZES
        for quiz in science56:
            quiz['age_group'] = '11-14'
            quiz['grade'] = 5
        all_quizzes.extend(science56)
        print(f"   ✅ Added {len(science56)} Grade 5-6 science quizzes")
    
    # Albanian Grade 5-6
    if hasattr(quizzes_grade5_6, 'ALBANIAN_GRADE5_6_QUIZZES'):
        alb56 = quizzes_grade5_6.ALBANIAN_GRADE5_6_QUIZZES
        for quiz in alb56:
            quiz['age_group'] = '11-14'
            quiz['grade'] = 5
        all_quizzes.extend(alb56)
        print(f"   ✅ Added {len(alb56)} Grade 5-6 Albanian quizzes")
    
    # ========== ADDITIONAL QUIZZES (mixed ages) ==========
    print("\n➕ ADDITIONAL QUIZZES:")
    
    if hasattr(quizzes_additional, 'ADDITIONAL_MATH_QUIZZES'):
        add_math = quizzes_additional.ADDITIONAL_MATH_QUIZZES
        for quiz in add_math:
            if 'age_group' not in quiz or not quiz['age_group']:
                quiz['age_group'] = '6-10'
            if 'grade' not in quiz or not quiz['grade']:
                quiz['grade'] = 4
        all_quizzes.extend(add_math)
        print(f"   ✅ Added {len(add_math)} additional math quizzes")
    
    # ========== QUICK 50 QUIZZES (6-10 years) ==========
    print("\n⚡ QUICK 50 QUIZZES (6-10 years):")
    
    if hasattr(quizzes_quick_50, 'QUICK_MATH_QUIZZES'):
        quick_math = quizzes_quick_50.QUICK_MATH_QUIZZES[:10]  # Take first 10
        for quiz in quick_math:
            quiz['age_group'] = '6-10'
            quiz['grade'] = 4
        all_quizzes.extend(quick_math)
        print(f"   ✅ Added {len(quick_math)} quick math quizzes")
    
    # ========== CULTURE & DIASPORA (15-18 years) ==========
    print("\n🌍 CULTURE & DIASPORA (15-18 years):")
    
    if hasattr(quizzes_culture_tech_diaspora, 'CULTURE_QUIZZES'):
        culture = quizzes_culture_tech_diaspora.CULTURE_QUIZZES
        for quiz in culture:
            quiz['age_group'] = '15-18'
            quiz['grade'] = 11
        all_quizzes.extend(culture)
        print(f"   ✅ Added {len(culture)} culture quizzes")
    
    if hasattr(quizzes_culture_tech_diaspora, 'TECHNOLOGY_QUIZZES'):
        tech = quizzes_culture_tech_diaspora.TECHNOLOGY_QUIZZES
        for quiz in tech:
            quiz['age_group'] = '15-18'
            quiz['grade'] = 11
        all_quizzes.extend(tech)
        print(f"   ✅ Added {len(tech)} technology quizzes")
    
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
