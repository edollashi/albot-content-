"""
Krijoj kuize dhe mësime për Gjuhën Shqipe - Klasa 2
Tema: Shkronjat, Tingujt, Fjalët, Leximi
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
import random
from datetime import datetime, timezone

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')

def randomize_options(options, correct_answer):
    """Randomize option positions"""
    if correct_answer in options:
        shuffled = options.copy()
        random.shuffle(shuffled)
        return shuffled, correct_answer
    # If correct_answer is index
    correct_text = options[correct_answer] if isinstance(correct_answer, int) else correct_answer
    shuffled = options.copy()
    random.shuffle(shuffled)
    new_idx = shuffled.index(correct_text)
    return shuffled, new_idx

async def create_albanian_content():
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    quizzes = []
    lessons = []
    
    # ========== KUIZET ==========
    
    # KUIZ 1: Shkronjat - Zanore dhe Bashkëtingëllore
    quizzes.append({
        "quiz_id": "albanian_grade2_letters",
        "title_en": "Letters - Vowels and Consonants",
        "title_sq": "Shkronjat - Zanore dhe Bashkëtingëllore",
        "subject_id": "albanian",
        "module_id": "grade2_basics",
        "theme_id": "letters",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Cila është zanore?",
                "question_en": "Which is a vowel?",
                "options": random.sample(["a", "b", "c", "d"], 4) if "a" not in ["b", "c", "d"] else ["a", "b", "c", "d"],
                "correct_answer": 0,
                "explanation_sq": "'a' është zanore",
                "explanation_en": "'a' is a vowel"
            },
            {
                "question_sq": "Cila është zanore?",
                "question_en": "Which is a vowel?",
                "options": ["e", "f", "g", "h"],
                "correct_answer": 0,
                "explanation_sq": "'e' është zanore",
                "explanation_en": "'e' is a vowel"
            },
            {
                "question_sq": "Cila është zanore?",
                "question_en": "Which is a vowel?",
                "options": ["i", "j", "k", "l"],
                "correct_answer": 0,
                "explanation_sq": "'i' është zanore",
                "explanation_en": "'i' is a vowel"
            },
            {
                "question_sq": "Sa zanore ka fjala 'mama'?",
                "question_en": "How many vowels in 'mama'?",
                "options": ["2", "1", "3", "4"],
                "correct_answer": 0,
                "explanation_sq": "'mama' ka 2 zanore: a, a",
                "explanation_en": "'mama' has 2 vowels: a, a"
            },
            {
                "question_sq": "Cila shkronjë vjen pas 'a' në alfabet?",
                "question_en": "Which letter comes after 'a' in alphabet?",
                "options": ["b", "c", "d", "e"],
                "correct_answer": 0,
                "explanation_sq": "Pas 'a' vjen 'b'",
                "explanation_en": "After 'a' comes 'b'"
            },
            {
                "question_sq": "Me cilën shkronjë fillon fjala 'dritare'?",
                "question_en": "With which letter does 'dritare' start?",
                "options": ["d", "r", "i", "t"],
                "correct_answer": 0,
                "explanation_sq": "'dritare' fillon me 'd'",
                "explanation_en": "'dritare' starts with 'd'"
            },
            {
                "question_sq": "Sa shkronja ka fjala 'top'?",
                "question_en": "How many letters in 'top'?",
                "options": ["3", "2", "4", "5"],
                "correct_answer": 0,
                "explanation_sq": "'top' ka 3 shkronja: t, o, p",
                "explanation_en": "'top' has 3 letters: t, o, p"
            },
            {
                "question_sq": "Cila është shkronja e madhe për 'a'?",
                "question_en": "What is the capital letter for 'a'?",
                "options": ["A", "B", "C", "D"],
                "correct_answer": 0,
                "explanation_sq": "Shkronja e madhe për 'a' është 'A'",
                "explanation_en": "The capital letter for 'a' is 'A'"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # KUIZ 2: Fjalët - Emrat
    quizzes.append({
        "quiz_id": "albanian_grade2_nouns",
        "title_en": "Words - Nouns",
        "title_sq": "Fjalët - Emrat",
        "subject_id": "albanian",
        "module_id": "grade2_grammar",
        "theme_id": "nouns",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Cili është emër?",
                "question_en": "Which is a noun?",
                "options": ["qen", "vrapoj", "i bukur", "shumë"],
                "correct_answer": 0,
                "explanation_sq": "'qen' është emër (kafshë)",
                "explanation_en": "'qen' (dog) is a noun"
            },
            {
                "question_sq": "Cili është emër?",
                "question_en": "Which is a noun?",
                "options": ["molla", "i ëmbël", "ha", "shpejt"],
                "correct_answer": 0,
                "explanation_sq": "'molla' është emër (frut)",
                "explanation_en": "'molla' (apple) is a noun"
            },
            {
                "question_sq": "Cili është emër person?",
                "question_en": "Which is a person noun?",
                "options": ["mësuese", "tavolinë", "libër", "pemë"],
                "correct_answer": 0,
                "explanation_sq": "'mësuese' është emër person",
                "explanation_en": "'mësuese' (teacher) is a person noun"
            },
            {
                "question_sq": "Cili është emër kafshë?",
                "question_en": "Which is an animal noun?",
                "options": ["mace", "tryezë", "qiell", "ujë"],
                "correct_answer": 0,
                "explanation_sq": "'mace' është emër kafshë",
                "explanation_en": "'mace' (cat) is an animal noun"
            },
            {
                "question_sq": "Cili është emër send?",
                "question_en": "Which is an object noun?",
                "options": ["libër", "qen", "nënë", "fluturoj"],
                "correct_answer": 0,
                "explanation_sq": "'libër' është emër send",
                "explanation_en": "'libër' (book) is an object noun"
            },
            {
                "question_sq": "Sa emra ka në fjalinë: 'Ana ka një top'?",
                "question_en": "How many nouns in: 'Ana ka një top'?",
                "options": ["2", "1", "3", "4"],
                "correct_answer": 0,
                "explanation_sq": "Ka 2 emra: Ana, top",
                "explanation_en": "There are 2 nouns: Ana, top"
            },
            {
                "question_sq": "Cili është emër i gjallë?",
                "question_en": "Which is a living noun?",
                "options": ["fëmijë", "gurë", "libër", "stilolaps"],
                "correct_answer": 0,
                "explanation_sq": "'fëmijë' është emër i gjallë",
                "explanation_en": "'fëmijë' (child) is a living noun"
            },
            {
                "question_sq": "Plotëso: 'Unë kam një ___.'",
                "question_en": "Complete: 'Unë kam një ___.'",
                "options": ["mik", "i mirë", "shpejt", "shumë"],
                "correct_answer": 0,
                "explanation_sq": "'mik' është emër që plotëson fjalinë",
                "explanation_en": "'mik' (friend) is a noun that completes the sentence"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # KUIZ 3: Leximi - Fjali të Thjeshta
    quizzes.append({
        "quiz_id": "albanian_grade2_reading",
        "title_en": "Reading - Simple Sentences",
        "title_sq": "Leximi - Fjali të Thjeshta",
        "subject_id": "albanian",
        "module_id": "grade2_reading",
        "theme_id": "sentences",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 10,
        "questions": [
            {
                "question_sq": "Lexo: 'Macja ha peshk.' Çfarë ha macja?",
                "question_en": "Read: 'Macja ha peshk.' What does the cat eat?",
                "options": ["Peshk", "Mish", "Qumësht", "Bukë"],
                "correct_answer": 0,
                "explanation_sq": "Macja ha peshk",
                "explanation_en": "The cat eats fish"
            },
            {
                "question_sq": "Lexo: 'Ana luan në park.' Ku luan Ana?",
                "question_en": "Read: 'Ana luan në park.' Where does Ana play?",
                "options": ["Në park", "Në shtëpi", "Në shkollë", "Në det"],
                "correct_answer": 0,
                "explanation_sq": "Ana luan në park",
                "explanation_en": "Ana plays in the park"
            },
            {
                "question_sq": "Lexo: 'Dielli ndrit në qiell.' Çfarë bën dielli?",
                "question_en": "Read: 'Dielli ndrit në qiell.' What does the sun do?",
                "options": ["Ndrit", "Bie", "Fluturon", "Këndohet"],
                "correct_answer": 0,
                "explanation_sq": "Dielli ndrit",
                "explanation_en": "The sun shines"
            },
            {
                "question_sq": "Lexo: 'Marku lexon libër.' Çfarë bën Marku?",
                "question_en": "Read: 'Marku lexon libër.' What does Mark do?",
                "options": ["Lexon", "Luan", "Fle", "Vrapön"],
                "correct_answer": 0,
                "explanation_sq": "Marku lexon libër",
                "explanation_en": "Mark reads a book"
            },
            {
                "question_sq": "Lexo: 'Luleja është e bukur.' Si është luleja?",
                "question_en": "Read: 'Luleja është e bukur.' How is the flower?",
                "options": ["E bukur", "E shëmtuar", "E madhe", "E vogël"],
                "correct_answer": 0,
                "explanation_sq": "Luleja është e bukur",
                "explanation_en": "The flower is beautiful"
            },
            {
                "question_sq": "Sa fjalë ka fjalia: 'Qeni vrapön shpejt'?",
                "question_en": "How many words in: 'Qeni vrapön shpejt'?",
                "options": ["3", "2", "4", "5"],
                "correct_answer": 0,
                "explanation_sq": "Ka 3 fjalë: Qeni, vrapön, shpejt",
                "explanation_en": "There are 3 words: Qeni, vrapön, shpejt"
            },
            {
                "question_sq": "Cila fjalë mungon? 'Unë ___ në shkollë.'",
                "question_en": "Which word is missing? 'Unë ___ në shkollë.'",
                "options": ["shkoj", "molla", "libër", "tryezë"],
                "correct_answer": 0,
                "explanation_sq": "'Unë shkoj në shkollë' është fjalia e saktë",
                "explanation_en": "'I go to school' is the correct sentence"
            },
            {
                "question_sq": "Lexo: 'Bora është e bardhë.' Çfarë ngjyre ka bora?",
                "question_en": "Read: 'Bora është e bardhë.' What color is snow?",
                "options": ["E bardhë", "E zezë", "E kuqe", "E gjelbër"],
                "correct_answer": 0,
                "explanation_sq": "Bora është e bardhë",
                "explanation_en": "Snow is white"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # KUIZ 4: Tingujt dhe Rrokjet
    quizzes.append({
        "quiz_id": "albanian_grade2_syllables",
        "title_en": "Sounds and Syllables",
        "title_sq": "Tingujt dhe Rrokjet",
        "subject_id": "albanian",
        "module_id": "grade2_basics",
        "theme_id": "syllables",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Sa rrokje ka fjala 'mama'?",
                "question_en": "How many syllables in 'mama'?",
                "options": ["2", "1", "3", "4"],
                "correct_answer": 0,
                "explanation_sq": "'ma-ma' ka 2 rrokje",
                "explanation_en": "'ma-ma' has 2 syllables"
            },
            {
                "question_sq": "Sa rrokje ka fjala 'top'?",
                "question_en": "How many syllables in 'top'?",
                "options": ["1", "2", "3", "0"],
                "correct_answer": 0,
                "explanation_sq": "'top' ka 1 rrokje",
                "explanation_en": "'top' has 1 syllable"
            },
            {
                "question_sq": "Sa rrokje ka fjala 'tavolinë'?",
                "question_en": "How many syllables in 'tavolinë'?",
                "options": ["4", "2", "3", "5"],
                "correct_answer": 0,
                "explanation_sq": "'ta-vo-li-në' ka 4 rrokje",
                "explanation_en": "'ta-vo-li-në' has 4 syllables"
            },
            {
                "question_sq": "Ndaje në rrokje: 'kali'",
                "question_en": "Divide into syllables: 'kali'",
                "options": ["ka-li", "k-ali", "kal-i", "ka-l-i"],
                "correct_answer": 0,
                "explanation_sq": "'kali' ndahet: ka-li",
                "explanation_en": "'kali' divides: ka-li"
            },
            {
                "question_sq": "Sa rrokje ka fjala 'shkollë'?",
                "question_en": "How many syllables in 'shkollë'?",
                "options": ["2", "1", "3", "4"],
                "correct_answer": 0,
                "explanation_sq": "'shko-llë' ka 2 rrokje",
                "explanation_en": "'shko-llë' has 2 syllables"
            },
            {
                "question_sq": "Cila fjalë ka 1 rrokje?",
                "question_en": "Which word has 1 syllable?",
                "options": ["det", "dritare", "tavolinë", "kopsht"],
                "correct_answer": 0,
                "explanation_sq": "'det' ka 1 rrokje",
                "explanation_en": "'det' has 1 syllable"
            },
            {
                "question_sq": "Ndaje në rrokje: 'libër'",
                "question_en": "Divide into syllables: 'libër'",
                "options": ["li-bër", "lib-ër", "l-ibër", "li-b-ër"],
                "correct_answer": 0,
                "explanation_sq": "'libër' ndahet: li-bër",
                "explanation_en": "'libër' divides: li-bër"
            },
            {
                "question_sq": "Sa rrokje ka fjala 'dritare'?",
                "question_en": "How many syllables in 'dritare'?",
                "options": ["3", "2", "4", "1"],
                "correct_answer": 0,
                "explanation_sq": "'dri-ta-re' ka 3 rrokje",
                "explanation_en": "'dri-ta-re' has 3 syllables"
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
    
    # ========== MËSIMET ==========
    
    # MËSIM 1: Shkronjat dhe Alfabeti
    lesson1 = {
        "id": "albanian_klasa2_shkronjat",
        "lesson_id": "albanian_klasa2_shkronjat",
        "subject_id": "albanian",
        "grade": 2,
        "title_sq": "Shkronjat dhe Alfabeti",
        "title_en": "Letters and Alphabet",
        "chapter": "1",
        "difficulty": "beginner",
        "total_questions": 10,
        "estimated_time": 18,
        "objectives": [
            "• Të njohim shkronjat e alfabetit shqip",
            "• Të dallojmë zanoret nga bashkëtingëlloret",
            "• Të shkruajmë shkronja të vogla dhe të mëdha",
            "• Të formojmë fjalë të thjeshta"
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
        "title_sq": "Mirësevini në Gjuhën Shqipe! 📚",
        "content_sq": "Sot do të mësojmë për shkronjat e alfabetit shqip! Alfabeti shqip ka 36 shkronja. Kjo është shumë interesante! 🌟"
    })
    
    # Teaching: Alfabeti
    lesson1["slides"].append({
        "id": "teach_alphabet",
        "type": "teaching",
        "title_sq": "Alfabeti Shqip 🔤",
        "content_sq": "Alfabeti shqip: A B C Ç D DH E Ë F G GJ H I J K L LL M N NJ O P Q R RR S SH T TH U V X XH Y Z ZH. Ka 36 shkronja gjithsej!"
    })
    
    # Question 1
    opts1, _ = randomize_options(["a", "b", "c", "d"], "a")
    lesson1["slides"].append({
        "id": "q1",
        "type": "question",
        "title_sq": "Pyetja 1: Zanore",
        "question_sq": "Cila është zanore?",
        "question_type": "multiple_choice",
        "options": opts1,
        "correct_answer": "a",
        "explanation_sq": "'a' është zanore! 🎯"
    })
    
    # Teaching: Zanoret
    lesson1["slides"].append({
        "id": "teach_vowels",
        "type": "teaching",
        "title_sq": "Zanoret 🎵",
        "content_sq": "Zanoret janë: A, E, Ë, I, O, U, Y. Ka 7 zanore në gjuhën shqipe. Zanoret janë shkronja që lexohen qartë dhe hapur!"
    })
    
    # Question 2-3
    opts2, _ = randomize_options(["e", "f", "g", "h"], "e")
    lesson1["slides"].append({
        "id": "q2",
        "type": "question",
        "title_sq": "Pyetja 2: Zanore",
        "question_sq": "Cila është zanore?",
        "question_type": "multiple_choice",
        "options": opts2,
        "correct_answer": "e",
        "explanation_sq": "'e' është zanore! 🎯"
    })
    
    opts3, _ = randomize_options(["2", "5", "7", "10"], "7")
    lesson1["slides"].append({
        "id": "q3",
        "type": "question",
        "title_sq": "Pyetja 3: Sa Zanore?",
        "question_sq": "Sa zanore ka gjuha shqipe?",
        "question_type": "multiple_choice",
        "options": opts3,
        "correct_answer": "7",
        "explanation_sq": "Gjuha shqipe ka 7 zanore: a, e, ë, i, o, u, y! 🌟"
    })
    
    # Teaching: Bashkëtingëlloret
    lesson1["slides"].append({
        "id": "teach_consonants",
        "type": "teaching",
        "title_sq": "Bashkëtingëlloret 🎸",
        "content_sq": "Bashkëtingëlloret janë të gjitha shkronjat e tjera përveç zanorev e. Shembuj: B, C, Ç, D, F, G, etj. Ka shumë bashkëtingëllore!"
    })
    
    # More questions
    opts4, _ = randomize_options(["b", "a", "e", "i"], "b")
    lesson1["slides"].append({
        "id": "q4",
        "type": "question",
        "title_sq": "Pyetja 4: Bashkëtingëllore",
        "question_sq": "Cila është bashkëtingëllore?",
        "question_type": "multiple_choice",
        "options": opts4,
        "correct_answer": "b",
        "explanation_sq": "'b' është bashkëtingëllore! 🎯"
    })
    
    # Teaching: Shkronjat e mëdha dhe të vogla
    lesson1["slides"].append({
        "id": "teach_cases",
        "type": "teaching",
        "title_sq": "Shkronja të Mëdha dhe të Vogla ⬆️⬇️",
        "content_sq": "Çdo shkronjë ka 2 forma: të vogël (a, b, c) dhe të madhe (A, B, C). Shkronjat e mëdha përdoren në fillim të fjalisë dhe emrave!"
    })
    
    opts5, _ = randomize_options(["A", "B", "C", "D"], "A")
    lesson1["slides"].append({
        "id": "q5",
        "type": "question",
        "title_sq": "Pyetja 5: Shkronja e Madhe",
        "question_sq": "Cila është shkronja e madhe për 'a'?",
        "question_type": "multiple_choice",
        "options": opts5,
        "correct_answer": "A",
        "explanation_sq": "Shkronja e madhe për 'a' është 'A'! 🎯"
    })
    
    # Summary
    lesson1["slides"].append({
        "id": "summary",
        "type": "teaching",
        "title_sq": "Përmbledhje 🎯",
        "content_sq": "Sot mësuam për alfabetin shqip me 36 shkronja! Ka 7 zanore (a, e, ë, i, o, u, y) dhe shumë bashkëtingëllore. Çdo shkronjë ka formë të vogël dhe të madhe! 🌟"
    })
    
    lessons.append(lesson1)
    
    # Insert all content
    try:
        # Delete existing
        quiz_ids = [q["quiz_id"] for q in quizzes]
        await db.quizzes.delete_many({"quiz_id": {"$in": quiz_ids}})
        
        lesson_ids = [l["lesson_id"] for l in lessons]
        await db.enhanced_lessons.delete_many({"lesson_id": {"$in": lesson_ids}})
        
        # Insert new
        if quizzes:
            result_q = await db.quizzes.insert_many(quizzes)
            print(f"✅ Created {len(result_q.inserted_ids)} Albanian quizzes for Grade 2!\n")
        
        if lessons:
            result_l = await db.enhanced_lessons.insert_many(lessons)
            print(f"✅ Created {len(result_l.inserted_ids)} Albanian lesson for Grade 2!\n")
        
        print("📚 GJUHA SHQIPE - Përmbajtja e Re:")
        print("\nKUIZET (4 kuize):")
        print("   1. Shkronjat - Zanore dhe Bashkëtingëllore (8 pyetje)")
        print("   2. Fjalët - Emrat (8 pyetje)")
        print("   3. Leximi - Fjali të Thjeshta (8 pyetje)")
        print("   4. Tingujt dhe Rrokjet (8 pyetje)")
        
        print("\nMËSIMET (1 mësim):")
        print("   1. Shkronjat dhe Alfabeti (10 slide)")
        
        print(f"\n📊 TOTAL: 4 kuize (32 pyetje) + 1 mësim (10 slide)")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(create_albanian_content())
