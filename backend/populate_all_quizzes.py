"""
Populate database with all available quizzes for all age groups
"""
import asyncio
import sys
from pathlib import Path

# Add all quiz modules
sys.path.insert(0, str(Path(__file__).parent))

from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

# Import all quiz data
import quizzes_preschool
import quizzes_math_grade4_complete
import quizzes_science_grade4
import quizzes_albanian_grade4
import quizzes_grade5_6
import quizzes_additional
import quizzes_quick_50
import quizzes_culture_tech_diaspora
import quizzes_diaspora_lessons

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

async def populate_quizzes():
    """Populate all quizzes"""
    print("🎯 Starting quiz population...")
    
    # Clear existing quizzes
    result = await db.quizzes.delete_many({})
    print(f"   Deleted {result.deleted_count} existing quizzes")
    
    all_quizzes = []
    quiz_count_by_age = {}
    
    # Collect all quizzes from different modules
    quiz_modules = [
        ("Preschool 3-5", quizzes_preschool, "3-5"),
        ("Grade 4 Math", quizzes_math_grade4_complete, "6-10"),
        ("Grade 4 Science", quizzes_science_grade4, "6-10"),
        ("Grade 4 Albanian", quizzes_albanian_grade4, "6-10"),
        ("Grade 5-6", quizzes_grade5_6, "11-14"),
        ("Additional", quizzes_additional, "11-14"),
        ("Quick 50", quizzes_quick_50, "6-10"),
        ("Culture Tech Diaspora", quizzes_culture_tech_diaspora, "15-18"),
        ("Diaspora Lessons", quizzes_diaspora_lessons, "6-10"),
    ]
    
    for module_name, module, default_age_group in quiz_modules:
        # Try different attribute names
        quizzes = None
        for attr in ['QUIZZES', 'PRESCHOOL_QUIZZES', 'MATH_QUIZZES', 'SCIENCE_QUIZZES', 
                     'ALBANIAN_QUIZZES', 'GRADE5_6_QUIZZES', 'ADDITIONAL_QUIZZES',
                     'QUICK_50_QUIZZES', 'CULTURE_TECH_DIASPORA_QUIZZES', 'DIASPORA_LESSONS_QUIZZES']:
            if hasattr(module, attr):
                quizzes = getattr(module, attr)
                break
        
        if quizzes:
            print(f"   Loading {len(quizzes)} quizzes from {module_name}")
            
            for quiz in quizzes:
                # Ensure age_group and grade are set
                if 'age_group' not in quiz or not quiz['age_group']:
                    quiz['age_group'] = default_age_group
                
                if 'grade' not in quiz or not quiz['grade']:
                    # Infer grade from age_group
                    if quiz['age_group'] == "3-5":
                        quiz['grade'] = 0
                    elif quiz['age_group'] == "6-10":
                        quiz['grade'] = 4
                    elif quiz['age_group'] == "11-14":
                        quiz['grade'] = 8
                    elif quiz['age_group'] == "15-18":
                        quiz['grade'] = 11
                
                all_quizzes.append(quiz)
                
                # Count by age group
                age = quiz['age_group']
                quiz_count_by_age[age] = quiz_count_by_age.get(age, 0) + 1
    
    # Insert all quizzes
    if all_quizzes:
        await db.quizzes.insert_many(all_quizzes)
        print(f"\n✅ Successfully added {len(all_quizzes)} quizzes!")
        
        print("\n📊 Quizzes by Age Group:")
        for age, count in sorted(quiz_count_by_age.items()):
            print(f"   {age}: {count} quizzes")
    else:
        print("❌ No quizzes found!")
    
    print("\n✅ Quiz population complete!")

if __name__ == "__main__":
    asyncio.run(populate_quizzes())
