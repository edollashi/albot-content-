"""
Krijoj kuize shtesë të Matematikës për Klasën 2
6 kuize të reja që mbulojnë koncepte të rëndësishme
"""
from pymongo import MongoClient
import os
import uuid

mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/')
client = MongoClient(mongo_url)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Kuizet e reja
new_quizzes = [
    # KUIZ 1: Zbritja deri në 20
    {
        "quiz_id": "math_grade2_subtraction_20",
        "title_sq": "Zbritja deri në 20",
        "title_en": "Subtraction up to 20",
        "subject_id": "tech",
        "description_sq": "Ushtrime zbritjeje për numrat deri në 20",
        "description_en": "Subtraction exercises for numbers up to 20",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 15 - 7?",
                "question_en": "What is 15 - 7?",
                "options": ["8", "9", "7", "6"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 20 - 12?",
                "question_en": "What is 20 - 12?",
                "options": ["8", "9", "7", "10"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 18 - 9?",
                "question_en": "What is 18 - 9?",
                "options": ["9", "8", "10", "7"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 14 - 6?",
                "question_en": "What is 14 - 6?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Aldi kishte 17 fishekzjarre. Dha 8 shokëve. Sa i mbetën?",
                "question_en": "Aldi had 17 pencils. He gave 8 to friends. How many left?",
                "options": ["9", "8", "10", "7"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 13 - 5?",
                "question_en": "What is 13 - 5?",
                "options": ["8", "7", "9", "6"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 16 - 9?",
                "question_en": "What is 16 - 9?",
                "options": ["7", "8", "6", "9"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 19 - 11?",
                "question_en": "What is 19 - 11?",
                "options": ["8", "7", "9", "10"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 2: Numrat deri në 100
    {
        "quiz_id": "math_grade2_numbers_100",
        "title_sq": "Numrat deri në 100",
        "title_en": "Numbers up to 100",
        "subject_id": "math",
        "description_sq": "Leximi, shkrimi dhe njohja e numrave deri në 100",
        "description_en": "Reading, writing and recognizing numbers up to 100",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili numër vjen pas 49?",
                "question_en": "Which number comes after 49?",
                "options": ["50", "48", "51", "40"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili numër vjen para 71?",
                "question_en": "Which number comes before 71?",
                "options": ["70", "72", "69", "80"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 40 + 30?",
                "question_en": "What is 40 + 30?",
                "options": ["70", "60", "80", "50"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili numër është më i madh: 56 apo 65?",
                "question_en": "Which number is larger: 56 or 65?",
                "options": ["65", "56", "Janë të barabartë", "Asnjëri"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa dhjetëshe ka në numrin 80?",
                "question_en": "How many tens in the number 80?",
                "options": ["8", "0", "80", "10"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili numër është midis 67 dhe 69?",
                "question_en": "Which number is between 67 and 69?",
                "options": ["68", "70", "66", "65"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 90 - 20?",
                "question_en": "What is 90 - 20?",
                "options": ["70", "80", "60", "50"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili është numri më i vogël: 42, 24, 34, 44?",
                "question_en": "Which is the smallest number: 42, 24, 34, 44?",
                "options": ["24", "34", "42", "44"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 3: Krahasimi i numrave
    {
        "quiz_id": "math_grade2_comparison",
        "title_sq": "Krahasimi i Numrave",
        "title_en": "Comparing Numbers",
        "subject_id": "math",
        "description_sq": "Përdorimi i shenjave <, >, = për të krahasuar numrat",
        "description_en": "Using <, >, = to compare numbers",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "medium",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila shenjë duhet: 45 ___ 54?",
                "question_en": "Which sign: 45 ___ 54?",
                "options": ["<", ">", "=", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila shenjë duhet: 78 ___ 78?",
                "question_en": "Which sign: 78 ___ 78?",
                "options": ["=", "<", ">", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila shenjë duhet: 92 ___ 29?",
                "question_en": "Which sign: 92 ___ 29?",
                "options": [">", "<", "=", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila është e vërtetë?",
                "question_en": "Which is true?",
                "options": ["35 < 53", "35 > 53", "35 = 53", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është më e madhe se 40 por më e vogël se 50?",
                "question_en": "What is greater than 40 but less than 50?",
                "options": ["45", "39", "51", "40"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila shenjë duhet: 60 + 10 ___ 80 - 10?",
                "question_en": "Which sign: 60 + 10 ___ 80 - 10?",
                "options": ["=", "<", ">", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Renditi nga i vogël te i madh: 67, 76, 57",
                "question_en": "Order from smallest to largest: 67, 76, 57",
                "options": ["57, 67, 76", "76, 67, 57", "67, 57, 76", "57, 76, 67"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila shenjë duhet: 100 ___ 99?",
                "question_en": "Which sign: 100 ___ 99?",
                "options": [">", "<", "=", "Asnjë"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 4: Problemet e thjeshta
    {
        "quiz_id": "math_grade2_word_problems",
        "title_sq": "Problemet e Thjeshta",
        "title_en": "Simple Word Problems",
        "subject_id": "math",
        "description_sq": "Zgjidhja e problemeve me një veprim",
        "description_en": "Solving one-step word problems",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "medium",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Aldi ka 12 topa. Shoku i jep edhe 5 topa. Sa topa ka tani Aldi?",
                "question_en": "Aldi has 12 balls. Friend gives 5 more. How many balls now?",
                "options": ["17", "7", "16", "18"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në klasë ka 8 djem dhe 10 vajza. Sa fëmijë ka gjithsej?",
                "question_en": "In class: 8 boys and 10 girls. How many children total?",
                "options": ["18", "2", "17", "19"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Amela kishte 20 bonbone. Hëngri 7. Sa i mbetën?",
                "question_en": "Amela had 20 candies. Ate 7. How many left?",
                "options": ["13", "27", "14", "12"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Një libër kushton 15 lekë. Dy libra sa kushtojnë?",
                "question_en": "One book costs 15 lek. Two books cost?",
                "options": ["30 lekë", "15 lekë", "45 lekë", "20 lekë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në pemë ka 14 mollë. Bie era dhe rrëzohen 6. Sa mollë mbeten në pemë?",
                "question_en": "Tree has 14 apples. Wind blows 6 down. How many left on tree?",
                "options": ["8", "20", "9", "7"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Mësuesja ka 3 kuti me nga 6 ngjyra. Sa ngjyra ka gjithsej?",
                "question_en": "Teacher has 3 boxes with 6 crayons each. Total crayons?",
                "options": ["18", "9", "12", "15"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Aria lexoi 11 faqe të librit në mëngjes dhe 9 faqe në mbrëmje. Sa faqe lexoi gjithsej?",
                "question_en": "Aria read 11 pages morning, 9 pages evening. Total pages?",
                "options": ["20", "2", "19", "21"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Një tufë ka 10 lule. Sa lule ka në 4 tufa?",
                "question_en": "One bunch has 10 flowers. How many in 4 bunches?",
                "options": ["40", "14", "30", "50"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 5: Shumëzimi me 2, 5, 10
    {
        "quiz_id": "math_grade2_multiplication",
        "title_sq": "Shumëzimi me 2, 5, 10",
        "title_en": "Multiplication by 2, 5, 10",
        "subject_id": "math",
        "description_sq": "Hyrje në tabelat e shumëzimit",
        "description_en": "Introduction to multiplication tables",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "medium",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 2 × 5?",
                "question_en": "What is 2 × 5?",
                "options": ["10", "7", "12", "8"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 5 × 4?",
                "question_en": "What is 5 × 4?",
                "options": ["20", "9", "25", "15"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 10 × 3?",
                "question_en": "What is 10 × 3?",
                "options": ["30", "13", "20", "40"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 2 × 7?",
                "question_en": "What is 2 × 7?",
                "options": ["14", "9", "12", "16"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Nëse kam 5 grupe me nga 6 lapsa, sa lapsa kam gjithsej?",
                "question_en": "If I have 5 groups of 6 pencils, how many total?",
                "options": ["30", "11", "25", "35"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 10 × 7?",
                "question_en": "What is 10 × 7?",
                "options": ["70", "17", "80", "60"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 2 × 9?",
                "question_en": "What is 2 × 9?",
                "options": ["18", "11", "16", "20"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa është 5 × 8?",
                "question_en": "What is 5 × 8?",
                "options": ["40", "13", "35", "45"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 6: Matja dhe Njësitë
    {
        "quiz_id": "math_grade2_measurement",
        "title_sq": "Matja dhe Njësitë",
        "title_en": "Measurement and Units",
        "subject_id": "math",
        "description_sq": "Njësitë e gjatësisë, peshës dhe kohës",
        "description_en": "Units of length, weight and time",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "medium",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë matim gjatësinë e lapsi?",
                "question_en": "What do we measure pencil length with?",
                "options": ["Centimetra (cm)", "Kilogram (kg)", "Litra (L)", "Minuta"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa centimetra ka në 1 metër?",
                "question_en": "How many centimeters in 1 meter?",
                "options": ["100 cm", "10 cm", "1000 cm", "50 cm"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë matim peshën e mollës?",
                "question_en": "What do we measure apple weight with?",
                "options": ["Gram ose kilogram", "Centimetra", "Litra", "Metra"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa minuta ka në 1 orë?",
                "question_en": "How many minutes in 1 hour?",
                "options": ["60 minuta", "30 minuta", "100 minuta", "24 minuta"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila është më e gjatë: 1 metër apo 50 centimetra?",
                "question_en": "Which is longer: 1 meter or 50 centimeters?",
                "options": ["1 metër", "50 centimetra", "Janë të barabarta", "S'dihet"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa orë ka në një ditë?",
                "question_en": "How many hours in a day?",
                "options": ["24 orë", "12 orë", "48 orë", "60 orë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila është më e rëndë: 1 kilogram ose 500 gram?",
                "question_en": "Which is heavier: 1 kilogram or 500 grams?",
                "options": ["1 kilogram", "500 gram", "Janë të barabarta", "S'dihet"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë matim lartësinë e një personi?",
                "question_en": "What do we measure person's height with?",
                "options": ["Centimetra ose metra", "Kilogram", "Litra", "Minuta"],
                "correct_answer": 0
            }
        ]
    }
]

# Fshi kuizet e vjetra (nëse ekzistojnë)
quiz_ids = [q["quiz_id"] for q in new_quizzes]
db.quizzes.delete_many({"quiz_id": {"$in": quiz_ids}})

# Fut kuizet e reja
result = db.quizzes.insert_many(new_quizzes)

print(f"✅ U krijuan {len(result.inserted_ids)} kuize të reja MATEMATIKË për Klasën 2!")
print("\n📚 Kuizet e reja:")
for quiz in new_quizzes:
    print(f"  • {quiz['title_sq']} ({len(quiz['questions'])} pyetje)")

print(f"\n📊 TOTAL: {sum(len(q['questions']) for q in new_quizzes)} pyetje të reja!")
