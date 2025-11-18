from pymongo import MongoClient
import os, uuid
mongo_url = os.environ.get('MONGO_URL')
client = MongoClient(mongo_url)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

quizzes = [
    {
        'quiz_id': 'albanian_grade2_reading_comprehension',
        'title_sq': 'Kuptimi i Lexuarit - Mira dhe Lulja',
        'title_en': 'Reading Comprehension - Mira and the Flower',
        'subject_id': 'albanian',
        'grade_level': 2,
        'difficulty': 'easy',
        'description_sq': 'Lexo tekstin dhe përgjigju pyetjeve',
        'description_en': 'Read the text and answer questions',
        'module_id': 'general',
        'theme_id': 'default',
        'age_group': '6-10',
        'questions': [
            {'id': str(uuid.uuid4()), 'question_sq': 'Çfarë bëri Mira në kopsht?', 'question_en': 'What did Mira do in the garden?', 'options': ['Pikturoi një lule', 'Ujiti lulet', 'Mbolli një pemë', 'Lau oborrin'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Pse ishte tharë lulja?', 'question_en': 'Why was the flower dry?', 'options': ['Kishte të ftohtë', 'Nuk kishte ujë', 'Ishte e prerë', 'Kishte rënë era'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Çfarë bëri lulja pasi Mira e ujiti?', 'question_en': 'What did the flower do after Mira watered it?', 'options': ['Ra përtokë', 'Ngriti gjethet dhe u freskua', 'U thau më shumë', 'U bë më e vogël'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Si u ndje Mira në fund të tregimit?', 'question_en': 'How did Mira feel at the end?', 'options': ['E mërzitur', 'E zemëruar', 'E gëzuar', 'E lodhur'], 'correct_answer': 2, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cili titull i përshtatet tekstit?', 'question_en': 'Which title fits the text?', 'options': ['Lulja e re', 'Dita e Miras', 'Mira dhe lulja e tharë', 'Lulet e vjeshtës'], 'correct_answer': 2, 'explanation_sq': '', 'explanation_en': ''}
        ]
    },
    {
        'quiz_id': 'albanian_grade2_grammar',
        'title_sq': 'Gramatika - Emri, Mbiemri, Folja',
        'title_en': 'Grammar - Noun, Adjective, Verb',
        'subject_id': 'albanian',
        'grade_level': 2,
        'difficulty': 'easy',
        'description_sq': 'Njihni pjesët e ligjëratës',
        'description_en': 'Learn parts of speech',
        'module_id': 'general',
        'theme_id': 'default',
        'age_group': '6-10',
        'questions': [
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila është një emër?', 'question_en': 'Which is a noun?', 'options': ['vrapoj', 'shpejt', 'top', 'tëmë'], 'correct_answer': 2, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjalë është mbiemër?', 'question_en': 'Which word is an adjective?', 'options': ['bukur', 'e vogël', 'këndoj', 'shkollë'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjalë është folje?', 'question_en': 'Which word is a verb?', 'options': ['lodër', 'i madh', 'fle', 'dritë'], 'correct_answer': 2, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cili është një përemër vetor?', 'question_en': 'Which is a personal pronoun?', 'options': ['unë', 'libra', 'shpejt', 'kore'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjali mbaron me pikëpyetje?', 'question_en': 'Which sentence ends with a question mark?', 'options': ['Më jep librin', 'Ku është çanta?', 'Sa e bukur është kjo lule', 'Sa e rëndë është!'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''}
        ]
    },
    {
        'quiz_id': 'albanian_grade2_phonetics',
        'title_sq': 'Tingujt dhe Shkronjat',
        'title_en': 'Sounds and Letters',
        'subject_id': 'albanian',
        'grade_level': 2,
        'difficulty': 'easy',
        'description_sq': 'Ndarjet në rrokje dhe tingujt',
        'description_en': 'Syllables and sounds',
        'module_id': 'general',
        'theme_id': 'default',
        'age_group': '6-10',
        'questions': [
            {'id': str(uuid.uuid4()), 'question_sq': 'Në cilën fjalë dëgjojmë tingullin "SH"?', 'question_en': 'In which word do we hear the sound "SH"?', 'options': ['këpucë', 'shishe', 'laps', 'lodër'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjalë ndahet në rrokje si ja-shë-mi?', 'question_en': 'Which word divides into syllables as ja-shë-mi?', 'options': ['jashëm', 'jashtëmi', 'jashëmi', 'jasham'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjalë është shkruar saktë?', 'question_en': 'Which word is written correctly?', 'options': ['mashtroj', 'mëshoj', 'mësuese', 'mësuesej'], 'correct_answer': 2, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjalë është shumës?', 'question_en': 'Which word is plural?', 'options': ['fëmijë', 'fëmija', 'fëmijët', 'fëmi'], 'correct_answer': 2, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjalë është zvogëluese?', 'question_en': 'Which word is diminutive?', 'options': ['dritare', 'dritëza', 'dritë', 'dritor'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''}
        ]
    },
    {
        'quiz_id': 'albanian_grade2_sentences',
        'title_sq': 'Ndërtimi i Fjalive',
        'title_en': 'Sentence Construction',
        'subject_id': 'albanian',
        'grade_level': 2,
        'difficulty': 'medium',
        'description_sq': 'Si ndërtojmë fjali të sakta',
        'description_en': 'How to build correct sentences',
        'module_id': 'general',
        'theme_id': 'default',
        'age_group': '6-10',
        'questions': [
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjali ka kuptim të plotë?', 'question_en': 'Which sentence has complete meaning?', 'options': ['Në tavolinë librat.', 'Në tavolinë janë shumë libra.', 'Tavolinë librat shumë.', 'Në libra ka tavolinë.'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Plotëso fjalinë: "Sara pi një ___ me mëngjes."', 'question_en': 'Complete the sentence: "Sara drinks a ___ in the morning."', 'options': ['pemë', 'gotë', 'kuti', 'fletore'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila fjali është e shkruar drejt?', 'question_en': 'Which sentence is written correctly?', 'options': ['Miri shkon nesër shkolë.', 'Miri shkon neser ne shkollë.', 'Miri shkon nesër në shkollë.', 'mirri shkon neshër në shkollë.'], 'correct_answer': 2, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila është e kundërta e "i gëzuar"?', 'question_en': 'What is the opposite of "happy"?', 'options': ['i bukur', 'i trishtuar', 'i lumtur', 'i qeshur'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''},
            {'id': str(uuid.uuid4()), 'question_sq': 'Cila është fjalia urdhërore?', 'question_en': 'Which is the imperative sentence?', 'options': ['Dua të lexoj një libër.', 'Lexoje librin tani!', 'A po lexon?', 'Shkolla është e madhe.'], 'correct_answer': 1, 'explanation_sq': '', 'explanation_en': ''}
        ]
    }
]

for q in quizzes:
    db.quizzes.delete_one({'quiz_id': q['quiz_id']})
    db.quizzes.insert_one(q)
    print(f"✅ {q['title_sq']}")

print(f"\n✅ Created {len(quizzes)} Albanian quizzes with 20 questions total!")
