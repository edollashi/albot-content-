#!/usr/bin/env python3
"""
Comprehensive Content Creator for ALBOT EDU
Creates Albanian lessons, Computer Science quizzes, and History quizzes
"""
import os
from pymongo import MongoClient
from uuid import uuid4

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL')
client = MongoClient(mongo_url)
db = client['albot_edu']

print("🚀 CREATING COMPREHENSIVE EDUCATIONAL CONTENT")
print("="*70)

# =============================================================================
# PART 1: ALBANIAN LESSONS (Mësimet e Gjuhës Shqipe)
# =============================================================================
print("\n📚 PART 1: Creating Albanian Lessons with Full Content...")

albanian_lessons = [
    {
        "id": str(uuid4()),
        "subject_id": "albanian",
        "grade": "2",
        "title": "Alfabeti dhe Tingujt",
        "content": [
            {
                "type": "text",
                "title": "Alfabeti Shqip",
                "text": "Alfabeti shqip ka 36 shkronja: 7 zanore dhe 29 bashkëtingëllore. Çdo shkronjë ka tingullin e saj të veçantë."
            },
            {
                "type": "image_text",
                "title": "Zanoret",
                "text": "Zanoret janë: A, E, Ë, I, O, U, Y. Ato lexohen hapur dhe qartë.",
                "image_url": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=800"
            },
            {
                "type": "example",
                "title": "Shembuj me Zanore",
                "examples": [
                    "A - Ari (mace)",
                    "E - Elb (faqe)",
                    "I - Isa (emër)",
                    "O - Ora (kohë)",
                    "U - Ura (urë)"
                ]
            },
            {
                "type": "text",
                "title": "Bashkëtingëlloret",
                "text": "Bashkëtingëlloret janë tinguj që lexohen bashkë me zanoret. Shembull: B, C, Ç, D, DH, etj."
            },
            {
                "type": "interactive",
                "title": "Ushtrim: Gjej Zanoren",
                "question": "Në fjalën 'DRITË', sa zanore ka?",
                "answer": "2 zanore (I dhe Ë)"
            },
            {
                "type": "practice",
                "title": "Praktikë",
                "instructions": "Shkruaj 5 fjalë që fillojnë me zanoren A."
            }
        ]
    },
    {
        "id": str(uuid4()),
        "subject_id": "albanian",
        "grade": "2",
        "title": "Leximi me Kuptim",
        "content": [
            {
                "type": "text",
                "title": "Çfarë është Leximi me Kuptim?",
                "text": "Leximi me kuptim nënkupton të lexosh një tekst dhe të kuptosh çfarë thotë ai. Jo vetëm të lexosh fjalët, por të kuptosh kuptimin e tyre."
            },
            {
                "type": "story",
                "title": "Tregimi: Macja dhe Miu",
                "text": "Macja Mira jetonte në një shtëpi të vogël. Një ditë, ajo pa një mi të vogël. Miu i tha: 'Mos më ha! Unë do të të ndihmoj një ditë.' Macja qeshi, por e la të shkonte. Një javë më vonë, Mira u zu në një rrjetë. Miu erdhi dhe e ndihmoi të lirohet. Macja mësoi që edhe kafshët e vogla mund të ndihmojnë."
            },
            {
                "type": "questions",
                "title": "Pyetje për Tregimin",
                "questions": [
                    "Ku jetonte Macja Mira?",
                    "Çfarë i tha miu macës?",
                    "Si e ndihmoi miu macën?",
                    "Çfarë mësoi macja?"
                ]
            },
            {
                "type": "image_text",
                "title": "Strategji Leximi",
                "text": "Për të lexuar mirë: 1) Lexo ngadalë, 2) Mendoj për kuptimin, 3) Bëj pyetje, 4) Rimëso çfarë lexove",
                "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=800"
            },
            {
                "type": "interactive",
                "title": "Ushtrim",
                "question": "Lexo fjalinë: 'Qeni luan në oborr.' Çfarë bën qeni?",
                "answer": "Luan"
            }
        ]
    },
    {
        "id": str(uuid4()),
        "subject_id": "albanian",
        "grade": "2",
        "title": "Shkrimi i Drejtë",
        "content": [
            {
                "type": "text",
                "title": "Si të Shkruajmë Saktë",
                "text": "Shkrimi i drejtë nënkupton të shkruash shkronja të qarta, fjalë të sakta dhe fjali të plota."
            },
            {
                "type": "rules",
                "title": "Rregullat e Shkrimit",
                "rules": [
                    "Çdo fjali fillon me shkronjë të madhe",
                    "Çdo fjali mbaron me pikë (.)",
                    "Emrat e njerëzve fillojnë me shkronjë të madhe",
                    "Emrat e vendeve fillojnë me shkronjë të madhe"
                ]
            },
            {
                "type": "example",
                "title": "Shembuj",
                "examples": [
                    "E saktë: Aldi shkon në shkollë.",
                    "E gabuar: aldi shkon në shkollë",
                    "E saktë: Unë jetoj në Tiranë.",
                    "E gabuar: unë jetoj në tiranë"
                ]
            },
            {
                "type": "image_text",
                "title": "Shkronja e Bukur",
                "text": "Shkruaj ngadalë dhe me kujdes. Lër hapësirë mes fjalëve. Mos nxito!",
                "image_url": "https://images.unsplash.com/photo-1455390582262-044cdead277a?w=800"
            },
            {
                "type": "practice",
                "title": "Praktikë",
                "instructions": "Shkruaj 3 fjali për familjen tënde duke përdorur rregullat e mësuara."
            }
        ]
    },
    {
        "id": str(uuid4()),
        "subject_id": "albanian",
        "grade": "2",
        "title": "Gramatika Themelore",
        "content": [
            {
                "type": "text",
                "title": "Pjesët Kryesore të Fjalisë",
                "text": "Çdo fjali ka dy pjesë kryesore: KUSH? (kryefjala) dhe ÇFARË BËN? (kallëzuesi)."
            },
            {
                "type": "example",
                "title": "Shembuj",
                "examples": [
                    "Macja ha. (KUSH? Macja. ÇFARË BËN? Ha.)",
                    "Fëmija luan. (KUSH? Fëmija. ÇFARË BËN? Luan.)",
                    "Era fryhet. (KUSH? Era. ÇFARË BËN? Fryhet.)"
                ]
            },
            {
                "type": "concept",
                "title": "Emri (Substantivi)",
                "text": "Emri tregon gjëra, njerëz, kafshë ose vende. Shembuj: qen, Aldi, shkollë, Tiranë."
            },
            {
                "type": "concept",
                "title": "Mbiemri (Adjektivi)",
                "text": "Mbiemri tregon si është diçka. Shembuj: i madh, e bukur, i kuq, e shpejtë."
            },
            {
                "type": "concept",
                "title": "Folja (Verbi)",
                "text": "Folja tregon çfarë bëhet. Shembuj: ha, pi, luan, fle, vrapoj."
            },
            {
                "type": "interactive",
                "title": "Ushtrim",
                "question": "Në fjalinë 'Qeni i madh vrapoi', cili është emri?",
                "answer": "Qeni"
            },
            {
                "type": "practice",
                "title": "Praktikë",
                "instructions": "Shkruaj 3 fjali duke përdorur: emër + mbiemër + folje."
            }
        ]
    },
    {
        "id": str(uuid4()),
        "subject_id": "albanian",
        "grade": "2",
        "title": "Letërsia për Fëmijë",
        "content": [
            {
                "type": "text",
                "title": "Çfarë është Letërsia?",
                "text": "Letërsia janë tregime, vjersha dhe përralla që lexojmë për kënaqësi dhe për të mësuar diçka të re."
            },
            {
                "type": "poem",
                "title": "Vjersha: Pranvera",
                "text": "Pranvera erdhi me lule,\nMe dritë dhe me gjelbërim.\nZogjtë këndojnë me zjarr,\nNë çdo pemë, në çdo pyll."
            },
            {
                "type": "story",
                "title": "Përralla: Lepuri dhe Breshka",
                "text": "Një herë një lepur dhe një breshkë vendosën të garonin. Lepuri ishte shumë i shpejtë dhe u tall me breshkën. Por gjatë garës, lepuri u lodh dhe ra të flinte. Breshka vazhdoi ngadalë dhe fitoi garën. Mësimi: Këmbëngulja fiton gjithmonë!"
            },
            {
                "type": "image_text",
                "title": "Llojet e Tregimeve",
                "text": "Ka tregime realiste (të vërteta), përralla (fantastike), dhe vjersha (me rimë).",
                "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=800"
            },
            {
                "type": "questions",
                "title": "Pyetje për Përrallën",
                "questions": [
                    "Kush ishin personazhet?",
                    "Çfarë ndodhi në fund?",
                    "Çfarë mësimi na jep kjo përrallë?"
                ]
            },
            {
                "type": "practice",
                "title": "Praktikë Krijuese",
                "instructions": "Shkruaj një tregim të shkurtër për një kafshë që të pëlqen."
            }
        ]
    }
]

