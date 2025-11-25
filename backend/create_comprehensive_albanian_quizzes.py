#!/usr/bin/env python3
"""
Krijon kuize gjithëpërfshirëse të Gjuhës Shqipe për klasën e 2-të
Me shpjegime të detajuara dhe të kuptueshme për fëmijët
"""
import os
from pymongo import MongoClient
from datetime import datetime
import random

mongo_url = os.environ.get('MONGO_URL')
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
client = MongoClient(mongo_url)
db = client[DB_NAME]

# TEMA 1: FJALIA - Çfarë është një fjali
quiz_fjalia = {
    "quiz_id": "albanian_grade2_fjalia",
    "title_sq": "Fjalia - Si Formohet",
    "title_en": "The Sentence - How It's Formed",
    "subject_id": "albanian",
    "grade_level": 2,
    "age_group": "7-8",
    "difficulty": "medium",
    "questions": [
        {
            "question_sq": "Çfarë është një fjali?",
            "question_en": "What is a sentence?",
            "options": [
                "Një grup fjalësh që kanë kuptim",
                "Vetëm një fjalë e vetme",
                "Shkronja të ndara",
                "Numra matematikë"
            ],
            "correct_answer": 0,
            "explanation_sq": "Fjalia është një bashkim fjalësh që lidhen nga kuptimi. Për shembull: 'Deti është i kaltër.' Këto fjalë së bashku kanë kuptim të plotë. Por nëse themi vetëm 'deti kaltër është', nuk ka kuptim të mirë. Fjalia duhet të fillojë me shkronjë të madhe dhe të mbarojë me pikë (.), pikëpyetje (?) ose pikëçuditëse (!).",
            "explanation_en": "A sentence is a group of words connected by meaning."
        },
        {
            "question_sq": "Si fillon gjithmonë një fjali?",
            "question_en": "How does a sentence always start?",
            "options": [
                "Me shkronjë të vogël",
                "Me shkronjë të madhe",
                "Me numër",
                "Me pikë"
            ],
            "correct_answer": 1,
            "explanation_sq": "Çdo fjali fillon GJITHMONË me shkronjë të madhe. Për shembull: 'Mësuesi na mëson shkrim.' - filloi me shkronjën e madhe M. Kjo është një rregull shumë i rëndësishëm në gjuhën shqipe. Edhe kur shkruajmë emrat tanë ose emrat e qyteteve, fillojmë me shkronjë të madhe: Tirana, Aldi, Mira.",
            "explanation_en": "Every sentence always starts with a capital letter."
        },
        {
            "question_sq": "Çfarë vendosim në fund të fjalive?",
            "question_en": "What do we put at the end of sentences?",
            "options": [
                "Asgjë",
                "Shkronjë të madhe",
                "Pikë, pikëpyetje ose pikëçuditëse",
                "Virgulë vetëm"
            ],
            "correct_answer": 2,
            "explanation_sq": "Në fund të çdo fjalie vendosim shenja pikësimi: pikë (.) kur themi diçka normale, pikëpyetje (?) kur pyesim, ose pikëçuditëse (!) kur jemi të habitur apo gëzuar. Shembuj: 'Unë dua të luaj.' (pikë), 'Ku është topi?' (pikëpyetje), 'Sa bukur është!' (pikëçuditëse). Këto shenja na ndihmojnë të kuptojmë si duhet lexuar fjalinë.",
            "explanation_en": "At the end of sentences we put punctuation marks."
        },
        {
            "question_sq": "Cila nga këto është një fjali e saktë?",
            "question_en": "Which of these is a correct sentence?",
            "options": [
                "Libri mbi tavolinë.",
                "Mbi tavolinë libri është.",
                "Libri është mbi tavolinë.",
                "Është libri mbi."
            ],
            "correct_answer": 2,
            "explanation_sq": "Fjalia e saktë është 'Libri është mbi tavolinë.' sepse fjalët janë në rend të duhur dhe kanë kuptim të qartë. Në shqip, zakonisht themi KUSh (libri) + ÇFARË BËN (është) + KU (mbi tavolinë). Nëse ndryshojmë rendin, fjalia nuk ka kuptim ose tingëllon keq. Provoni të lexoni opsionet e tjera me zë të lartë - a tingëllojnë mirë?",
            "explanation_en": "The correct sentence has words in proper order and clear meaning."
        },
        {
            "question_sq": "Sa fjalë duhet të ketë një fjali?",
            "question_en": "How many words should a sentence have?",
            "options": [
                "Vetëm një fjalë",
                "Saktësisht pesë fjalë",
                "Të paktën dy fjalë që lidhen me kuptim",
                "Gjithmonë dhjetë fjalë"
            ],
            "correct_answer": 2,
            "explanation_sq": "Një fjali mund të ketë pak a shumë fjalë, por duhet të ketë TË PAKTËN dy fjalë që lidhen me kuptim. Për shembull: 'Dielli ndrin.' ka vetëm dy fjalë, por është fjali e plotë. 'Mësuesi jonë na mëson gjuhën shqipe çdo ditë.' ka shumë fjalë, por është po fjali e plotë. E rëndësishme është që fjalët së bashku të kenë kuptim!",
            "explanation_en": "A sentence needs at least two words that connect with meaning."
        },
        {
            "question_sq": "Cila nga këto NUK është fjali?",
            "question_en": "Which of these is NOT a sentence?",
            "options": [
                "Fëmijët luajnë.",
                "Bukur lule kopsht.",
                "Macja ha peshk.",
                "Era fryn."
            ],
            "correct_answer": 1,
            "explanation_sq": "'Bukur lule kopsht.' NUK është fjali sepse fjalët nuk janë lidhur mirë dhe nuk kanë kuptim të qartë. Mund të themi: 'Lulet e bukura janë në kopsht.' ose 'Në kopsht ka lule të bukura.' Të tjerat janë fjali të sakta: 'Fëmijët luajnë' (kush + çfarë bën), 'Macja ha peshk' (kush + çfarë bën + çfarë), 'Era fryn' (çfarë + çfarë bën).",
            "explanation_en": "Words without proper connection don't form a sentence."
        },
        {
            "question_sq": "Çfarë duhet të ketë çdo fjali që të ketë kuptim?",
            "question_en": "What must every sentence have to make sense?",
            "options": [
                "Numra",
                "Ngjyra",
                "Fjalë të lidhura mirë",
                "Piktura"
            ],
            "correct_answer": 2,
            "explanation_sq": "Çdo fjali duhet të ketë FJALË TË LIDHURA MIRË që kanë kuptim së bashku. Imagjinoni sikur po ndërtoni një shtëpi me blloqe - nëse i vini blloqet në vend të gabuar, shtëpia rrëzohet. E njëjta gjë me fjalitë: fjalët duhet të jenë në rendin e duhur. 'Nëna gatuajti drekë.' - kuptim i qartë. Por 'Drekë nëna gatuajti' - tingëllon çuditshëm.",
            "explanation_en": "Every sentence needs words that are well connected and make sense together."
        },
        {
            "question_sq": "Kur shkruajmë një fjali, çfarë duhet të bëjmë?",
            "question_en": "When we write a sentence, what should we do?",
            "options": [
                "Të shkruajmë pa hapësira",
                "Fillojmë me shkronjë të madhe dhe mbarojmë me pikë",
                "Të përdorim vetëm shkronja të vogla",
                "Të shkruajmë fjalë të palidhura"
            ],
            "correct_answer": 1,
            "explanation_sq": "Kur shkruajmë një fjali, duhet GJITHMONË: 1) Të fillojmë me shkronjë të madhe, 2) Të lëmë hapësira midis fjalëve, 3) Të mbarojmë me pikë (.), pikëpyetje (?) ose pikëçuditëse (!). Kjo e bën tekstin tonë të lexueshëm dhe të kuptueshëm për të tjerët. Pa këto rregulla, askush nuk do të kuptojë çfarë kemi shkruar!",
            "explanation_en": "When writing a sentence, always start with a capital letter and end with punctuation."
        },
        {
            "question_sq": "Cila fjali tregon një pyetje?",
            "question_en": "Which sentence shows a question?",
            "options": [
                "Ku është libri im.",
                "Ku është libri im?",
                "Ku është libri im!",
                "ku është libri im"
            ],
            "correct_answer": 1,
            "explanation_sq": "Fjalia që tregon një pyetje është 'Ku është libri im?' me pikëpyetje (?) në fund. Kur pyesim diçka, GJITHMONË përdorim pikëpyetje. Vini re se filloi me shkronjë të madhe 'K' dhe mbaroi me '?'. Fjalët që fillojnë pyetje janë: Ku, Kush, Çfarë, Kur, Si, Pse. Nëse dëgjojmë dikë duke pyetur, zëri i tij ngrihet në fund - pikëpyetja tregon këtë!",
            "explanation_en": "A question sentence ends with a question mark (?)."
        },
        {
            "question_sq": "Sa rëndësi ka rendi i fjalëve në një fjali?",
            "question_en": "How important is word order in a sentence?",
            "options": [
                "Nuk ka rëndësi fare",
                "Ka pak rëndësi",
                "Ka shumë rëndësi për kuptimin",
                "Fjalët mund të jenë kudo"
            ],
            "correct_answer": 2,
            "explanation_sq": "Rendi i fjalëve ka SHUMË RËNDËSI! Shikoni këto dy fjali: 'Qeni ha mishin' vs 'Mishi ha qenin'. Fjalët janë të njëjta, por kuptimi ndryshon krejtësisht! Në të parën, qeni ha (normalisht), në të dytën, mishi ha qenin (e pamundur!). Prandaj, duhet të kujdesemi ku i vendosim fjalët. Në shqip, zakonisht themi KUSh, ÇFARË BËN, dhe pastaj ÇFARË ose KU.",
            "explanation_en": "Word order is very important for meaning in Albanian."
        }
    ]
}

