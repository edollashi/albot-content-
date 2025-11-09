"""
Final import of ALL quizzes including expanded tech quizzes
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
import copy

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
import quizzes_tech_expanded  # NEW: Expanded tech quizzes

async def import_all_final():
    # Get MONGO_URL from environment
    mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
    db_name = os.environ.get('DB_NAME', 'albot_edu')  # Use correct database name
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    print(f"📦 Using database: {db_name}")
    
    print("🎯 FINAL IMPORT - ALL QUIZZES with expanded tech content...")
    
    # Clear existing quizzes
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
        # Assign subject based on quiz content
        title = q.get('title_sq', '').lower()
        if 'numër' in title or 'matematik' in title:
            q['subject_id'] = 'math'
        elif 'shkronjë' in title or 'fjalë' in title or 'tregim' in title:
            q['subject_id'] = 'albanian'
        else:
            q['subject_id'] = 'math'
    all_quizzes.extend(pre)
    print(f"   ✅ {len(pre)} kuize")
    
    # ========== GRADE 4 MATH ==========
    print("\n🔢 MATEMATIKË KLASA 4 (6-10 vjeç):")
    
    math4_all = copy.deepcopy(quizzes_math_grade4_complete.ALL_MATH_GRADE4_QUIZZES)
    for q in math4_all:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'math'
    all_quizzes.extend(math4_all)
    print(f"   ✅ ALL_MATH_GRADE4: {len(math4_all)} kuize")
    
    math4_u2 = copy.deepcopy(quizzes_math_grade4_complete.MATH_GRADE4_UNIT2_QUIZZES)
    for q in math4_u2:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'math'
    all_quizzes.extend(math4_u2)
    print(f"   ✅ UNIT2: {len(math4_u2)} kuize")
    
    # ========== GRADE 4 SCIENCE ==========
    print("\n🔬 SHKENCË KLASA 4 (6-10 vjeç):")
    sci4 = copy.deepcopy(quizzes_science_grade4.SCIENCE_GRADE4_QUIZZES)
    for q in sci4:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'science'
    all_quizzes.extend(sci4)
    print(f"   ✅ {len(sci4)} kuize")
    
    # ========== GRADE 4 ALBANIAN ==========
    print("\n📖 GJUHA SHQIPE KLASA 4 (6-10 vjeç):")
    alb4 = copy.deepcopy(quizzes_albanian_grade4.ALBANIAN_GRADE4_QUIZZES)
    for q in alb4:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'albanian'
    all_quizzes.extend(alb4)
    print(f"   ✅ {len(alb4)} kuize")
    
    # ========== GRADE 5-6 ==========
    print("\n📚 KLASA 5-6 (11-14 vjeç):")
    
    math5 = copy.deepcopy(quizzes_grade5_6.MATH_GRADE5_QUIZZES)
    for q in math5:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '11-14'
        q['grade'] = 5
        q['subject_id'] = 'math'
    all_quizzes.extend(math5)
    print(f"   ✅ Math Grade 5: {len(math5)} kuize")
    
    math6 = copy.deepcopy(quizzes_grade5_6.MATH_GRADE6_QUIZZES)
    for q in math6:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '11-14'
        q['grade'] = 6
        q['subject_id'] = 'math'
    all_quizzes.extend(math6)
    print(f"   ✅ Math Grade 6: {len(math6)} kuize")
    
    sci56 = copy.deepcopy(quizzes_grade5_6.SCIENCE_GRADE5_6_QUIZZES)
    for q in sci56:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '11-14'
        q['grade'] = 5
        q['subject_id'] = 'science'
    all_quizzes.extend(sci56)
    print(f"   ✅ Science Grade 5-6: {len(sci56)} kuize")
    
    # ========== ADDITIONAL ==========
    print("\n➕ SHTESË:")
    
    add_math = copy.deepcopy(quizzes_additional.ADDITIONAL_MATH_QUIZZES)
    for q in add_math:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'math'
    all_quizzes.extend(add_math)
    print(f"   ✅ Math: {len(add_math)} kuize")
    
    add_sci = copy.deepcopy(quizzes_additional.ADDITIONAL_SCIENCE_QUIZZES)
    for q in add_sci:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'science'
    all_quizzes.extend(add_sci)
    print(f"   ✅ Science: {len(add_sci)} kuize")
    
    add_alb = copy.deepcopy(quizzes_additional.ADDITIONAL_ALBANIAN_QUIZZES)
    for q in add_alb:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'albanian'
    all_quizzes.extend(add_alb)
    print(f"   ✅ Albanian: {len(add_alb)} kuize")
    
    # ========== QUICK 50 ==========
    print("\n⚡ QUICK KUIZE:")
    
    quick_math = copy.deepcopy(quizzes_quick_50.QUICK_MATH_QUIZZES)
    for q in quick_math:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'math'
    all_quizzes.extend(quick_math)
    print(f"   ✅ Math: {len(quick_math)} kuize")
    
    quick_sci = copy.deepcopy(quizzes_quick_50.QUICK_SCIENCE_QUIZZES)
    for q in quick_sci:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'science'
    all_quizzes.extend(quick_sci)
    print(f"   ✅ Science: {len(quick_sci)} kuize")
    
    quick_alb = copy.deepcopy(quizzes_quick_50.QUICK_ALBANIAN_QUIZZES)
    for q in quick_alb:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'albanian'
    all_quizzes.extend(quick_alb)
    print(f"   ✅ Albanian: {len(quick_alb)} kuize")
    
    # ========== CULTURE & DIASPORA (15-18) ==========
    print("\n🌍 KULTURË & DIASPORA (15-18 vjeç):")
    
    culture = copy.deepcopy(quizzes_culture_tech_diaspora.CULTURE_QUIZZES)
    for q in culture:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '15-18'
        q['grade'] = 11
        q['subject_id'] = 'culture'
    all_quizzes.extend(culture)
    print(f"   ✅ Culture: {len(culture)} kuize")
    
    # Original tech quiz from culture file (15-18)
    tech_old = copy.deepcopy(quizzes_culture_tech_diaspora.TECH_QUIZZES)
    for q in tech_old:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '15-18'
        q['grade'] = 11
        q['subject_id'] = 'tech'
    all_quizzes.extend(tech_old)
    print(f"   ✅ Tech (Original High School): {len(tech_old)} kuize")
    
    diaspora_cult = copy.deepcopy(quizzes_culture_tech_diaspora.DIASPORA_QUIZZES)
    for q in diaspora_cult:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '15-18'
        q['grade'] = 11
        q['subject_id'] = 'culture'
    all_quizzes.extend(diaspora_cult)
    print(f"   ✅ Diaspora: {len(diaspora_cult)} kuize")
    
    # ========== DIASPORA LESSONS (6-10) ==========
    print("\n🌍 MËSIME DIASPORA (6-10 vjeç):")
    dias_lessons = copy.deepcopy(quizzes_diaspora_lessons.DIASPORA_LESSON_QUIZZES)
    for q in dias_lessons:
        if '_id' in q:
            del q['_id']
        q['age_group'] = '6-10'
        q['grade'] = 4
        q['subject_id'] = 'culture'
    all_quizzes.extend(dias_lessons)
    print(f"   ✅ {len(dias_lessons)} kuize")
    
    # ========== EXPANDED TECH QUIZZES (NEW!) ==========
    print("\n💻 TEKNOLOGJI & KODIM (TË ZGJERUARA):")
    
    # Elementary tech (6-10)
    tech_elem = copy.deepcopy(quizzes_tech_expanded.TECH_ELEMENTARY)
    # subject_id, age_group, grade already set in the file
    all_quizzes.extend(tech_elem)
    print(f"   ✅ Elementary (6-10): {len(tech_elem)} kuize")
    
    # Middle school tech (11-14)
    tech_mid = copy.deepcopy(quizzes_tech_expanded.TECH_MIDDLE)
    # subject_id, age_group, grade already set in the file
    all_quizzes.extend(tech_mid)
    print(f"   ✅ Middle School (11-14): {len(tech_mid)} kuize")
    
    # Insert all quizzes
    if all_quizzes:
        await db.quizzes.insert_many(all_quizzes)
        print(f"\n🎉 SUCCESS! {len(all_quizzes)} KUIZE NË TOTAL!")
        
        # Stats by age group
        age_groups = {}
        for q in all_quizzes:
            age = q.get('age_group', 'unknown')
            age_groups[age] = age_groups.get(age, 0) + 1
        
        print("\n📊 Ndarje sipas moshës:")
        for age, count in sorted(age_groups.items()):
            print(f"   {age}: {count} kuize")
        
        # Stats by subject
        subjects = {}
        for q in all_quizzes:
            subj = q.get('subject_id', 'unknown')
            subjects[subj] = subjects.get(subj, 0) + 1
        
        print("\n📊 Ndarje sipas lëndës:")
        for subj, count in sorted(subjects.items()):
            print(f"   {subj}: {count} kuize")
        
        # Detailed tech stats
        print("\n💻 Detaje për TEKNOLOGJI & KODIM:")
        tech_by_age = {}
        for q in all_quizzes:
            if q.get('subject_id') == 'tech':
                age = q.get('age_group', 'unknown')
                tech_by_age[age] = tech_by_age.get(age, 0) + 1
        for age, count in sorted(tech_by_age.items()):
            print(f"   {age}: {count} kuize")
    
    print("\n✅ TË GJITHA KUIZET U IMPORTUAN ME SUKSES! 🎓")
    
    # Also initialize subjects collection if empty
    subject_count = await db.subjects.count_documents({})
    if subject_count == 0:
        print("\n📚 Initializing subjects collection...")
        subjects_data = [
            {
                "id": "math",
                "name_sq": "Matematikë",
                "name_en": "Mathematics",
                "description_sq": "Mëso numra, veprime dhe probleme",
                "description_en": "Learn numbers, operations and problems",
                "age_groups": ["3-5", "6-10", "11-14", "15-18"],
                "icon": "calculator",
                "order": 1
            },
            {
                "id": "science",
                "name_sq": "Shkencë",
                "name_en": "Science",
                "description_sq": "Eksploro natyrën dhe botën rreth nesh",
                "description_en": "Explore nature and the world around us",
                "age_groups": ["6-10", "11-14", "15-18"],
                "icon": "atom",
                "order": 2
            },
            {
                "id": "albanian",
                "name_sq": "Gjuhë Shqipe",
                "name_en": "Albanian Language",
                "description_sq": "Mëso gjuhën tonë të bukur",
                "description_en": "Learn our beautiful language",
                "age_groups": ["3-5", "6-10", "11-14", "15-18"],
                "icon": "book-open",
                "order": 3
            },
            {
                "id": "culture",
                "name_sq": "Kulturë & Figura",
                "name_en": "Culture & Figures",
                "description_sq": "Zbulo historinë dhe figurat tona",
                "description_en": "Discover our history and figures",
                "age_groups": ["6-10", "11-14", "15-18"],
                "icon": "landmark",
                "order": 4
            },
            {
                "id": "tech",
                "name_sq": "Teknologji & Kodim",
                "name_en": "Technology & Coding",
                "description_sq": "Mëso të programosh dhe të krijosh",
                "description_en": "Learn to code and create",
                "age_groups": ["6-10", "11-14", "15-18"],
                "icon": "laptop",
                "order": 5
            }
        ]
        
        await db.subjects.insert_many(subjects_data)
        print(f"   ✅ {len(subjects_data)} subjects initialized")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(import_all_final())
