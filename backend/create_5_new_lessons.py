"""
Create 5 new quality lessons for Grade 2 Math
Topics: Multiplication, Fractions, Geometry, Measurements, Time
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


async def create_lesson_1_multiplication():
    """Lesson 1: Multiplication - Tables of 2, 5, and 10"""
    lesson = {
        "id": "math_klasa2_shumezimi",
        "lesson_id": "math_klasa2_shumezimi",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Shumëzimi - Tabelat e 2, 5 dhe 10",
        "title_en": "Multiplication - Tables of 2, 5 and 10",
        "chapter": "6",
        "difficulty": "intermediate",
        "total_questions": 15,
        "estimated_time": 25,
        "objectives": [
            "• Mëso tabelën e 2-shit",
            "• Mëso tabelën e 5-shit",
            "• Mëso tabelën e 10-shit"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Mirësevini në Shumëzim! ✖️",
        "content_sq": "Sot do të mësojmë tabelat e shumëzimit! Shumëzimi është mbledhje e shpejtë. 2 × 3 = 2 + 2 + 2 = 6! 🎯"
    })
    
    # Teaching: Table of 2
    lesson["slides"].append({
        "id": "teach_2",
        "type": "teaching",
        "title_sq": "Tabela e 2-shit 👥",
        "content_sq": "Tabela e 2-shit: 2×1=2, 2×2=4, 2×3=6, 2×4=8, 2×5=10. Këto janë numra çift! 🎯"
    })
    
    # Q1-5: Table of 2
    questions_2 = [
        ("2 × 3", ["6", "4", "8", "5"], "6"),
        ("2 × 4", ["8", "6", "10", "4"], "8"),
        ("2 × 5", ["10", "8", "12", "6"], "10"),
        ("2 × 6", ["12", "10", "14", "8"], "12"),
        ("2 × 8", ["16", "14", "18", "12"], "16"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_2, 1):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Tabela e 2-shit",
            "question_sq": f"Sa bën {q}?",
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"{q} = {ans}. Shumë mirë! 🌟"
        })
    
    # Teaching: Table of 5
    lesson["slides"].append({
        "id": "teach_5",
        "type": "teaching",
        "title_sq": "Tabela e 5-shit 🖐️",
        "content_sq": "Tabela e 5-shit: 5×1=5, 5×2=10, 5×3=15, 5×4=20, 5×5=25. Të gjithë përfundojnë me 0 ose 5! ✨"
    })
    
    # Q6-10: Table of 5
    questions_5 = [
        ("5 × 2", ["10", "5", "15", "8"], "10"),
        ("5 × 3", ["15", "10", "20", "12"], "15"),
        ("5 × 4", ["20", "15", "25", "18"], "20"),
        ("5 × 6", ["30", "25", "35", "28"], "30"),
        ("5 × 8", ["40", "35", "45", "38"], "40"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_5, 6):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Tabela e 5-shit",
            "question_sq": f"Sa bën {q}?",
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"{q} = {ans}. Shkëlqyeshëm! ⭐"
        })
    
    # Teaching: Table of 10
    lesson["slides"].append({
        "id": "teach_10",
        "type": "teaching",
        "title_sq": "Tabela e 10-shit 🔟",
        "content_sq": "Tabela e 10-shit është më e lehtë! 10×1=10, 10×2=20, 10×3=30. Vetëm shto 0! 💯"
    })
    
    # Q11-15: Table of 10
    questions_10 = [
        ("10 × 3", ["30", "20", "40", "25"], "30"),
        ("10 × 5", ["50", "40", "60", "45"], "50"),
        ("10 × 7", ["70", "60", "80", "65"], "70"),
        ("10 × 9", ["90", "80", "100", "85"], "90"),
        ("10 × 10", ["100", "90", "110", "95"], "100"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_10, 11):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Tabela e 10-shit",
            "question_sq": f"Sa bën {q}?",
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"{q} = {ans}. Përsosur! 🏆"
        })
    
    # Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! 🎉",
        "content_sq": "Mësove tabelat e 2, 5 dhe 10! Tani di të shumëzosh! Vazhdo të praktikosh! 🌟"
    })
    
    await db.enhanced_lessons.insert_one(lesson)
    print(f"✅ Mësimi 1: {lesson['title_sq']}")


async def create_lesson_2_fractions():
    """Lesson 2: Fractions - Halves, Quarters"""
    lesson = {
        "id": "math_klasa2_fraksionet",
        "lesson_id": "math_klasa2_fraksionet",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Fraksionet - Gjysma dhe Çereku",
        "title_en": "Fractions - Halves and Quarters",
        "chapter": "7",
        "difficulty": "beginner",
        "total_questions": 12,
        "estimated_time": 20,
        "objectives": [
            "• Kupto konceptin e gjysmës (1/2)",
            "• Kupto konceptin e çerekut (1/4)",
            "• Njoh fraksionet në objekte"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Fraksionet 🍕",
        "content_sq": "Fraksionet janë pjesë të një të tërë! Kur ndajmë një pice në 2 pjesë të barabarta, çdo pjesë është 1/2 (gjysma)! 🎯"
    })
    
    # Teaching: Halves
    lesson["slides"].append({
        "id": "teach_half",
        "type": "teaching",
        "title_sq": "Gjysma (1/2) 🍎",
        "content_sq": "Gjysma është kur ndajmë diçka në 2 pjesë të barabarta. 1/2 e 10 është 5. 1/2 e 20 është 10! ✨"
    })
    
    # Q1-6: Halves
    questions_half = [
        ("Cila është gjysma e 8?", ["4", "2", "6", "8"], "4"),
        ("Cila është gjysma e 12?", ["6", "4", "8", "10"], "6"),
        ("Cila është gjysma e 20?", ["10", "8", "12", "15"], "10"),
        ("Cila është gjysma e 14?", ["7", "6", "8", "10"], "7"),
        ("Cila është gjysma e 16?", ["8", "6", "10", "12"], "8"),
        ("Cila është gjysma e 6?", ["3", "2", "4", "5"], "3"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_half, 1):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Gjysma",
            "question_sq": q,
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"Përgjigja është {ans}! Shumë mirë! 🌟"
        })
    
    # Teaching: Quarters
    lesson["slides"].append({
        "id": "teach_quarter",
        "type": "teaching",
        "title_sq": "Çereku (1/4) 🍰",
        "content_sq": "Çereku është kur ndajmë diçka në 4 pjesë të barabarta. 1/4 e 8 është 2. 1/4 e 20 është 5! 🎯"
    })
    
    # Q7-12: Quarters
    questions_quarter = [
        ("Cili është çereku (1/4) i 8?", ["2", "4", "1", "3"], "2"),
        ("Cili është çereku (1/4) i 12?", ["3", "4", "2", "6"], "3"),
        ("Cili është çereku (1/4) i 20?", ["5", "4", "10", "6"], "5"),
        ("Cili është çereku (1/4) i 16?", ["4", "8", "2", "6"], "4"),
        ("Cili është çereku (1/4) i 24?", ["6", "8", "4", "12"], "6"),
        ("Cili është çereku (1/4) i 100?", ["25", "50", "20", "10"], "25"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_quarter, 7):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Çereku",
            "question_sq": q,
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"Përgjigja është {ans}! Shkëlqyeshëm! ⭐"
        })
    
    # Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! 🎉",
        "content_sq": "Mësove fraksionet bazë! Tani di çfarë janë gjysma (1/2) dhe çereku (1/4)! 🏆"
    })
    
    await db.enhanced_lessons.insert_one(lesson)
    print(f"✅ Mësimi 2: {lesson['title_sq']}")


async def create_lesson_3_geometry():
    """Lesson 3: Geometry - 2D and 3D Shapes"""
    lesson = {
        "id": "math_klasa2_gjeometria",
        "lesson_id": "math_klasa2_gjeometria",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Gjeometria - Format 2D dhe 3D",
        "title_en": "Geometry - 2D and 3D Shapes",
        "chapter": "8",
        "difficulty": "beginner",
        "total_questions": 10,
        "estimated_time": 15,
        "objectives": [
            "• Njoh format 2D (rreth, katror, trekëndësh)",
            "• Njoh trupat 3D (top, kub, cilindër)",
            "• Identifiko format në objekte"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Format Gjeometrike 🔷",
        "content_sq": "Përrreth nesh ka shumë forma! Disa janë të sheshta (2D) dhe disa janë trupore (3D)! Le t'i mësojmë! 🎯"
    })
    
    # Teaching: 2D Shapes
    lesson["slides"].append({
        "id": "teach_2d",
        "type": "teaching",
        "title_sq": "Format 2D ⭕🔺🔲",
        "content_sq": "Format 2D janë të sheshta: Rreth (0 qoshe), Trekëndësh (3 qoshe), Katror (4 qoshe të barabarta), Drejtkëndësh (4 qoshe)! ✨"
    })
    
    # Q1-5: 2D Shapes
    questions_2d = [
        ("Sa qoshe ka një trekëndësh?", ["3", "4", "2", "5"], "3"),
        ("Sa qoshe ka një katror?", ["4", "3", "5", "6"], "4"),
        ("Cila formë NUK ka qoshe?", ["Rreth", "Katkor", "Trekëndësh", "Drejtkëndësh"], "Rreth"),
        ("Sa brinjë ka një katkor?", ["4", "3", "5", "2"], "4"),
        ("Cila formë ka 3 qoshe?", ["Trekëndësh", "Katkor", "Rreth", "Drejtkëndësh"], "Trekëndësh"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_2d, 1):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Format 2D",
            "question_sq": q,
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"Përgjigja është {ans}! Shumë mirë! 🌟"
        })
    
    # Teaching: 3D Shapes
    lesson["slides"].append({
        "id": "teach_3d",
        "type": "teaching",
        "title_sq": "Trupat 3D ⚽📦🎩",
        "content_sq": "Trupat 3D janë tredimensional: Top (i rrumbullakët), Kub (6 faqe), Cilindër (si një tenxhere), Kon (si një kapele)! 🎯"
    })
    
    # Q6-10: 3D Shapes
    questions_3d = [
        ("Sa faqe ka një kub?", ["6", "4", "8", "5"], "6"),
        ("Cili trup është si një top futbolli?", ["Sfera/Top", "Kub", "Cilindër", "Kon"], "Sfera/Top"),
        ("Cili trup ka formën e një kutie?", ["Kub", "Top", "Kon", "Cilindër"], "Kub"),
        ("Cili trup ka formën e një tenxhereje?", ["Cilindër", "Kub", "Top", "Kon"], "Cilindër"),
        ("Cili trup ka formën e një kapele festash?", ["Kon", "Kub", "Top", "Cilindër"], "Kon"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_3d, 6):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Trupat 3D",
            "question_sq": q,
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"Përgjigja është {ans}! Shkëlqyeshëm! ⭐"
        })
    
    # Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! 🎉",
        "content_sq": "Mësove format 2D dhe trupat 3D! Tani mund t'i njohësh ato kudo! 🏆"
    })
    
    await db.enhanced_lessons.insert_one(lesson)
    print(f"✅ Mësimi 3: {lesson['title_sq']}")


async def create_lesson_4_measurements():
    """Lesson 4: Measurements - Centimeters and Meters"""
    lesson = {
        "id": "math_klasa2_matjet",
        "lesson_id": "math_klasa2_matjet",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Matjet - Centimetra dhe Metra",
        "title_en": "Measurements - Centimeters and Meters",
        "chapter": "9",
        "difficulty": "beginner",
        "total_questions": 10,
        "estimated_time": 15,
        "objectives": [
            "• Kupto çfarë është 1 centimetër (cm)",
            "• Kupto çfarë është 1 metër (m)",
            "• Krahaso gjatësi të ndryshme"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Matjet 📏",
        "content_sq": "Përdorim centimetra (cm) dhe metra (m) për të matur gjatësinë! 1 metër = 100 centimetra! 🎯"
    })
    
    # Teaching: Centimeters
    lesson["slides"].append({
        "id": "teach_cm",
        "type": "teaching",
        "title_sq": "Centimetri (cm) 📏",
        "content_sq": "1 cm është shumë i vogël - sa gjerësia e gishtit tënd! Përdorim cm për objekte të vogla. ✨"
    })
    
    # Q1-5: Centimeters
    questions_cm = [
        ("Sa centimetra ka 1 metër?", ["100", "10", "1000", "50"], "100"),
        ("Çfarë matim përdorim për një laps?", ["Centimetra", "Metra", "Kilometra", "Milimetra"], "Centimetra"),
        ("A është 30 cm më i madh se 20 cm?", ["Po", "Jo"], "Po"),
        ("Sa është 50 cm + 50 cm?", ["100 cm ose 1 m", "150 cm", "75 cm", "25 cm"], "100 cm ose 1 m"),
        ("Çfarë është më e gjatë: 5 cm apo 15 cm?", ["15 cm", "5 cm"], "15 cm"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_cm, 1):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Centimetra",
            "question_sq": q,
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"Përgjigja është: {ans}! Shumë mirë! 🌟"
        })
    
    # Teaching: Meters
    lesson["slides"].append({
        "id": "teach_m",
        "type": "teaching",
        "title_sq": "Metri (m) 📐",
        "content_sq": "1 metër është më i madh - sa gjatësia e një dyshemeje të madhe! Përdorim metra për objekte të mëdha. 🎯"
    })
    
    # Q6-10: Meters
    questions_m = [
        ("Çfarë matim përdorim për lartësinë e një dere?", ["Metra", "Centimetra", "Kilometra", "Milimetra"], "Metra"),
        ("A është 2 metra më i gjatë se 1 metër?", ["Po", "Jo"], "Po"),
        ("Sa metra janë 200 cm?", ["2 m", "20 m", "1 m", "3 m"], "2 m"),
        ("Çfarë është më e gjatë: 3 metra apo 250 cm?", ["3 metra", "250 cm"], "3 metra"),
        ("Sa është 1 metër + 50 cm?", ["150 cm ose 1.5 m", "100 cm", "50 cm", "200 cm"], "150 cm ose 1.5 m"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_m, 6):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Metra",
            "question_sq": q,
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"Përgjigja është: {ans}! Shkëlqyeshëm! ⭐"
        })
    
    # Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! 🎉",
        "content_sq": "Mësove të matësh me centimetra dhe metra! 1 m = 100 cm! 🏆"
    })
    
    await db.enhanced_lessons.insert_one(lesson)
    print(f"✅ Mësimi 4: {lesson['title_sq']}")


async def create_lesson_5_time():
    """Lesson 5: Time - Hours, Minutes, Seconds"""
    lesson = {
        "id": "math_klasa2_koha",
        "lesson_id": "math_klasa2_koha",
        "subject_id": "math",
        "grade": 2,
        "title_sq": "Koha - Orët, Minutat dhe Sekondat",
        "title_en": "Time - Hours, Minutes and Seconds",
        "chapter": "11",
        "difficulty": "beginner",
        "total_questions": 10,
        "estimated_time": 15,
        "objectives": [
            "• Kupto çfarë është 1 orë",
            "• Kupto çfarë është 1 minutë",
            "• Kupto çfarë është 1 sekondë"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Koha ⏰",
        "content_sq": "Koha matet me orë, minuta dhe sekonda! 1 orë = 60 minuta. 1 minutë = 60 sekonda! 🎯"
    })
    
    # Teaching: Hours and Minutes
    lesson["slides"].append({
        "id": "teach_time",
        "type": "teaching",
        "title_sq": "Orët dhe Minutat ⏰",
        "content_sq": "1 orë ka 60 minuta. Gjysëm ore ka 30 minuta. Çdo ditë ka 24 orë! ✨"
    })
    
    # Q1-10: Time
    questions_time = [
        ("Sa minuta ka 1 orë?", ["60", "50", "100", "30"], "60"),
        ("Sa sekonda ka 1 minutë?", ["60", "50", "100", "30"], "60"),
        ("Sa orë ka një ditë?", ["24", "12", "48", "36"], "24"),
        ("Sa minuta ka gjysëm ore?", ["30", "60", "15", "45"], "30"),
        ("Sa minuta janë 2 orë?", ["120", "60", "240", "90"], "120"),
        ("Çfarë është më e gjatë: 1 orë apo 50 minuta?", ["1 orë", "50 minuta"], "1 orë"),
        ("Sa sekonda janë 2 minuta?", ["120", "60", "240", "100"], "120"),
        ("Sa orë janë 180 minuta?", ["3", "2", "4", "5"], "3"),
        ("A është 90 minuta më shumë se 1 orë?", ["Po", "Jo"], "Po"),
        ("Sa minuta ka 1 orë e gjysmë?", ["90", "60", "120", "75"], "90"),
    ]
    
    for i, (q, opts, ans) in enumerate(questions_time, 1):
        shuffled_opts, _ = randomize_options(opts, ans)
        lesson["slides"].append({
            "id": f"q{i}",
            "type": "question",
            "title_sq": f"Pyetja {i}: Koha",
            "question_sq": q,
            "question_type": "multiple_choice",
            "options": shuffled_opts,
            "correct_answer": ans,
            "explanation_sq": f"Përgjigja është: {ans}! Shumë mirë! 🌟"
        })
    
    # Summary
    lesson["slides"].append({
        "id": "summary",
        "type": "summary",
        "title_sq": "Urime! 🎉",
        "content_sq": "Mësove të lexosh kohën! 1 orë = 60 min, 1 min = 60 sek! 🏆"
    })
    
    await db.enhanced_lessons.insert_one(lesson)
    print(f"✅ Mësimi 5: {lesson['title_sq']}")


async def main():
    try:
        print("=" * 70)
        print("📚 KRIJIMI I 5 MËSIMEVE TË REJA")
        print("=" * 70)
        print()
        
        await create_lesson_1_multiplication()
        await create_lesson_2_fractions()
        await create_lesson_3_geometry()
        await create_lesson_4_measurements()
        await create_lesson_5_time()
        
        print()
        print("=" * 70)
        print("🎉 5 mësime të reja u krijuan me sukses!")
        print("=" * 70)
        
        # Count total
        total = await db.enhanced_lessons.count_documents({})
        print(f"\n📊 Total mësime në databazë: {total}")
        
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