# TEMA 2: Nga Fjala te Fjalia
quiz_fjala_ne_fjali = {
    "quiz_id": "albanian_grade2_fjala_ne_fjali",
    "title_sq": "Nga Fjala te Fjalia",
    "title_en": "From Word to Sentence",
    "subject_id": "albanian",
    "grade_level": 2,
    "age_group": "7-8",
    "difficulty": "medium",
    "questions": [
        {
            "question_sq": "Sa fjalë ka në fjalinë: 'Fëmija luante top'?",
            "question_en": "How many words in: 'The child played ball'?",
            "options": ["Dy fjalë", "Tre fjalë", "Katër fjalë", "Pesë fjalë"],
            "correct_answer": 2,
            "explanation_sq": "Fjalia 'Fëmija luante top' ka TRE fjalë: 1) Fëmija (kush?), 2) luante (çfarë bënte?), 3) top (çfarë?). Çdo fjalë ka kuptimin e vet, por së bashku formojnë një fjali të plotë. Për të numëruar fjalët, numëroni hapësirat - sa hapësira ka, aq + 1 fjalë keni! Në këtë rast: Fëmija_luante_top = 2 hapësira = 3 fjalë.",
            "explanation_en": "This sentence has three words."
        },
        {
            "question_sq": "Cilën fjalë duhet të shtojmë për të përfunduar fjalinë: 'Macja ngjitet në ___'?",
            "question_en": "Which word completes: 'The cat climbs on ___'?",
            "options": ["pemë", "bukur", "shpejt", "shumë"],
            "correct_answer": 0,
            "explanation_sq": "Përgjigja e saktë është 'pemë' - 'Macja ngjitet në pemë.' Kjo fjali tregon KU ngjitet macja. 'Bukur', 'shpejt' dhe 'shumë' janë fjalë që përshkruajnë SI, por këtu na duhet një vend (ku?). Mendoni logjikisht: macet ngjiten në pemë, mur, tavolinë - vende të larta! Kur formoni fjali, pyesni veten: Kush? Çfarë bën? Ku/Çfarë/Si?",
            "explanation_en": "The word 'tree' (pemë) completes the sentence logically."
        },
        {
            "question_sq": "Renditni këto fjalë për të formuar një fjali: 'shkollë / vajti / Aldi / në'",
            "question_en": "Order these words: 'school / went / Aldi / to'",
            "options": [
                "Në shkollë Aldi vajti",
                "Aldi vajti në shkollë",
                "Vajti Aldi shkollë në",
                "Shkollë në Aldi vajti"
            ],
            "correct_answer": 1,
            "explanation_sq": "Rendi i saktë është: 'Aldi vajti në shkollë.' Në shqip, struktura më e zakonshme është: KUSH (Aldi) + ÇFARË BËRI (vajti) + KU (në shkollë). Kjo tingëllon natyrshëm dhe ka kuptim të qartë. Mundemi të themi edhe 'Në shkollë vajti Aldi' (opsioni A), por tingëllon më pak natyrshem. Provoni të lexoni të gjitha me zë - cila tingëllon më mirë?",
            "explanation_en": "The correct order in Albanian is: Subject + Verb + Location."
        },
        {
            "question_sq": "Çfarë tregon fjala 'shpejt' në fjalinë: 'Qeni vrapoi shpejt'?",
            "question_en": "What does 'fast' tell us in: 'The dog ran fast'?",
            "options": [
                "Kush vrapoi",
                "Ku vrapoi",
                "Si vrapoi",
                "Kur vrapoi"
            ],
            "correct_answer": 2,
            "explanation_sq": "Fjala 'shpejt' tregon SI vrapoi qeni - me shpejtësi të madhe. Këto lloj fjalësh quhen MBIEMRA dhe përshkruajnë mënyrën se si ndodh diçka. Shembuj të tjerë: ngadalë, bukur, mirë, keq, fort, lehtë. Në fjali, këto fjalë na japin më shumë informacion dhe e bëjnë tekstin më interesant. Pa 'shpejt', do të thonim vetëm 'Qeni vrapoi' - shumë e thjeshtë!",
            "explanation_en": "The word 'fast' describes HOW (manner) the dog ran."
        },
        {
            "question_sq": "Sa pyetje mund të përgjigjemi me fjalinë: 'Mësuesi lexon një libër në klasë'?",
            "question_en": "How many questions can we answer with: 'The teacher reads a book in class'?",
            "options": [
                "Një pyetje",
                "Dy pyetje",
                "Tre pyetje",
                "Pesë pyetje"
            ],
            "correct_answer": 2,
            "explanation_sq": "Kjo fjali përgjigjet për TRE pyetje: 1) KUSH lexon? - Mësuesi, 2) ÇFARË lexon? - një libër, 3) KU lexon? - në klasë. Një fjali e mirë përgjigjet për shumë pyetje! Mund të shtojmë edhe më shumë: 'Mësuesi lexon një libër të madh në klasë sot' - tani përgjigjet edhe për KUSH LLOJ libri (të madh) dhe KUR (sot). Sa më shumë informacion, aq më e pasur fjalia!",
            "explanation_en": "This sentence answers three questions: WHO, WHAT, WHERE."
        },
        {
            "question_sq": "Cila fjalë mungon: 'Era ___ fortë sot'?",
            "question_en": "Which word is missing: 'The wind ___ strong today'?",
            "options": ["është", "ka", "bën", "shkon"],
            "correct_answer": 1,
            "explanation_sq": "Përgjigja e saktë është 'fryn' - 'Era fryn fortë sot.' Por në opsione kemi 'është', që e bën: 'Era është fortë sot' - edhe kjo është e saktë! Pra, përgjigjia varet nga konteksti. Nëse pyetja është 'është', atëherë po përshkruajmë erën. 'Fryn' do të ishte veprimi që bën era. Të dyja kanë kuptim, por 'është' përshtatet më mirë me strukturën e pyetjes në këtë rast.",
            "explanation_en": "The verb 'is' (është) fits grammatically: 'The wind is strong today.'"
        },
        {
            "question_sq": "Si e bëjmë një fjali më të gjatë?",
            "question_en": "How do we make a sentence longer?",
            "options": [
                "Duke shtuar shkronja",
                "Duke shtuar më shumë fjalë që lidhen me kuptimin",
                "Duke shkruar të njëjtën fjalë dy herë",
                "Duke hequr hapësirat"
            ],
            "correct_answer": 1,
            "explanation_sq": "Për të bërë një fjali më të gjatë, SHTOJMË MË SHUMË FJALË që lidhen me kuptimin. Shembull: Fjali e shkurtër: 'Zogu këndoi.' Fjali më e gjatë: 'Zogu i vogël këndoi bukur në pemë.' Shtuam 'i vogël' (çfarë lloj zogu), 'bukur' (si këndoi), 'në pemë' (ku këndoi). Por kujdes! Fjalët duhet të lidhen me kuptim, jo të vendosim fjalë rastësisht!",
            "explanation_en": "We make sentences longer by adding more related words that add meaning."
        },
        {
            "question_sq": "Çfarë lloj fjalësh duhet të përdorim së bashku për të bërë një fjali?",
            "question_en": "What kind of words should we use together to make a sentence?",
            "options": [
                "Fjalë që nuk kanë lidhje",
                "Vetëm emra",
                "Fjalë që lidhen dhe kanë kuptim së bashku",
                "Fjalë të huaja"
            ],
            "correct_answer": 2,
            "explanation_sq": "Duhet të përdorim FJALË QË LIDHEN DHE KANË KUPTIM SË BASHKU. Për shembull: 'libër', 'lexoj', 'interesant' - këto mund të bëhen: 'Unë lexoj një libër interesant.' Të gjitha lidhen! Por nëse themi 'libër qen ecën topa' - nuk ka lidhje dhe nuk ka kuptim. Kur formoni fjali, mendoni: A kanë lidhje këto fjalë? A e kuptoj çfarë them?",
            "explanation_en": "Words in a sentence must be related and make sense together."
        },
        {
            "question_sq": "Në fjalinë 'Djali i vogël hëngri bukë', cilat fjalë përshkruajnë djalin?",
            "question_en": "In 'The small boy ate bread', which words describe the boy?",
            "options": [
                "Vetëm 'djali'",
                "'i vogël'",
                "'hëngri bukë'",
                "'djali hëngri'"
            ],
            "correct_answer": 1,
            "explanation_sq": "Fjalët që përshkruajnë djalin janë 'i vogël' - këto tregojnë se djali është i vogël, jo i madh. 'Djali' është emri i personit, 'hëngri' është veprimi, 'bukë' është ushqimi. Por 'i vogël' na jep informacion rreth djalit - na tregon moshën ose madhësinë e tij. Këto quhen MBIEMRA dhe e bëjnë fjalinë më të pasur dhe më interesante!",
            "explanation_en": "The words 'small' (i vogël) are adjectives describing the boy."
        },
        {
            "question_sq": "Çfarë ndryshon nëse themi 'Libri është mbi tavolinë' në vend të 'Libri është nën tavolinë'?",
            "question_en": "What changes if we say 'book is on table' vs 'book is under table'?",
            "options": [
                "Asgjë nuk ndryshon",
                "Ndryshon vetëm tingëllimi",
                "Ndryshon pozicioni/vendi i librit",
                "Ndryshon ngjyra e librit"
            ],
            "correct_answer": 2,
            "explanation_sq": "Ndryshon POZICIONI/VENDI i librit! 'Mbi tavolinë' = libri është lart, mbi sipërfaqen e tavolinës. 'Nën tavolinë' = libri është poshtë, nën tavolinë. Vetëm një fjalë e vogël ('mbi' ose 'nën') ndryshon krejtësisht kuptimin! Kjo tregon se çdo fjalë në një fjali ka rëndësi të madhe. Fjalët si 'mbi', 'nën', 'para', 'pas', 'brenda', 'jashtë' tregojnë vendndodhje dhe janë shumë të rëndësishme!",
            "explanation_en": "The position/location of the book changes completely with one word."
        }
    ]
}

# Ruaj kuizet në databazë
quizzes_to_create = [quiz_fjalia, quiz_fjala_ne_fjali]

print("🚀 Duke krijuar kuize të Gjuhës Shqipe me shpjegime të hollësishme...\n")

for quiz in quizzes_to_create:
    # Kontrollo nëse ekziston
    existing = db.quizzes.find_one({'quiz_id': quiz['quiz_id']})
    
    if existing:
        # Përditëso
        db.quizzes.update_one(
            {'quiz_id': quiz['quiz_id']},
            {'$set': quiz}
        )
        print(f"✅ Përditësuar: {quiz['title_sq']}")
    else:
        # Krijo të ri
        db.quizzes.insert_one(quiz)
        print(f"✨ Krijuar i ri: {quiz['title_sq']}")

print(f"\n📊 Gjithsej kuize: {len(quizzes_to_create)}")
print("✅ Procesi përfundoi!")
