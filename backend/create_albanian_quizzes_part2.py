#!/usr/bin/env python3
"""
Pjesa 2: Shkronja e Madhe, Pika, Emrat, Mbiemrat
"""
import os
from pymongo import MongoClient

mongo_url = os.environ.get('MONGO_URL')
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
client = MongoClient(mongo_url)
db = client[DB_NAME]

# TEMA 3: Shkronja e Madhe dhe Pika
quiz_shkronja_pika = {
    "quiz_id": "albanian_grade2_shkronja_pika",
    "title_sq": "Shkronja e Madhe dhe Pika",
    "title_en": "Capital Letter and Period",
    "subject_id": "albanian",
    "grade_level": 2,
    "age_group": "7-8",
    "difficulty": "easy",
    "questions": [
        {
            "question_sq": "Kur përdorim shkronjë të madhe?",
            "question_en": "When do we use a capital letter?",
            "options": [
                "Në fillim të çdo fjalie",
                "Në mes të fjalive",
                "Vetëm në fund",
                "Kurrë"
            ],
            "correct_answer": 0,
            "explanation_sq": "Shkronjën e madhe e përdorim GJITHMONË në fillim të çdo fjalie. Kjo është një rregull themeltar i shkrimit. Për shembull: 'Moti është i bukur sot.' - filloi me M të madhe. Gjithashtu përdorim shkronja të mëdha për emrat e personave (Aldi, Mira), emrat e qyteteve (Tiranë, Durrës), dhe në fillim të çdo rreshti në poezi. Shkronja e madhe tregon fillimin e diçkaje të re!",
            "explanation_en": "We always use capital letters at the start of sentences."
        },
        {
            "question_sq": "Çfarë vendosim në fund të fjalise kur themi diçka normale?",
            "question_en": "What do we put at the end when saying something normal?",
            "options": [
                "Pikëpyetje (?)",
                "Pikë (.)",
                "Pikëçuditëse (!)",
                "Asgjë"
            ],
            "correct_answer": 1,
            "explanation_sq": "Kur themi diçka normale, vendosim PIKË (.) në fund të fjalisë. Pika është si një ndalesë - tregon që fjalia ka mbaruar. Shembull: 'Unë shkova në shkollë.' - kjo është një deklaratë normale, prandaj vendosim pikë. Pika na ndihmon të dimë ku mbaron një mendim dhe fillon tjetri. Pa pikë, teksti do të ishte shumë i vështirë për t'u lexuar!",
            "explanation_en": "We use a period (.) for normal statements."
        },
        {
            "question_sq": "Cilën shenjë vendosim kur pyesim diçka?",
            "question_en": "Which mark do we use when asking?",
            "options": [
                "Pikë (.)",
                "Pikëçuditëse (!)",
                "Pikëpyetje (?)",
                "Virgulë (,)"
            ],
            "correct_answer": 2,
            "explanation_sq": "Kur pyesim diçka, vendosim PIKËPYETJE (?) në fund. Kjo shenjë tregon që po bëjmë një pyetje dhe presim një përgjigje. Shembull: 'Ku je?' - jemi duke pyetur për një vendndodhje. Fjalët që shpesh fillojnë pyetje janë: Ku, Kush, Çfarë, Si, Pse, Kur, Sa. Kur lexojmë një fjali me pikëpyetje, zëri ynë ngrihet pak në fund!",
            "explanation_en": "We use a question mark (?) when asking something."
        },
        {
            "question_sq": "Kur përdorim pikëçuditëse (!)?",
            "question_en": "When do we use an exclamation mark?",
            "options": [
                "Kur jemi të lodhur",
                "Kur jemi të habitur, të gëzuar ose bërtasim",
                "Kur themi emrin tonë",
                "Kur numërojmë"
            ],
            "correct_answer": 1,
            "explanation_sq": "Pikëçuditësen (!) e përdorim kur jemi TË HABITUR, TË GËZUAR, ose BËRTASIM. Shembuj: 'Sa bukur!' (gëzim), 'Kujdes!' (paralajmërim), 'Mos e prek!' (urdhër i fortë). Pikëçuditja tregon që fjalia ka emocione të forta. Kur e lexojmë, e themi me zë më të lartë dhe me ndjenja. Por kujdes - mos e mbipërdorni, përndryshe humbet efekti!",
            "explanation_en": "Exclamation marks show strong emotion, surprise, or shouting."
        },
        {
            "question_sq": "Cila fjali është shkruar saktë?",
            "question_en": "Which sentence is written correctly?",
            "options": [
                "libri është i bukur",
                "Libri është i bukur.",
                "libri është i bukur.",
                "Libri është i bukur"
            ],
            "correct_answer": 1,
            "explanation_sq": "Fjalia e saktë është 'Libri është i bukur.' sepse: 1) Fillon me shkronjë të madhe (L), 2) Mbaronme pikë (.). Opsioni A nuk ka shkronjë të madhe në fillim. Opsioni C ka shkronjë të vogël në fillim. Opsioni D nuk ka pikë në fund. Kur shkruani, kujtoni GJITHMONË: fillim me të madhe, fund me pikë!",
            "explanation_en": "Correct sentences start with capital letter and end with punctuation."
        },
        {
            "question_sq": "A duhet të përdorim shkronjë të madhe për emrat e personave?",
            "question_en": "Should we use capital letters for names?",
            "options": [
                "Jo, asnjëherë",
                "Po, gjithmonë",
                "Vetëm ndonjëherë",
                "Vetëm për mbiemra"
            ],
            "correct_answer": 1,
            "explanation_sq": "PO, GJITHMONË shkruajmë emrat e personave me shkronjë të madhe! Shembuj: Aldi, Mira, Genti, Sara. Kjo vlen edhe për emrat e qyteteve (Tiranë), shteteve (Shqipëri), lumenjve (Drin), maleve (Tomorr). Shkronja e madhe tregon se ky është një emër i veçantë, jo një fjalë e zakonshme. 'aldi' pa shkronjë të madhe është gabim - duhet të jetë 'Aldi'!",
            "explanation_en": "Names of people always start with capital letters."
        },
        {
            "question_sq": "Sa pika duhet të vendosim në fund të një fjalie?",
            "question_en": "How many periods at the end of a sentence?",
            "options": [
                "Asnjë",
                "Një pikë (.)",
                "Dy pika (..)",
                "Tri pika (...)"
            ],
            "correct_answer": 1,
            "explanation_sq": "Vendosim vetëm NJË PIKË (.) në fund të një fjalie normale. Jo dy (..), jo tre (...) - vetëm një! Tri pikat (...) përdoren vetëm kur lëmë diçka të pathënë ose kur do të vazhdojmë më vonë. Por në fund të një fjalie të thjeshtë, gjithmonë një pikë e vetme. Kjo është rregulli standard i shkrimit!",
            "explanation_en": "We use only ONE period at the end of a regular sentence."
        },
        {
            "question_sq": "Çfarë gabimi ka në: 'ku je ti?'",
            "question_en": "What's wrong with: 'where are you?'",
            "options": [
                "Nuk ka gabim",
                "Mungon shkronja e madhe në fillim",
                "Mungon pika në fund",
                "Fjala 'ku' është gabim"
            ],
            "correct_answer": 1,
            "explanation_sq": "Gabimi është që MUNGON SHKRONJA E MADHE në fillim! Duhet të jetë: 'Ku je ti?' me K të madhe. Edhe pse është pyetje dhe ka pikëpyetje në fund (që është mirë), fillimi i fjalisë GJITHMONË duhet të jetë me shkronjë të madhe. Ky është një gabim i shpeshtë që bëjnë fëmijët - kujtoni që ÇDO fjali fillon me të madhe, pa përjashtim!",
            "explanation_en": "The sentence is missing a capital letter at the start."
        },
        {
            "question_sq": "Cila shenjë tregon fund të mendimit?",
            "question_en": "Which mark shows end of thought?",
            "options": [
                "Virgula (,)",
                "Pika (.) ose pikëpyetja (?) ose pikëçuditja (!)",
                "Dy pika (:)",
                "Viza (-)"
            ],
            "correct_answer": 1,
            "explanation_sq": "Fundin e mendimit e tregojnë TRE SHENJAT: pika (.), pikëpyetja (?), dhe pikëçuditja (!). Këto janë shenjat që vendosen në fund të fjalive dhe tregojnë që kemi mbaruar një mendim të plotë. Shenjat e tjera si virgula (,), dy pikat (:), dhe viza (-) përdoren brenda fjalive, jo në fund. Ato ndajnë pjesë të fjalive, por nuk i mbyllin ato!",
            "explanation_en": "Period, question mark, and exclamation mark show end of thought."
        },
        {
            "question_sq": "Përse janë të rëndësishme shenjat e pikësimit?",
            "question_en": "Why is punctuation important?",
            "options": [
                "Nuk janë të rëndësishme",
                "Vetëm për zbukurim",
                "Na ndihmojnë të lexojmë dhe kuptojmë tekstin",
                "Vetëm mësuesit i përdorin"
            ],
            "correct_answer": 2,
            "explanation_sq": "Shenjat e pikësimit janë SHUMË TË RËNDËSISHME sepse na ndihmojnë të lexojmë dhe kuptojmë tekstin! Pa to, nuk do të dinim ku mbaron një fjali dhe fillon tjetra. Do të ishte sikur të lexonim pa ndalesa - shumë e vështirë! Shiko: 'UnjëdojtëluajAldiështëmikimKujetiPo' - e pamundur për t'u lexuar! Por me pikësim: 'Unë dua të luaj. Aldi është miku im. Ku je ti? Po!' - shumë më e qartë!",
            "explanation_en": "Punctuation helps us read and understand text correctly."
        }
    ]
}

