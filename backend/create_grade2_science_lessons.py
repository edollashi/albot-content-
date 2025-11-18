"""
Krijoj mësime cilësore për Shkencë - Klasa 2
Tema: Kafshët, Bimët, Trupi i Njeriut, Uji, Stinët
"""
import asyncio
import os
import random
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")

def randomize_options(options, correct_answer):
    """Randomize option positions but return correct answer text"""
    shuffled = options.copy()
    random.shuffle(shuffled)
    return shuffled, correct_answer

async def create_science_lessons():
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    lessons = []
    
    # ========== MËSIMI 1: Kafshët Rreth Nesh ==========
    lesson1 = {
        "id": "science_klasa2_kafshet",
        "lesson_id": "science_klasa2_kafshet",
        "subject_id": "science",
        "grade": 2,
        "title_sq": "Kafshët Rreth Nesh",
        "title_en": "Animals Around Us",
        "chapter": "1",
        "difficulty": "beginner",
        "total_questions": 12,
        "estimated_time": 20,
        "objectives": [
            "• Të mësojmë për kafshët e ndryshme",
            "• Ku jetojnë kafshët",
            "• Si lëvizin kafshët",
            "• Çfarë hanë kafshët"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson1["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Mirësevini në botën e kafshëve! 🐶🐱",
        "content_sq": "Sot do të mësojmë për kafshët që jetojnë rreth nesh. Ka kafshë që jetojnë në shtëpi, në fermë, në det dhe në pyje! 🌟"
    })
    
    # Teaching: Kafshët shtëpiake
    lesson1["slides"].append({
        "id": "teach_pets",
        "type": "teaching",
        "title_sq": "Kafshët Shtëpiake 🏠",
        "content_sq": "Kafshët shtëpiake jetojnë me ne në shtëpi. Disa shembuj: qeni 🐕, macja 🐈, peshku 🐠, papagalli 🦜. Këto kafshë janë miqtë tanë!"
    })
    
    # Q1-3: Kafshët shtëpiake
    q1_opts, _ = randomize_options(["Qen", "Luan", "Elefant", "Majmun"], "Qen")
    lesson1["slides"].append({
        "id": "q1",
        "type": "question",
        "title_sq": "Pyetja 1: Kafshët Shtëpiake",
        "question_sq": "Cilën kafshë kemi në shtëpi?",
        "question_type": "multiple_choice",
        "options": q1_opts,
        "correct_answer": "Qen",
        "explanation_sq": "Qeni është kafshë shtëpiake që jeton me ne! 🐕"
    })
    
    q2_opts, _ = randomize_options(["4", "2", "6", "8"], "4")
    lesson1["slides"].append({
        "id": "q2",
        "type": "question",
        "title_sq": "Pyetja 2: Këmbët e Macës",
        "question_sq": "Sa këmbë ka macja?",
        "question_type": "multiple_choice",
        "options": q2_opts,
        "correct_answer": "4",
        "explanation_sq": "Macja ka 4 këmbë! 🐱"
    })
    
    q3_opts, _ = randomize_options(["Në ujë", "Në tokë", "Në pemë", "Në ajër"], "Në ujë")
    lesson1["slides"].append({
        "id": "q3",
        "type": "question",
        "title_sq": "Pyetja 3: Ku Jeton Peshku?",
        "question_sq": "Ku jeton peshku?",
        "question_type": "multiple_choice",
        "options": q3_opts,
        "correct_answer": "Në ujë",
        "explanation_sq": "Peshku jeton në ujë! 🐠"
    })
    
    # Teaching: Kafshët e fermës
    lesson1["slides"].append({
        "id": "teach_farm",
        "type": "teaching",
        "title_sq": "Kafshët e Fermës 🐮🐷",
        "content_sq": "Në fermë jetojnë shumë kafshë: pulëbardha 🐔, vica 🐄, derri 🐷, kali 🐴, delja 🐑. Këto kafshë na japin ushqim dhe qumësht!"
    })
    
    # Q4-6: Kafshët e fermës
    q4_opts, _ = randomize_options(["Në fermë", "Në det", "Në mal", "Në shkretëtirë"], "Në fermë")
    lesson1["slides"].append({
        "id": "q4",
        "type": "question",
        "title_sq": "Pyetja 4: Pulëbardha",
        "question_sq": "Ku jeton pulëbardha?",
        "question_type": "multiple_choice",
        "options": q4_opts,
        "correct_answer": "Në fermë",
        "explanation_sq": "Pulëbardha jeton në fermë dhe na jep vezë! 🐔"
    })
    
    q5_opts, _ = randomize_options(["Karrota", "Mish", "Peshk", "Bukë"], "Karrota")
    lesson1["slides"].append({
        "id": "q5",
        "type": "question",
        "title_sq": "Pyetja 5: Çfarë Ha Lepuri?",
        "question_sq": "Çfarë ha lepuri?",
        "question_type": "multiple_choice",
        "options": q5_opts,
        "correct_answer": "Karrota",
        "explanation_sq": "Lepuri ha karrota dhe perime të tjera! 🐰🥕"
    })
    
    # Teaching: Zogjtë
    lesson1["slides"].append({
        "id": "teach_birds",
        "type": "teaching",
        "title_sq": "Zogjtë që Fluturojnë 🦅",
        "content_sq": "Zogjtë kanë 2 krahë dhe mund të fluturojnë! Disa zogj: harabeli 🦅, pëllumbi 🕊️, zogu i vogël 🐦. Zogjtë kanë pupla dhe bëjnë vezë!"
    })
    
    # Q6-8: Zogjtë
    q6_opts, _ = randomize_options(["Zogu", "Miu", "Qeni", "Macja"], "Zogu")
    lesson1["slides"].append({
        "id": "q6",
        "type": "question",
        "title_sq": "Pyetja 6: Kush Fluturon?",
        "question_sq": "Cili fluturon?",
        "question_type": "multiple_choice",
        "options": q6_opts,
        "correct_answer": "Zogu",
        "explanation_sq": "Zogu mund të fluturojë me krahët e tij! 🦅"
    })
    
    q7_opts, _ = randomize_options(["2", "4", "6", "0"], "2")
    lesson1["slides"].append({
        "id": "q7",
        "type": "question",
        "title_sq": "Pyetja 7: Krahët e Zogut",
        "question_sq": "Sa krahë ka zogu?",
        "question_type": "multiple_choice",
        "options": q7_opts,
        "correct_answer": "2",
        "explanation_sq": "Zogu ka 2 krahë për të fluturuar! 🦅"
    })
    
    # Teaching: Si lëvizin kafshët
    lesson1["slides"].append({
        "id": "teach_movement",
        "type": "teaching",
        "title_sq": "Si Lëvizin Kafshët? 🏃",
        "content_sq": "Kafshët lëvizin në mënyra të ndryshme: qeni ecën dhe vrapön 🐕, peshku noton 🐠, zogu fluturon 🦅, gjarpri zvarritet 🐍!"
    })
    
    # Final questions
    q8_opts, _ = randomize_options(["Miu", "Pula", "Peshku", "Zogu i vogël"], "Miu")
    lesson1["slides"].append({
        "id": "q8",
        "type": "question",
        "title_sq": "Pyetja 8: Kafshë me Bisht",
        "question_sq": "Cili ka bisht të gjatë?",
        "question_type": "multiple_choice",
        "options": q8_opts,
        "correct_answer": "Miu",
        "explanation_sq": "Miu ka bisht të gjatë! 🐭"
    })
    
    # Summary
    lesson1["slides"].append({
        "id": "summary",
        "type": "teaching",
        "title_sq": "Përmbledhje 🎯",
        "content_sq": "Sot mësuam për kafshë të ndryshme: shtëpiake (qen, mace), fermë (pulë, lopë), dhe zogj që fluturojnë! Kafshët jetojnë në vende të ndryshme dhe lëvizin në mënyra të ndryshme! 🌟"
    })
    
    lessons.append(lesson1)
    
    # ========== MËSIMI 2: Bimët Rreth Nesh ==========
    lesson2 = {
        "id": "science_klasa2_bimet",
        "lesson_id": "science_klasa2_bimet",
        "subject_id": "science",
        "grade": 2,
        "title_sq": "Bimët Rreth Nesh",
        "title_en": "Plants Around Us",
        "chapter": "2",
        "difficulty": "beginner",
        "total_questions": 10,
        "estimated_time": 18,
        "objectives": [
            "• Të mësojmë për pjesët e bimëve",
            "• Si rriten bimët",
            "• Çfarë kanë nevojë bimët",
            "• Frutat dhe perimet"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson2["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Mirësevini në botën e bimëve! 🌱",
        "content_sq": "Sot do të mësojmë për bimët që na rrethojnë! Bimët janë shumë të rëndësishme për jetën tonë. Ato na japin oksigjen, ushqim dhe bukuri! 🌻"
    })
    
    # Teaching: Pjesët e bimës
    lesson2["slides"].append({
        "id": "teach_parts",
        "type": "teaching",
        "title_sq": "Pjesët e Bimës 🌿",
        "content_sq": "Bima ka 4 pjesë kryesore: rrënjët (nën tokë) 🌱, trungun/kërcellin (mban bimën), gjethet (jeshile) 🍃, dhe luleja (me ngjyra) 🌸!"
    })
    
    # Questions
    q1_opts, _ = randomize_options(["Ujë", "Lojëra", "Libra", "Televizor"], "Ujë")
    lesson2["slides"].append({
        "id": "q1",
        "type": "question",
        "title_sq": "Pyetja 1: Çfarë Duhet Bima?",
        "question_sq": "Çfarë duhet bima për të rritur?",
        "question_type": "multiple_choice",
        "options": q1_opts,
        "correct_answer": "Ujë",
        "explanation_sq": "Bimët kanë nevojë për ujë! 💧"
    })
    
    q2_opts, _ = randomize_options(["Jeshile", "Kuqe", "Blu", "Portokalli"], "Jeshile")
    lesson2["slides"].append({
        "id": "q2",
        "type": "question",
        "title_sq": "Pyetja 2: Ngjyra e Gjetheve",
        "question_sq": "Nga cili ngjyrë janë gjethet?",
        "question_type": "multiple_choice",
        "options": q2_opts,
        "correct_answer": "Jeshile",
        "explanation_sq": "Gjethet janë jeshile! 🍃"
    })
    
    # Teaching: Si rriten bimët
    lesson2["slides"].append({
        "id": "teach_growth",
        "type": "teaching",
        "title_sq": "Si Rriten Bimët? 🌱➡️🌿➡️🌳",
        "content_sq": "Bimët rriten nga fara të vogla! Fara vendoset në tokë, i jepet ujë, del nga toka një bimë e vogël, dhe pastaj rritet dhe bëhet e madhe! ☀️💧🌱"
    })
    
    q3_opts, _ = randomize_options(["Në tokë", "Në ujë të thellë", "Në ajër", "Nën shkëmb"], "Në tokë")
    lesson2["slides"].append({
        "id": "q3",
        "type": "question",
        "title_sq": "Pyetja 3: Ku Rrit Luleja?",
        "question_sq": "Ku rrit luleja?",
        "question_type": "multiple_choice",
        "options": q3_opts,
        "correct_answer": "Në tokë",
        "explanation_sq": "Luleja rritet në tokë! 🌸"
    })
    
    q4_opts, _ = randomize_options(["Thithin ujë", "Fluturojnë", "Këndojnë", "Bëjnë zhurmë"], "Thithin ujë")
    lesson2["slides"].append({
        "id": "q4",
        "type": "question",
        "title_sq": "Pyetja 4: Çfarë Bëjnë Rrënjët?",
        "question_sq": "Çfarë bëjnë rrënjët e bimës?",
        "question_type": "multiple_choice",
        "options": q4_opts,
        "correct_answer": "Thithin ujë",
        "explanation_sq": "Rrënjët thithin ujë nga toka! 🌱"
    })
    
    # Teaching: Frutat
    lesson2["slides"].append({
        "id": "teach_fruits",
        "type": "teaching",
        "title_sq": "Frutat e Shijshme 🍎🍌",
        "content_sq": "Shumë bimë na japin fruta të shijshme! Mollë 🍎, banane 🍌, portokall 🍊, qershí 🍒. Frutat janë të shëndetshme dhe të ëmbla!"
    })
    
    q5_opts, _ = randomize_options(["Mollë", "Banane", "Portokall", "Qershí"], "Mollë")
    lesson2["slides"].append({
        "id": "q5",
        "type": "question",
        "title_sq": "Pyetja 5: Pema e Mollës",
        "question_sq": "Çfarë na jep pema e mollës?",
        "question_type": "multiple_choice",
        "options": q5_opts,
        "correct_answer": "Mollë",
        "explanation_sq": "Pema e mollës na jep mollë! 🍎"
    })
    
    q6_opts, _ = randomize_options(["Dritë", "Ujë", "Tokë", "Gurë"], "Dritë")
    lesson2["slides"].append({
        "id": "q6",
        "type": "question",
        "title_sq": "Pyetja 6: Çfarë Jep Dielli?",
        "question_sq": "Çfarë jep dielli për bimët?",
        "question_type": "multiple_choice",
        "options": q6_opts,
        "correct_answer": "Dritë",
        "explanation_sq": "Dielli jep dritë dhe ngrohtësi për bimët! ☀️"
    })
    
    # Summary
    lesson2["slides"].append({
        "id": "summary",
        "type": "teaching",
        "title_sq": "Përmbledhje 🎯",
        "content_sq": "Sot mësuam për bimët! Bimët kanë rrënjë, trungu, gjethe dhe lule. Ato kanë nevojë për ujë, dritë dhe tokë për të rritur. Bimët na japin fruta të shijshme! 🌱🌻"
    })
    
    lessons.append(lesson2)
    
    # ========== MËSIMI 3: Trupi Ynë dhe Shqisat ==========
    lesson3 = {
        "id": "science_klasa2_trupi",
        "lesson_id": "science_klasa2_trupi",
        "subject_id": "science",
        "grade": 2,
        "title_sq": "Trupi Ynë dhe Shqisat",
        "title_en": "Our Body and Senses",
        "chapter": "3",
        "difficulty": "beginner",
        "total_questions": 12,
        "estimated_time": 20,
        "objectives": [
            "• Të mësojmë për pjesët e trupit",
            "• Të njohim 5 shqisat",
            "• Si funksionojnë shqisat",
            "• Kujdesi për trupin"
        ],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "is_active": True,
        "slides": []
    }
    
    # Intro
    lesson3["slides"].append({
        "id": "intro",
        "type": "teaching",
        "title_sq": "Trupi Ynë i Mrekullueshëm! 👦👧",
        "content_sq": "Sot do të mësojmë për trupin tonë dhe shqisat tona! Trupi ynë është i mrekullueshëm dhe na ndihmon çdo ditë! 🌟"
    })
    
    # Teaching: Pjesët e trupit
    lesson3["slides"].append({
        "id": "teach_body_parts",
        "type": "teaching",
        "title_sq": "Pjesët e Trupit 👤",
        "content_sq": "Trupi ynë ka shumë pjesë: koka (në krye), duart (2), këmbët (2), sytë (2), veshët (2), hunda, goja. Çdo pjesë ka një punë të rëndësishme!"
    })
    
    # Questions about body parts
    q1_opts, _ = randomize_options(["2", "1", "3", "4"], "2")
    lesson3["slides"].append({
        "id": "q1",
        "type": "question",
        "title_sq": "Pyetja 1: Sytë Tanë",
        "question_sq": "Sa sy kemi?",
        "question_type": "multiple_choice",
        "options": q1_opts,
        "correct_answer": "2",
        "explanation_sq": "Ne kemi 2 sy! 👀"
    })
    
    q2_opts, _ = randomize_options(["5", "3", "10", "2"], "5")
    lesson3["slides"].append({
        "id": "q2",
        "type": "question",
        "title_sq": "Pyetja 2: Gishtat e Dorës",
        "question_sq": "Sa gishta ka një dorë?",
        "question_type": "multiple_choice",
        "options": q2_opts,
        "correct_answer": "5",
        "explanation_sq": "Një dorë ka 5 gishta! ✋"
    })
    
    # Teaching: 5 Shqisat
    lesson3["slides"].append({
        "id": "teach_senses",
        "type": "teaching",
        "title_sq": "5 Shqisat Tona 👁️👂👃👅✋",
        "content_sq": "Kemi 5 shqisa që na ndihmojnë: 1. Të parit (sytë) 👁️, 2. Të dëgjuarit (veshët) 👂, 3. Të nuhatrit (hunda) 👃, 4. Të shijuarit (gjuha) 👅, 5. Të prekurit (duart) ✋"
    })
    
    q3_opts, _ = randomize_options(["5", "3", "7", "10"], "5")
    lesson3["slides"].append({
        "id": "q3",
        "type": "question",
        "title_sq": "Pyetja 3: Sa Shqisa Kemi?",
        "question_sq": "Sa shqisa kemi?",
        "question_type": "multiple_choice",
        "options": q3_opts,
        "correct_answer": "5",
        "explanation_sq": "Ne kemi 5 shqisa! 🌟"
    })
    
    q4_opts, _ = randomize_options(["Me sy", "Me veshë", "Me hundë", "Me gojë"], "Me sy")
    lesson3["slides"].append({
        "id": "q4",
        "type": "question",
        "title_sq": "Pyetja 4: Shqisa e Të Parit",
        "question_sq": "Me çfarë shohim?",
        "question_type": "multiple_choice",
        "options": q4_opts,
        "correct_answer": "Me sy",
        "explanation_sq": "Shohim me sy! 👁️"
    })
    
    q5_opts, _ = randomize_options(["Me veshë", "Me sy", "Me duar", "Me këmbë"], "Me veshë")
    lesson3["slides"].append({
        "id": "q5",
        "type": "question",
        "title_sq": "Pyetja 5: Shqisa e Të Dëgjuarit",
        "question_sq": "Me çfarë dëgjojmë muzikën?",
        "question_type": "multiple_choice",
        "options": q5_opts,
        "correct_answer": "Me veshë",
        "explanation_sq": "Dëgjojmë me veshë! 👂"
    })
    
    q6_opts, _ = randomize_options(["Me hundë", "Me sy", "Me veshë", "Me duar"], "Me hundë")
    lesson3["slides"].append({
        "id": "q6",
        "type": "question",
        "title_sq": "Pyetja 6: Shqisa e Të Nuhatrit",
        "question_sq": "Me çfarë nuhasim lule?",
        "question_type": "multiple_choice",
        "options": q6_opts,
        "correct_answer": "Me hundë",
        "explanation_sq": "Nuhasim me hundë! 👃🌸"
    })
    
    q7_opts, _ = randomize_options(["Me gjuhë", "Me sy", "Me hundë", "Me duar"], "Me gjuhë")
    lesson3["slides"].append({
        "id": "q7",
        "type": "question",
        "title_sq": "Pyetja 7: Shqisa e Të Shijuarit",
        "question_sq": "Me çfarë ndiejmë shijen e ëmbëlsirave?",
        "question_type": "multiple_choice",
        "options": q7_opts,
        "correct_answer": "Me gjuhë",
        "explanation_sq": "Ndiejmë shijen me gjuhë! 👅🍬"
    })
    
    # Teaching: Kujdesi për trupin
    lesson3["slides"].append({
        "id": "teach_care",
        "type": "teaching",
        "title_sq": "Kujdesi për Trupin 💪",
        "content_sq": "Duhet të kujdesemi për trupin tonë: lajmë duart, lajmë dhëmbët 2 herë në ditë, hamë ushqim të shëndetshëm, flemë mjaftueshëm, dhe luajmë jashtë! 🏃‍♂️"
    })
    
    q8_opts, _ = randomize_options(["2", "1", "3", "4"], "2")
    lesson3["slides"].append({
        "id": "q8",
        "type": "question",
        "title_sq": "Pyetja 8: Larja e Dhëmbëve",
        "question_sq": "Sa herë në ditë duhet të lajmë dhëmbët?",
        "question_type": "multiple_choice",
        "options": q8_opts,
        "correct_answer": "2",
        "explanation_sq": "Dhëmbët duhet të lahen 2 herë në ditë! 🦷"
    })
    
    # Summary
    lesson3["slides"].append({
        "id": "summary",
        "type": "teaching",
        "title_sq": "Përmbledhje 🎯",
        "content_sq": "Sot mësuam për trupin tonë dhe 5 shqisat! Kemi sy për të parë, veshë për të dëgjuar, hundë për të nuhaur, gjuhë për të shijuar dhe duar për të prekur. Duhet të kujdesemi për trupin tonë! 🌟"
    })
    
    lessons.append(lesson3)
    
    # Insert all lessons
    try:
        # Delete existing if any
        lesson_ids = [l["lesson_id"] for l in lessons]
        await db.enhanced_lessons.delete_many({"lesson_id": {"$in": lesson_ids}})
        
        # Insert new
        result = await db.enhanced_lessons.insert_many(lessons)
        print(f"✅ Created {len(result.inserted_ids)} Science lessons for Grade 2!\n")
        
        print("🔬 SHKENCË - Mësimet e Reja:")
        print("   1. Kafshët Rreth Nesh (12 slide)")
        print("   2. Bimët Rreth Nesh (10 slide)")
        print("   3. Trupi Ynë dhe Shqisat (12 slide)")
        
        print(f"\n📊 TOTAL: {len(lessons)} mësime me slide interaktive!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(create_science_lessons())