# Insert Albanian lessons
for lesson in albanian_lessons:
    db.curriculum.update_one(
        {"title": lesson["title"], "subject_id": "albanian"},
        {"$set": lesson},
        upsert=True
    )
    print(f"   ✅ Created: {lesson['title']} ({len(lesson['content'])} slides)")

print(f"✅ Created {len(albanian_lessons)} Albanian lessons with full content!")

# =============================================================================
# PART 2: COMPUTER SCIENCE QUIZZES (Based on UK Year 2 Curriculum)
# =============================================================================
print("\n🖥️ PART 2: Creating Computer Science Quizzes...")

computer_quizzes = [
    {
        "quiz_id": "tech_grade2_computer_basics",
        "subject_id": "technology",
        "title_sq": "Bazat e Kompjuterit",
        "title_en": "Computer Basics",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "computer_literacy",
        "theme_id": "basics",
        "questions": [
            {
                "question_sq": "Çfarë përdorim për të shkruar në kompjuter?",
                "question_en": "What do we use to type on a computer?",
                "options": ["Tastiera", "Miu", "Ekrani", "Altoparlanti"],
                "correct_answer": "Tastiera",
                "explanation_sq": "Tastiera përdoret për të shkruar shkronja, numra dhe simbole në kompjuter.",
                "explanation_en": "The keyboard is used to type letters, numbers and symbols on a computer."
            },
            {
                "question_sq": "Çfarë përdorim për të lëvizur kursorin në ekran?",
                "question_en": "What do we use to move the cursor on screen?",
                "options": ["Miu", "Tastiera", "Ekrani", "Printeri"],
                "correct_answer": "Miu",
                "explanation_sq": "Miu (mouse) përdoret për të lëvizur shigjetën (kursorin) në ekran dhe për të klikuar.",
                "explanation_en": "The mouse is used to move the arrow (cursor) on screen and to click."
            },
            {
                "question_sq": "Ku shohim imazhet dhe tekstin në kompjuter?",
                "question_en": "Where do we see images and text on a computer?",
                "options": ["Në ekran", "Në tastierë", "Në mi", "Në kuti"],
                "correct_answer": "Në ekran",
                "explanation_sq": "Ekrani (monitori) tregon të gjitha imazhet, tekstin dhe ngjyrat.",
                "explanation_en": "The screen (monitor) shows all images, text and colors."
            },
            {
                "question_sq": "Si e ndezim kompjuterin?",
                "question_en": "How do we turn on the computer?",
                "options": ["Shtypim butonin e energjisë", "Shtypim tastierën", "Lëvizim miun", "Prekim ekranin"],
                "correct_answer": "Shtypim butonin e energjisë",
                "explanation_sq": "Butoni i energjisë (power button) ndez kompjuterin. Zakonisht është një simbol rrethor.",
                "explanation_en": "The power button turns on the computer. It usually has a circular symbol."
            },
            {
                "question_sq": "Çfarë është një 'file' (skedar)?",
                "question_en": "What is a file?",
                "options": ["Një dokument i ruajtur", "Një lojë", "Një kompjuter", "Një tastierë"],
                "correct_answer": "Një dokument i ruajtur",
                "explanation_sq": "Një file është një dokument, foto ose program i ruajtur në kompjuter.",
                "explanation_en": "A file is a document, photo or program saved on the computer."
            },
            {
                "question_sq": "Çfarë është një folder (dosje)?",
                "question_en": "What is a folder?",
                "options": ["Vend për të ruajtur file-t", "Një lojë", "Një foto", "Një muzikë"],
                "correct_answer": "Vend për të ruajtur file-t",
                "explanation_sq": "Një folder është si një kuti ku vendosim file-t për t'i mbajtur të organizuara.",
                "explanation_en": "A folder is like a box where we put files to keep them organized."
            },
            {
                "question_sq": "Çfarë duhet të bëjmë para se të fikemi kompjuterin?",
                "question_en": "What should we do before turning off the computer?",
                "options": ["Të ruajmë punën tonë", "Të hapim një lojë", "Të shtypim çdo tast", "Asgjë"],
                "correct_answer": "Të ruajmë punën tonë",
                "explanation_sq": "Gjithmonë duhet të ruajmë punën (save) para se të fikemi kompjuterin, që të mos e humbim atë.",
                "explanation_en": "We should always save our work before turning off the computer so we don't lose it."
            },
            {
                "question_sq": "Si e mbyllim një program që po përdorim?",
                "question_en": "How do we close a program we are using?",
                "options": ["Klikojmë X në qoshe", "Fikemi kompjuterin", "Heqim duart", "Prekim ekranin"],
                "correct_answer": "Klikojmë X në qoshe",
                "explanation_sq": "Për të mbyllur një program, klikojmë shenjën X (kryq) në qoshen e sipërme të dritares.",
                "explanation_en": "To close a program, we click the X (cross) symbol in the top corner of the window."
            }
        ]
    },
    {
        "quiz_id": "tech_grade2_internet_safety",
        "subject_id": "technology",
        "title_sq": "Siguria në Internet",
        "title_en": "Internet Safety",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "digital_citizenship",
        "theme_id": "safety",
        "questions": [
            {
                "question_sq": "A duhet t'i thuash dikujt online ku jeton ti?",
                "question_en": "Should you tell someone online where you live?",
                "options": ["Jo, asnjëherë", "Po, gjithmonë", "Vetëm nëse janë të sjellshëm", "Vetëm nëse më pëlqen"],
                "correct_answer": "Jo, asnjëherë",
                "explanation_sq": "Nuk duhet të ndajmë informacion personal (adresa, numër telefoni, shkolla) me njerëz online.",
                "explanation_en": "We should never share personal information (address, phone number, school) with people online."
            },
            {
                "question_sq": "Çfarë duhet të bësh nëse sheh diçka që të bën të ndihesh keq online?",
                "question_en": "What should you do if you see something that makes you feel bad online?",
                "options": ["Ta tregoj një të rrituri", "Ta mbaj sekret", "Ta shoh përsëri", "Ta ndaj me miqtë"],
                "correct_answer": "Ta tregoj një të rrituri",
                "explanation_sq": "Nëse sheh diçka që të shqetëson online, duhet t'ia tregosh menjëherë një prindi ose mësuesi.",
                "explanation_en": "If you see something online that worries you, you should tell a parent or teacher right away."
            },
            {
                "question_sq": "A është mirë të hapësh mesazhe nga njerëz që nuk i njeh?",
                "question_en": "Is it good to open messages from people you don't know?",
                "options": ["Jo, nuk është e sigurt", "Po, është argëtuese", "Po, gjithmonë", "Vetëm ndonjëherë"],
                "correct_answer": "Jo, nuk është e sigurt",
                "explanation_sq": "Nuk duhet të hapim mesazhe ose email nga njerëz të panjohur sepse mund të kenë viruse ose përmbajtje të keqe.",
                "explanation_en": "We shouldn't open messages or emails from strangers as they may have viruses or bad content."
            },
            {
                "question_sq": "Çfarë është një password (fjalëkalim) i mirë?",
                "question_en": "What is a good password?",
                "options": ["I gjatë dhe i vështirë për t'u hamendësuar", "Emri yt", "123456", "data e lindjes"],
                "correct_answer": "I gjatë dhe i vështirë për t'u hamendësuar",
                "explanation_sq": "Një password i mirë ka shkronja, numra dhe simbole. Nuk duhet të jetë emri ose data jote e lindjes.",
                "explanation_en": "A good password has letters, numbers and symbols. It shouldn't be your name or birthday."
            },
            {
                "question_sq": "A duhet ta ndash passwordin tënd me miqtë?",
                "question_en": "Should you share your password with friends?",
                "options": ["Jo, duhet të jetë sekret", "Po, me të gjithë", "Vetëm me miqtë e mirë", "Po, me klasën"],
                "correct_answer": "Jo, duhet të jetë sekret",
                "explanation_sq": "Passwordi duhet të mbetet sekret. Vetëm ti dhe prindërit e tu duhet ta dini.",
                "explanation_en": "Your password should stay secret. Only you and your parents should know it."
            },
            {
                "question_sq": "Sa kohë duhet të kalosh para kompjuterit çdo ditë?",
                "question_en": "How much time should you spend on the computer each day?",
                "options": ["Kohë të kufizuar me pushime", "Gjithë ditën", "10 orë", "Pa pushim"],
                "correct_answer": "Kohë të kufizuar me pushime",
                "explanation_sq": "Është e rëndësishme të bësh pushime nga ekrani. Duhet të luash jashtë, të lexosh dhe të bësh aktivitete të tjera.",
                "explanation_en": "It's important to take breaks from screens. You should play outside, read and do other activities."
            },
            {
                "question_sq": "Çfarë duhet të bësh para se të shkarkosh diçka nga interneti?",
                "question_en": "What should you do before downloading something from the internet?",
                "options": ["Pyet një të rritur", "E shkarkoj menjëherë", "E shkarkoj vetë", "Nuk pyes askënd"],
                "correct_answer": "Pyet një të rritur",
                "explanation_sq": "Para se të shkarkosh programe, lojëra ose file, duhet të pyesësh një prind ose mësues që të jetë e sigurt.",
                "explanation_en": "Before downloading programs, games or files, ask a parent or teacher to make sure it's safe."
            },
            {
                "question_sq": "A duhet të jesh i sjellshëm me të tjerët online?",
                "question_en": "Should you be kind to others online?",
                "options": ["Po, gjithmonë", "Jo, nuk ka rëndësi", "Vetëm me miqtë", "Vetëm ndonjëherë"],
                "correct_answer": "Po, gjithmonë",
                "explanation_sq": "Duhet të jemi të sjellshëm dhe të respektojmë të tjerët online, ashtu si në jetën reale.",
                "explanation_en": "We should be kind and respect others online, just like in real life."
            }
        ]
    },
    {
        "quiz_id": "tech_grade2_coding_basics",
        "subject_id": "technology",
        "title_sq": "Bazat e Programimit",
        "title_en": "Coding Basics",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "computational_thinking",
        "theme_id": "algorithms",
        "questions": [
            {
                "question_sq": "Çfarë është një algoritëm?",
                "question_en": "What is an algorithm?",
                "options": ["Hapa për të bërë diçka", "Një lojë", "Një kompjuter", "Një foto"],
                "correct_answer": "Hapa për të bërë diçka",
                "explanation_sq": "Një algoritëm është një listë hapash për të kryer një detyrë. Si një recetë gatimi!",
                "explanation_en": "An algorithm is a list of steps to complete a task. Like a cooking recipe!"
            },
            {
                "question_sq": "Nëse duam që një robot të ecë para, çfarë urdhri i japim?",
                "question_en": "If we want a robot to move forward, what command do we give?",
                "options": ["Ec përpara", "Ec prapa", "Kthehu", "Ndalo"],
                "correct_answer": "Ec përpara",
                "explanation_sq": "Urdhri 'Ec përpara' i tregon robotit të lëvizë përpara. Programimi përdor urdhëra të qarta.",
                "explanation_en": "The 'Move forward' command tells the robot to go forward. Programming uses clear commands."
            },
            {
                "question_sq": "Çfarë do të thotë 'debug' (korrigjim gabimesh)?",
                "question_en": "What does 'debug' mean?",
                "options": ["Të gjesh dhe të rregullosh gabime", "Të shkruash kod", "Të luash", "Të fshish gjithçka"],
                "correct_answer": "Të gjesh dhe të rregullosh gabime",
                "explanation_sq": "Debugging do të thotë të gjesh gabimet (bugs) në kodin tënd dhe t'i rregullosh ato.",
                "explanation_en": "Debugging means finding mistakes (bugs) in your code and fixing them."
            },
            {
                "question_sq": "Çfarë është një 'loop' (përsëritje)?",
                "question_en": "What is a loop?",
                "options": ["Një urdhër që përsëritet", "Një gabim", "Një lojë", "Një foto"],
                "correct_answer": "Një urdhër që përsëritet",
                "explanation_sq": "Një loop bën që një urdhër të përsëritet shumë herë. Si të thuash 'Hidh topin 10 herë'.",
                "explanation_en": "A loop makes a command repeat many times. Like saying 'Throw the ball 10 times'."
            },
            {
                "question_sq": "Nëse një program nuk punon siç duhet, çfarë duhet të bëjmë?",
                "question_en": "If a program doesn't work correctly, what should we do?",
                "options": ["Kontrollojmë kodin dhe e rregullojmë", "E fshijmë të gjithë", "E lëmë ashtu", "Qajmë"],
                "correct_answer": "Kontrollojmë kodin dhe e rregullojmë",
                "explanation_sq": "Kur ka gabime, duhet të shqyrtojmë kodin me kujdes, të gjejmë problemin dhe ta korrigjojmë.",
                "explanation_en": "When there are errors, we should look carefully at the code, find the problem and fix it."
            },
            {
                "question_sq": "Çfarë do të thotë 'sekuencë' në programim?",
                "question_en": "What does 'sequence' mean in coding?",
                "options": ["Urdhërat në rend të saktë", "Gabime", "Ngjyra", "Muzikë"],
                "correct_answer": "Urdhërat në rend të saktë",
                "explanation_sq": "Sekuenca është kur urdhrat ndodhin në një rend të caktuar. Rendi është i rëndësishëm!",
                "explanation_en": "A sequence is when commands happen in a certain order. Order matters!"
            },
            {
                "question_sq": "Nëse duam të bëjmë diçka vetëm nëse kushti është i vërtetë, çfarë përdorim?",
                "question_en": "If we want to do something only if a condition is true, what do we use?",
                "options": ["IF (nëse)", "LOOP (përsërit)", "STOP (ndalo)", "GO (shko)"],
                "correct_answer": "IF (nëse)",
                "explanation_sq": "Përdorim IF për të kontrolluar kushte. Shembull: IF (është shi) THEN (merr ombrellë).",
                "explanation_en": "We use IF to check conditions. Example: IF (it's raining) THEN (take umbrella)."
            },
            {
                "question_sq": "Çfarë bën një programues?",
                "question_en": "What does a programmer do?",
                "options": ["Shkruan kode për kompjuter", "Luan lojëra", "Shikon TV", "Han ushqim"],
                "correct_answer": "Shkruan kode për kompjuter",
                "explanation_sq": "Një programues shkruan kod (instruksione) që i tregojnë kompjuterit se çfarë të bëjë.",
                "explanation_en": "A programmer writes code (instructions) that tell the computer what to do."
            }
        ]
    }
]

# Insert Computer Science quizzes
for quiz in computer_quizzes:
    db.quizzes.update_one(
        {"quiz_id": quiz["quiz_id"]},
        {"$set": quiz},
        upsert=True
    )
    print(f"   ✅ Created: {quiz['title_sq']} ({len(quiz['questions'])} questions)")

print(f"✅ Created {len(computer_quizzes)} Computer Science quizzes!")

# Will continue with History quizzes in next part...
print("\n⏳ Part 3 (History quizzes) will be created next...")
print("="*70)
print("✅ PHASE 1 COMPLETE!")
