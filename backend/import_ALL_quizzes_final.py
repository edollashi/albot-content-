"""
Import ABSOLUTELY ALL quizzes from Python files
Final count: 62 quizzes total
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
import copy

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Import ALL quiz files
import quizzes_preschool
import quizzes_math_grade4_complete
import quizzes_science_grade4
import quizzes_albanian_grade4
import quizzes_grade5_6
import quizzes_additional
import quizzes_quick_50
import quizzes_culture_tech_diaspora
import quizzes_diaspora_lessons

async def import_all():
    print("🎯 Importing EVERY SINGLE QUIZ from Python files...")
    
    # Clear
    result = await db.quizzes.delete_many({})
    print(f"   🗑️  Cleared {result.deleted_count} old quizzes\n")
    
    all_quizzes = []
    
    # ========== PRESCHOOL (3-5) ==========
    print("📚 PRESCHOOL (3-5 vjeç):")
    pre = copy.deepcopy(quizzes_preschool.PRESCHOOL_QUIZZES)
    for q in pre:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '3-5'
        q['grade'] = 0
    all_quizzes.extend(pre)
    print(f"   ✅ {len(pre)} kuize")
    
    # ========== GRADE 4 MATH ==========
    print("\n🔢 MATEMATIKË KLASA 4 (6-10 vjeç):")
    
    math4_all = quizzes_math_grade4_complete.ALL_MATH_GRADE4_QUIZZES
    for q in math4_all:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(math4_all)
    print(f"   ✅ ALL_MATH_GRADE4: {len(math4_all)} kuize")
    
    math4_u2 = quizzes_math_grade4_complete.MATH_GRADE4_UNIT2_QUIZZES
    for q in math4_u2:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(math4_u2)
    print(f"   ✅ UNIT2: {len(math4_u2)} kuize")
    
    # ========== GRADE 4 SCIENCE ==========
    print("\n🔬 SHKENCË KLASA 4 (6-10 vjeç):")
    sci4 = quizzes_science_grade4.SCIENCE_GRADE4_QUIZZES
    for q in sci4:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(sci4)
    print(f"   ✅ {len(sci4)} kuize")
    
    # ========== GRADE 4 ALBANIAN ==========
    print("\n📖 GJUHA SHQIPE KLASA 4 (6-10 vjeç):")
    alb4 = quizzes_albanian_grade4.ALBANIAN_GRADE4_QUIZZES
    for q in alb4:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(alb4)
    print(f"   ✅ {len(alb4)} kuize")
    
    # ========== GRADE 5-6 ==========
    print("\n📚 KLASA 5-6 (11-14 vjeç):")
    
    math5 = quizzes_grade5_6.MATH_GRADE5_QUIZZES
    for q in math5:
        q['age_group'] = '11-14'
        q['grade'] = 5
    all_quizzes.extend(math5)
    print(f"   ✅ Math Grade 5: {len(math5)} kuize")
    
    math6 = quizzes_grade5_6.MATH_GRADE6_QUIZZES
    for q in math6:
        q['age_group'] = '11-14'
        q['grade'] = 6
    all_quizzes.extend(math6)
    print(f"   ✅ Math Grade 6: {len(math6)} kuize")
    
    sci56 = quizzes_grade5_6.SCIENCE_GRADE5_6_QUIZZES
    for q in sci56:
        q['age_group'] = '11-14'
        q['grade'] = 5
    all_quizzes.extend(sci56)
    print(f"   ✅ Science Grade 5-6: {len(sci56)} kuize")
    
    # ========== ADDITIONAL ==========
    print("\n➕ SHTESË:")
    
    add_math = quizzes_additional.ADDITIONAL_MATH_QUIZZES
    for q in add_math:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(add_math)
    print(f"   ✅ Math: {len(add_math)} kuize")
    
    add_sci = quizzes_additional.ADDITIONAL_SCIENCE_QUIZZES
    for q in add_sci:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(add_sci)
    print(f"   ✅ Science: {len(add_sci)} kuize")
    
    add_alb = quizzes_additional.ADDITIONAL_ALBANIAN_QUIZZES
    for q in add_alb:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(add_alb)
    print(f"   ✅ Albanian: {len(add_alb)} kuize")
    
    # ========== QUICK 50 ==========
    print("\n⚡ QUICK KUIZE:")
    
    quick_math = quizzes_quick_50.QUICK_MATH_QUIZZES
    for q in quick_math:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(quick_math)
    print(f"   ✅ Math: {len(quick_math)} kuize")
    
    quick_sci = quizzes_quick_50.QUICK_SCIENCE_QUIZZES
    for q in quick_sci:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(quick_sci)
    print(f"   ✅ Science: {len(quick_sci)} kuize")
    
    quick_alb = quizzes_quick_50.QUICK_ALBANIAN_QUIZZES
    for q in quick_alb:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(quick_alb)
    print(f"   ✅ Albanian: {len(quick_alb)} kuize")
    
    # ========== CULTURE & DIASPORA ==========
    print("\n🌍 KULTURË & DIASPORA (15-18 vjeç):")
    
    culture = quizzes_culture_tech_diaspora.CULTURE_QUIZZES
    for q in culture:
        q['age_group'] = '15-18'
        q['grade'] = 11
    all_quizzes.extend(culture)
    print(f"   ✅ Culture: {len(culture)} kuize")
    
    tech = quizzes_culture_tech_diaspora.TECH_QUIZZES
    for q in tech:
        q['age_group'] = '15-18'
        q['grade'] = 11
    all_quizzes.extend(tech)
    print(f"   ✅ Tech: {len(tech)} kuize")
    
    diaspora_cult = quizzes_culture_tech_diaspora.DIASPORA_QUIZZES
    for q in diaspora_cult:
        q['age_group'] = '15-18'
        q['grade'] = 11
    all_quizzes.extend(diaspora_cult)
    print(f"   ✅ Diaspora: {len(diaspora_cult)} kuize")
    
    # ========== DIASPORA LESSONS ==========
    print("\n🌍 MËSIME DIASPORA (6-10 vjeç):")
    dias_lessons = quizzes_diaspora_lessons.DIASPORA_LESSON_QUIZZES
    for q in dias_lessons:
        q['age_group'] = '6-10'
        q['grade'] = 4
    all_quizzes.extend(dias_lessons)
    print(f"   ✅ {len(dias_lessons)} kuize")
    
    # Deep copy and remove _id to avoid duplicates
    clean_quizzes = []
    for q in all_quizzes:
        clean_q = copy.deepcopy(q)
        if '_id' in clean_q:
            del clean_q['_id']
        clean_quizzes.append(clean_q)
    
    # Insert
    if clean_quizzes:
        await db.quizzes.insert_many(clean_quizzes)
        print(f"\n🎉 SUCCESS! {len(clean_quizzes)} KUIZE NË TOTAL!")
        
        # Stats
        age_groups = {}
        for q in clean_quizzes:
            age = q.get('age_group', 'unknown')
            age_groups[age] = age_groups.get(age, 0) + 1
        
        print("\n📊 Ndarje sipas moshës:")
        for age, count in sorted(age_groups.items()):
            print(f"   {age}: {count} kuize")
    
    print("\n✅ TË GJITHA KUIZET U IMPORTUAN! 🎓")

if __name__ == "__main__":
    asyncio.run(import_all())
