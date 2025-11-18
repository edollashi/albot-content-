"""
Krijoj kuize për Teknologji - Klasa 2 (7-8 vjeç)
Tema: Bazat e Kompjuterit, Interneti, Siguria Online
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
import random
from datetime import datetime

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')

async def create_grade2_technology_quizzes():
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    quizzes = []
    
    # KUIZ 1: Bazat e Kompjuterit
    quizzes.append({
        "quiz_id": "tech_grade2_computer_basics",
        "title_en": "Computer Basics",
        "title_sq": "Bazat e Kompjuterit",
        "subject_id": "tech",
        "module_id": "grade2_computer",
        "theme_id": "basics",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Çfarë është kompjuteri?",
                "question_en": "What is a computer?",
                "options": ["Makinë që na ndihmon të punojmë", "Një lojë", "Një libër", "Një ushqim"],
                "correct_answer": 0,
                "explanation_sq": "Kompjuteri është një makinë që na ndihmon të bëjmë punë dhe të mësojmë",
                "explanation_en": "Computer is a machine that helps us work and learn"
            },
            {
                "question_sq": "Me çfarë shkruajmë në kompjuter?",
                "question_en": "What do we write with on computer?",
                "options": ["Me tastierë", "Me laps", "Me ngjyra", "Me shkumës"],
                "correct_answer": 0,
                "explanation_sq": "Tastiera është pjesa e kompjuterit ku shkruajmë",
                "explanation_en": "Keyboard is the part of computer where we type"
            },
            {
                "question_sq": "Çfarë përdorim për të klikuar në kompjuter?",
                "question_en": "What do we use to click on computer?",
                "options": ["Mouse (maus)", "Dorë", "Këmbë", "Hundë"],
                "correct_answer": 0,
                "explanation_sq": "Mouse (maus) përdoret për të klikuar dhe lëvizur",
                "explanation_en": "Mouse is used to click and move"
            },
            {
                "question_sq": "Ku shohim gjërat në kompjuter?",
                "question_en": "Where do we see things on computer?",
                "options": ["Në monitor (ekran)", "Në tastierë", "Në mouse", "Në printer"],
                "correct_answer": 0,
                "explanation_sq": "Monitori (ekrani) tregon të gjitha që bëjmë",
                "explanation_en": "Monitor (screen) shows everything we do"
            },
            {
                "question_sq": "Si e ndezim kompjuterin?",
                "question_en": "How do we turn on the computer?",
                "options": ["Shtypim butonin e power", "Thërrasim fort", "Tundim dorën", "Këndojmë"],
                "correct_answer": 0,
                "explanation_sq": "Butoni i power ndez dhe fik kompjuterin",
                "explanation_en": "Power button turns computer on and off"
            },
            {
                "question_sq": "Çfarë janë programet në kompjuter?",
                "question_en": "What are programs on computer?",
                "options": ["Aplikacione që bëjnë punë", "Lojëra vetëm", "Ushqime", "Libra"],
                "correct_answer": 0,
                "explanation_sq": "Programet janë aplikacione që na ndihmojnë të bëjmë gjëra",
                "explanation_en": "Programs are applications that help us do things"
            },
            {
                "question_sq": "Sa duhet të ulemi nga ekrani?",
                "question_en": "How far should we sit from the screen?",
                "options": ["Rreth 50 cm", "Shumë afër", "Në ekran", "10 metra"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të ulemi rreth 50 cm nga ekrani për sytë",
                "explanation_en": "We should sit about 50 cm from screen for our eyes"
            },
            {
                "question_sq": "Sa kohë duhet të luajmë në kompjuter?",
                "question_en": "How long should we play on computer?",
                "options": ["Jo shumë, me pushim", "Gjithë ditën", "Pa ndalur", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të bëjmë pushime shpesh për sytë dhe trupin",
                "explanation_en": "We should take breaks often for our eyes and body"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # KUIZ 2: Interneti dhe Siguria
    quizzes.append({
        "quiz_id": "tech_grade2_internet_safety",
        "title_en": "Internet and Safety",
        "title_sq": "Interneti dhe Siguria",
        "subject_id": "tech",
        "module_id": "grade2_internet",
        "theme_id": "safety",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Çfarë është interneti?",
                "question_en": "What is the internet?",
                "options": ["Rrjet kompjuterash në botë", "Një lojë", "Një libër", "Një shkollë"],
                "correct_answer": 0,
                "explanation_sq": "Interneti lidh kompjuterët në të gjithë botën",
                "explanation_en": "Internet connects computers all over the world"
            },
            {
                "question_sq": "A duhet t'i japim emrin tonë personave që nuk njohim online?",
                "question_en": "Should we give our name to strangers online?",
                "options": ["Jo, asnjëherë", "Po, gjithmonë", "Ndonjëherë", "Vetëm të premten"],
                "correct_answer": 0,
                "explanation_sq": "Nuk duhet t'u japim informacion personave që nuk njohim",
                "explanation_en": "We should not give information to strangers"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë nëse shohim diçka të keqe online?",
                "question_en": "What should we do if we see something bad online?",
                "options": ["T'i themi prindërve", "Ta fshehmë", "Ta shohim më shumë", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Gjithmonë duhet t'u themi prindërve nëse shohim diçka të keqe",
                "explanation_en": "We should always tell parents if we see something bad"
            },
            {
                "question_sq": "A është mirë të klikojmë në të gjitha linket?",
                "question_en": "Is it good to click on all links?",
                "options": ["Jo, vetëm ato të sigurta", "Po, të gjitha", "Gjithmonë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të klikojmë vetëm në linke të sigurta dhe të njohura",
                "explanation_en": "We should only click on safe and known links"
            },
            {
                "question_sq": "A duhet të ndajmë fjalëkalimin me miqtë?",
                "question_en": "Should we share password with friends?",
                "options": ["Jo, është sekret", "Po, me të gjithë", "Ndonjëherë", "Gjithmonë"],
                "correct_answer": 0,
                "explanation_sq": "Fjalëkalimi është sekret, nuk ndahet me askënd",
                "explanation_en": "Password is secret, not shared with anyone"
            },
            {
                "question_sq": "Kush duhet të jetë me ne kur përdorim internetin?",
                "question_en": "Who should be with us when we use internet?",
                "options": ["Prindërit ose mësuesit", "Askush", "Vetëm miqtë", "Të huajt"],
                "correct_answer": 0,
                "explanation_sq": "Fëmijët duhet të përdorin internetin me mbikëqyrjen e të rriturve",
                "explanation_en": "Children should use internet with adult supervision"
            },
            {
                "question_sq": "A është mirë të shkarkojmë gjëra pa pyetur prindërit?",
                "question_en": "Is it good to download things without asking parents?",
                "options": ["Jo, duhet të pyesim", "Po, çdo gjë", "Gjithmonë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të pyesim prindërit para se të shkarkojmë diçka",
                "explanation_en": "We should ask parents before downloading anything"
            },
            {
                "question_sq": "Çfarë bëjmë nëse dikush na thotë të mbajmë sekret diçka online?",
                "question_en": "What do we do if someone tells us to keep something secret online?",
                "options": ["I themi prindërve menjëherë", "E mbajmë sekret", "Harrojmë", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Sekretet e këqija duhet t'u tregojmë prindërve",
                "explanation_en": "Bad secrets should be told to parents"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # KUIZ 3: Aplikacionet dhe Lojërat
    quizzes.append({
        "quiz_id": "tech_grade2_apps_games",
        "title_en": "Apps and Games",
        "title_sq": "Aplikacionet dhe Lojërat",
        "subject_id": "tech",
        "module_id": "grade2_apps",
        "theme_id": "apps",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Çfarë janë aplikacionet (apps)?",
                "question_en": "What are apps?",
                "options": ["Programe në telefon/kompjuter", "Lojëra vetëm", "Libra", "Ushqime"],
                "correct_answer": 0,
                "explanation_sq": "Apps janë programe që bëjnë gjëra të ndryshme",
                "explanation_en": "Apps are programs that do different things"
            },
            {
                "question_sq": "Çfarë aplikacioni përdorim për të mësuar?",
                "question_en": "What app do we use for learning?",
                "options": ["Aplikacione edukative", "Vetëm lojëra", "Asnjë", "Muzikë"],
                "correct_answer": 0,
                "explanation_sq": "Ka aplikacione speciale që na ndihmojnë të mësojmë",
                "explanation_en": "There are special apps that help us learn"
            },
            {
                "question_sq": "A janë të gjitha lojërat e mira për fëmijët?",
                "question_en": "Are all games good for children?",
                "options": ["Jo, vetëm për moshën tonë", "Po, të gjitha", "Asnjë", "Gjithmonë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të luajmë vetëm lojëra të përshtatshme për moshën tonë",
                "explanation_en": "We should only play games suitable for our age"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë para se të instalojmë një lojë?",
                "question_en": "What should we do before installing a game?",
                "options": ["Të pyesim prindërit", "Ta instalojmë direkt", "Asgjë", "Ta fshijmë"],
                "correct_answer": 0,
                "explanation_sq": "Gjithmonë pyesim prindërit para se të instalojmë diçka",
                "explanation_en": "Always ask parents before installing something"
            },
            {
                "question_sq": "Sa kohë duhet të luajmë lojëra në tablet/telefon?",
                "question_en": "How long should we play games on tablet/phone?",
                "options": ["Pak kohë, me pushime", "Gjithë ditën", "Pa ndalur", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të luajmë pak kohë dhe të bëjmë pushime",
                "explanation_en": "We should play for short time and take breaks"
            },
            {
                "question_sq": "A është mirë të blejmë gjëra në lojëra pa pyetur?",
                "question_en": "Is it good to buy things in games without asking?",
                "options": ["Jo, duhet të pyesim", "Po, çdo gjë", "Gjithmonë", "Ndonjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Nuk duhet të blejmë asgjë pa pyetur prindërit",
                "explanation_en": "We should not buy anything without asking parents"
            },
            {
                "question_sq": "Çfarë bëjmë nëse një lojë na kërkon informacion personal?",
                "question_en": "What do we do if a game asks for personal information?",
                "options": ["Pyesim prindërit", "E japim menjëherë", "Vazhdojmë", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të pyesim prindërit nëse një lojë kërkon informacion",
                "explanation_en": "We should ask parents if a game asks for information"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë pas një ore në tablet?",
                "question_en": "What should we do after an hour on tablet?",
                "options": ["Të bëjmë pushim", "Të vazhdojmë", "Ta rrisim kohën", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Pas një ore duhet të bëjmë pushim për sytë",
                "explanation_en": "After an hour we should take a break for our eyes"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # KUIZ 4: Email dhe Mesazhet
    quizzes.append({
        "quiz_id": "tech_grade2_email_messages",
        "title_en": "Email and Messages",
        "title_sq": "Email dhe Mesazhet",
        "subject_id": "tech",
        "module_id": "grade2_communication",
        "theme_id": "email",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Çfarë është email?",
                "question_en": "What is email?",
                "options": ["Postë elektronike", "Një lojë", "Një ushqim", "Një libër"],
                "correct_answer": 0,
                "explanation_sq": "Email është mënyrë për të dërguar mesazhe online",
                "explanation_en": "Email is a way to send messages online"
            },
            {
                "question_sq": "A duhet të hapim email nga njerëz që nuk njohim?",
                "question_en": "Should we open emails from people we don't know?",
                "options": ["Jo, vetëm nga të njohur", "Po, të gjitha", "Gjithmonë", "Ndonjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të hapim vetëm email nga njerëz që njohim",
                "explanation_en": "We should only open emails from people we know"
            },
            {
                "question_sq": "Si duhet të shkruajmë mesazhe?",
                "question_en": "How should we write messages?",
                "options": ["Me respekt dhe mirësi", "Me sharje", "Me ofendime", "Si të duam"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të jemi të sjellshëm dhe të respektojmë të tjerët",
                "explanation_en": "We should be polite and respect others"
            },
            {
                "question_sq": "A është mirë të dërgojmë foto tona pa pyetur prindërit?",
                "question_en": "Is it good to send our photos without asking parents?",
                "options": ["Jo, duhet të pyesim", "Po, gjithmonë", "Ndonjëherë", "Çdo ditë"],
                "correct_answer": 0,
                "explanation_sq": "Nuk duhet të ndajmë foto pa pyetur prindërit",
                "explanation_en": "We should not share photos without asking parents"
            },
            {
                "question_sq": "Çfarë bëjmë nëse marrim një mesazh të keq?",
                "question_en": "What do we do if we get a bad message?",
                "options": ["I themi prindërve", "Përgjigjemi keq", "E fshehmë", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Gjithmonë i tregojmë prindërve nëse marrim mesazhe të këqija",
                "explanation_en": "Always tell parents if we get bad messages"
            },
            {
                "question_sq": "A duhet të shkruajmë me shkronja të MËDHA (CAPS)?",
                "question_en": "Should we write in CAPITAL LETTERS (CAPS)?",
                "options": ["Jo, duket si bërtitje", "Po, gjithmonë", "Çdo herë", "Vetëm në email"],
                "correct_answer": 0,
                "explanation_sq": "Shkronjat e mëdha online duken si bërtitje",
                "explanation_en": "Capital letters online look like shouting"
            },
            {
                "question_sq": "Kush duhet të dijë fjalëkalimin e email tonë?",
                "question_en": "Who should know our email password?",
                "options": ["Vetëm ne dhe prindërit", "Të gjithë", "Miqtë", "Të huajt"],
                "correct_answer": 0,
                "explanation_sq": "Fjalëkalimi duhet të jetë sekret midis nesh dhe prindërve",
                "explanation_en": "Password should be secret between us and parents"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë para se të klikojmë në një link në email?",
                "question_en": "What should we do before clicking a link in email?",
                "options": ["Të pyesim prindërit", "Ta klikojmë menjëherë", "Asgjë", "Ta fshijmë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të pyesim prindërit para se të klikojmë linke",
                "explanation_en": "We should ask parents before clicking links"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Randomize all quiz options
    for quiz in quizzes:
        for question in quiz['questions']:
            options = question['options']
            correct_idx = question['correct_answer']
            correct_text = options[correct_idx]
            random.shuffle(options)
            question['options'] = options
            question['correct_answer'] = options.index(correct_text)
    
    # Insert all quizzes
    try:
        # Delete existing
        quiz_ids = [q["quiz_id"] for q in quizzes]
        await db.quizzes.delete_many({"quiz_id": {"$in": quiz_ids}})
        
        # Insert new
        result = await db.quizzes.insert_many(quizzes)
        print(f"✅ Created {len(result.inserted_ids)} Technology quizzes for Grade 2!\n")
        
        print("💻 TEKNOLOGJI - Kuizet e Reja:")
        print("   1. Bazat e Kompjuterit (8 pyetje)")
        print("   2. Interneti dhe Siguria (8 pyetje)")
        print("   3. Aplikacionet dhe Lojërat (8 pyetje)")
        print("   4. Email dhe Mesazhet (8 pyetje)")
        
        print(f"\n📊 TOTAL: {len(quizzes)} kuize × 8 pyetje = {len(quizzes) * 8} pyetje të reja!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(create_grade2_technology_quizzes())