# TEMA 4: EMRAT (Nouns)
quiz_emrat = {
    "quiz_id": "albanian_grade2_emrat_nouns",
    "title_sq": "Emrat - Emërtimi i Gjërave",
    "title_en": "Nouns - Naming Things",
    "subject_id": "albanian",
    "grade_level": 2,
    "age_group": "7-8",
    "difficulty": "medium",
    "questions": [
        {
            "question_sq": "Çfarë janë emrat?",
            "question_en": "What are nouns?",
            "options": [
                "Fjalë që tregojnë veprime",
                "Fjalë që emërtojnë persona, kafshë, sende ose vende",
                "Fjalë që përshkruajnë",
                "Numra"
            ],
            "correct_answer": 1,
            "explanation_sq": "Emrat janë FJALË QË EMËRTOJNË persona, kafshë, sende, ose vende. Mendojeni kështu: nëse mund ta prekni, shihni, ose përmendni, atëherë ai është një emër. Shembuj: 'tavolinë' (send), 'qen' (kafshë), 'Aldi' (person), 'shkollë' (vend). Pa emra, nuk do të mund të flisnim për asgjë! Imagjinoni të thoni: '______ është në ______' - pa emra, nuk ka kuptim!",
            "explanation_en": "Nouns are words that name people, animals, things, or places."
        },
        {
            "question_sq": "Cila nga këto është një emër?",
            "question_en": "Which of these is a noun?",
            "options": [
                "vrapon",
                "libër",
                "shpejt",
                "bukur"
            ],
            "correct_answer": 1,
            "explanation_sq": "'Libër' është emër sepse emërton një send që mund ta mbajmë dhe lexojmë. 'Vrapon' është folje (veprim), 'shpejt' dhe 'bukur' janë mbiemra (përshkruajnë). Për të njohur emrat, pyesni: 'Çfarë është kjo?' Nëse përgjigja është një send, person, kafshë ose vend, atëherë është emër. 'Çfarë është kjo? - Libër!' ✓ Emër i saktë!",
            "explanation_en": "'Book' (libër) is a noun because it names a thing."
        },
        {
            "question_sq": "Sa lloje emrash kemi?",
            "question_en": "How many types of nouns do we have?",
            "options": [
                "Një lloj",
                "Dy lloje: të zakonshëm dhe të veçantë",
                "Tre lloje",
                "Pesë lloje"
            ],
            "correct_answer": 1,
            "explanation_sq": "Kemi DY LLOJE kryesore emrash: 1) EMRA TË ZAKONSHËM - fjalë të përgjithshme si 'qen', 'djalë', 'qytet'. Këta shkruhen me shkronjë të vogël. 2) EMRA TË VEÇANTË - emra specifikë si 'Aldi', 'Tiranë', 'Drin'. Këta shkruhen GJITHMONË me shkronjë të madhe sepse janë unikë. Shembull: 'djalë' është i zakonshëm, por 'Aldi' është i veçantë - është emri i një djali specifik!",
            "explanation_en": "We have two main types: common nouns and proper nouns."
        },
        {
            "question_sq": "Cili është emër i veçantë?",
            "question_en": "Which is a proper noun?",
            "options": [
                "mace",
                "Mira",
                "shkollë",
                "lule"
            ],
            "correct_answer": 1,
            "explanation_sq": "'Mira' është emër i veçantë sepse është emri i një personi specifik. Emrat e veçantë GJITHMONË fillojnë me shkronjë të madhe. 'Mace', 'shkollë', dhe 'lule' janë emra të zakonshëm - mund të ketë shumë mace, shkolla, dhe lule, por 'Mira' është unike. Emra të tjerë të veçantë: Genti, Shqipëri, Durrës, Osum. Këta janë specialë dhe prandaj shkruhen me të madhe!",
            "explanation_en": "'Mira' is a proper noun - a specific person's name with capital letter."
        },
        {
            "question_sq": "Sa emra ka në fjalinë: 'Qeni i Aldit luante me topin në park'?",
            "question_en": "How many nouns in: 'Aldi's dog played with the ball in the park'?",
            "options": [
                "Dy emra",
                "Tre emra",
                "Katër emra",
                "Pesë emra"
            ],
            "correct_answer": 2,
            "explanation_sq": "Ka KATËR EMRA: 1) 'Qeni' (kafshë), 2) 'Aldit' (person - emër i veçantë), 3) 'topin' (send), 4) 'park' (vend). 'Luante' është folje (veprim), jo emër. 'Me' është parafjalë. Për të gjetur emrat, pyesni: KUSH? ÇFARË? KU? Përgjigjet e këtyre pyetjeve janë zakonisht emra. Vini re se 'Aldit' ka shkronjë të madhe sepse është emër i veçantë!",
            "explanation_en": "There are four nouns: dog, Aldi, ball, park."
        },
        {
            "question_sq": "Cilat fjalë janë emra në: 'Mësuesi lexon librin'?",
            "question_en": "Which words are nouns in: 'The teacher reads the book'?",
            "options": [
                "Vetëm 'mësuesi'",
                "'Mësuesi' dhe 'librin'",
                "Vetëm 'lexon'",
                "Të gjitha fjalët"
            ],
            "correct_answer": 1,
            "explanation_sq": "Emrat janë 'mësuesi' (person) dhe 'librin' (send). 'Lexon' është folje - tregon veprimin që bën mësuesi. Emrat përgjigjen për pyetjet KUSH? dhe ÇFARË? KUSH lexon? - Mësuesi. ÇFARË lexon? - Librin. Këto dy janë emra. Në çdo fjali, zakonisht kemi të paktën një emër, ndryshe nuk do të dinim për kë ose çfarë po flasim!",
            "explanation_en": "The nouns are 'teacher' and 'book' - they name who and what."
        },
        {
            "question_sq": "A është 'dashuri' një emër?",
            "question_en": "Is 'love' a noun?",
            "options": [
                "Jo, sepse nuk mund ta shohim",
                "Po, sepse emërton një ndjenjë",
                "Jo, është folje",
                "Po, por vetëm ndonjëherë"
            ],
            "correct_answer": 1,
            "explanation_sq": "PO, 'dashuri' është emër! Edhe pse nuk mund ta shohim ose prekim, ajo emërton një ndjenjë. Ka emra që emërtojnë gjëra që nuk mund t'i shohim: 'gëzim', 'trishtim', 'ëndërr', 'frikë', 'mendim'. Këta quhen EMRA TË PAPREKSHMËM - nuk mund t'i prekësh, por ekzistojnë! Kështu që emrat nuk janë vetëm gjëra që mund t'i shohim - mund të jenë edhe ndjenja, ide, apo koncepte!",
            "explanation_en": "Yes, 'love' is a noun even though we can't see it - it names a feeling."
        },
        {
            "question_sq": "Cili është emër në numrin shumës?",
            "question_en": "Which noun is plural?",
            "options": [
                "libri",
                "librat",
                "libër",
                "librësh"
            ],
            "correct_answer": 1,
            "explanation_sq": "'Librat' është në numër shumës sepse tregon më shumë se një libër. 'Libri' është njëjës (një i vetëm). Në shqip, emrat në shumës shpesh mbarojnë me -t, -ra, -e, -a. Shembuj: libër → libra, djalë → djem, vajzë → vajza, lule → lule (disa janë të pazakonta!). Kur flasim për më shumë se një gjë, emrin e vëmë në shumës. 'Tre libra' jo 'tre libër'!",
            "explanation_en": "'Books' (librat) is plural - showing more than one."
        },
        {
            "question_sq": "Përse shkruajmë 'Tiranë' me shkronjë të madhe?",
            "question_en": "Why do we write 'Tirana' with capital letter?",
            "options": [
                "Sepse është fjalë e gjatë",
                "Sepse është emër i veçantë i qytetit",
                "Sepse është në fillim të fjalisë",
                "Nuk shkruhet me të madhe"
            ],
            "correct_answer": 1,
            "explanation_sq": "Shkruajmë 'Tiranë' me shkronjë të madhe sepse është EMR I VEÇANTË - emri i kryeqytetit të Shqipërisë. TË GJITHË emrat e qyteteve, shteteve, lumenjve, maleve shkruhen me shkronjë të madhe: Durrës, Vlorë, Shkodër, Elbasan, Shqipëri, Drin, Tomorr. Këta janë emra unikë, jo të zakonshëm. 'Qytet' është i zakonshëm (shkronjë e vogël), por 'Tiranë' është e veçantë (shkronjë e madhe)!",
            "explanation_en": "'Tirana' is a proper noun - the specific name of a city."
        },
        {
            "question_sq": "Çfarë është 'emri' i diçkaje?",
            "question_en": "What is the 'name' of something?",
            "options": [
                "Një numër",
                "Një ngjyrë",
                "Fjala që përdorim për ta identifikuar atë",
                "Një pikturë"
            ],
            "correct_answer": 2,
            "explanation_sq": "Emri i diçkaje është FJALA QË PËRDORIM PËR TA IDENTIFIKUAR ATË. Kur themi 'libër', të gjithë kuptojnë se po flasim për një send me faqe ku lexojmë. Kur themi 'Aldi', të gjithë e dinë se po flasim për një djalë specifik. Emrat janë si etiketat - na lejojnë të komunikojmë dhe të kuptojmë njëri-tjetrin. Pa emra, do të tregojmë me gisht për gjithçka - shumë e vështirë!",
            "explanation_en": "A name is the word we use to identify something."
        }
    ]
}

# Ruaj kuizet
quizzes = [quiz_shkronja_pika, quiz_emrat]

print("🚀 Duke krijuar Pjesën 2 të kuizeve...\n")

for quiz in quizzes:
    existing = db.quizzes.find_one({'quiz_id': quiz['quiz_id']})
    
    if existing:
        db.quizzes.update_one(
            {'quiz_id': quiz['quiz_id']},
            {'$set': quiz}
        )
        print(f"✅ Përditësuar: {quiz['title_sq']}")
    else:
        db.quizzes.insert_one(quiz)
        print(f"✨ Krijuar i ri: {quiz['title_sq']}")

print(f"\n📊 Gjithsej kuize në këtë pjesë: {len(quizzes)}")
print("✅ Pjesa 2 përfundoi!")
