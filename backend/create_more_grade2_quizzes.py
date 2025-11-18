"""
Krijoj më shumë kuize për Klasën 2 (7-8 vjeç)
5 kuize Matematikë + 5 kuize Shkencë
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from datetime import datetime

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')

async def create_more_grade2_quizzes():
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    quizzes = []
    
    # ==================== MATEMATIKË ====================
    
    # Kuiz 1: Numrat Tek dhe Çift
    quizzes.append({
        "quiz_id": "math_grade2_odd_even",
        "title_en": "Odd and Even Numbers",
        "title_sq": "Numrat Tek dhe Çift",
        "subject_id": "math",
        "module_id": "grade2_numbers",
        "theme_id": "odd_even",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Cili është numër çift?",
                "question_en": "Which is an even number?",
                "options": ["4", "3", "5", "7"],
                "correct_answer": 0,
                "explanation_sq": "4 është numër çift (ndahet me 2)",
                "explanation_en": "4 is an even number (divisible by 2)"
            },
            {
                "question_sq": "Cili është numër tek?",
                "question_en": "Which is an odd number?",
                "options": ["5", "2", "4", "6"],
                "correct_answer": 0,
                "explanation_sq": "5 është numër tek (nuk ndahet me 2)",
                "explanation_en": "5 is an odd number (not divisible by 2)"
            },
            {
                "question_sq": "A është 8 numër çift?",
                "question_en": "Is 8 an even number?",
                "options": ["Po", "Jo", "Ndonjëherë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Po, 8 është numër çift",
                "explanation_en": "Yes, 8 is an even number"
            },
            {
                "question_sq": "Cili është numër çift?",
                "question_en": "Which is an even number?",
                "options": ["10", "11", "13", "15"],
                "correct_answer": 0,
                "explanation_sq": "10 është numër çift",
                "explanation_en": "10 is an even number"
            },
            {
                "question_sq": "A është 7 numër tek?",
                "question_en": "Is 7 an odd number?",
                "options": ["Po", "Jo", "Ndonjëherë", "Nuk e di"],
                "correct_answer": 0,
                "explanation_sq": "Po, 7 është numër tek",
                "explanation_en": "Yes, 7 is an odd number"
            },
            {
                "question_sq": "Cili numër vjen pas 6 dhe është tek?",
                "question_en": "Which number comes after 6 and is odd?",
                "options": ["7", "8", "5", "6"],
                "correct_answer": 0,
                "explanation_sq": "7 vjen pas 6 dhe është numër tek",
                "explanation_en": "7 comes after 6 and is odd"
            },
            {
                "question_sq": "Sa numra çift ka nga 1 deri në 10?",
                "question_en": "How many even numbers are there from 1 to 10?",
                "options": ["5", "4", "6", "3"],
                "correct_answer": 0,
                "explanation_sq": "Ka 5 numra çift: 2, 4, 6, 8, 10",
                "explanation_en": "There are 5 even numbers: 2, 4, 6, 8, 10"
            },
            {
                "question_sq": "Cili është numër tek?",
                "question_en": "Which is an odd number?",
                "options": ["9", "12", "14", "16"],
                "correct_answer": 0,
                "explanation_sq": "9 është numër tek",
                "explanation_en": "9 is an odd number"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 2: Krahasimi i Numrave
    quizzes.append({
        "quiz_id": "math_grade2_compare",
        "title_en": "Comparing Numbers",
        "title_sq": "Krahasimi i Numrave",
        "subject_id": "math",
        "module_id": "grade2_numbers",
        "theme_id": "comparison",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Cili numër është më i madh: 5 apo 8?",
                "question_en": "Which number is bigger: 5 or 8?",
                "options": ["8", "5", "Të dy janë të barabartë", "Asnjëri"],
                "correct_answer": 0,
                "explanation_sq": "8 është më i madh se 5",
                "explanation_en": "8 is bigger than 5"
            },
            {
                "question_sq": "Cili numër është më i vogël: 12 apo 9?",
                "question_en": "Which number is smaller: 12 or 9?",
                "options": ["9", "12", "Të dy janë të barabartë", "Asnjëri"],
                "correct_answer": 0,
                "explanation_sq": "9 është më i vogël se 12",
                "explanation_en": "9 is smaller than 12"
            },
            {
                "question_sq": "A është 15 më i madh se 10?",
                "question_en": "Is 15 bigger than 10?",
                "options": ["Po", "Jo", "Janë të barabartë", "Nuk e di"],
                "correct_answer": 0,
                "explanation_sq": "Po, 15 është më i madh se 10",
                "explanation_en": "Yes, 15 is bigger than 10"
            },
            {
                "question_sq": "Cili është më i madh: 20 apo 25?",
                "question_en": "Which is bigger: 20 or 25?",
                "options": ["25", "20", "Të dy janë të barabartë", "Nuk dihet"],
                "correct_answer": 0,
                "explanation_sq": "25 është më i madh se 20",
                "explanation_en": "25 is bigger than 20"
            },
            {
                "question_sq": "Vendos shenjën e duhur: 7 ___ 7",
                "question_en": "Put the correct sign: 7 ___ 7",
                "options": ["=", ">", "<", "+"],
                "correct_answer": 0,
                "explanation_sq": "7 = 7 (janë të barabartë)",
                "explanation_en": "7 = 7 (they are equal)"
            },
            {
                "question_sq": "Cili është më i vogël: 30 apo 50?",
                "question_en": "Which is smaller: 30 or 50?",
                "options": ["30", "50", "Të dy janë të barabartë", "Asnjëri"],
                "correct_answer": 0,
                "explanation_sq": "30 është më i vogël se 50",
                "explanation_en": "30 is smaller than 50"
            },
            {
                "question_sq": "Cili numër është mes 10 dhe 20?",
                "question_en": "Which number is between 10 and 20?",
                "options": ["15", "5", "25", "30"],
                "correct_answer": 0,
                "explanation_sq": "15 është mes 10 dhe 20",
                "explanation_en": "15 is between 10 and 20"
            },
            {
                "question_sq": "Vendos shenjën e duhur: 18 ___ 12",
                "question_en": "Put the correct sign: 18 ___ 12",
                "options": [">", "<", "=", "+"],
                "correct_answer": 0,
                "explanation_sq": "18 > 12 (18 është më i madh)",
                "explanation_en": "18 > 12 (18 is bigger)"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 3: Njësitë dhe Dhjetëshet
    quizzes.append({
        "quiz_id": "math_grade2_place_value",
        "title_en": "Ones and Tens",
        "title_sq": "Njësitë dhe Dhjetëshet",
        "subject_id": "math",
        "module_id": "grade2_numbers",
        "theme_id": "place_value",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Sa dhjetëshe ka numri 23?",
                "question_en": "How many tens are in 23?",
                "options": ["2", "3", "5", "23"],
                "correct_answer": 0,
                "explanation_sq": "23 ka 2 dhjetëshe dhe 3 njësi",
                "explanation_en": "23 has 2 tens and 3 ones"
            },
            {
                "question_sq": "Sa njësi ka numri 15?",
                "question_en": "How many ones are in 15?",
                "options": ["5", "1", "6", "15"],
                "correct_answer": 0,
                "explanation_sq": "15 ka 1 dhjetëshe dhe 5 njësi",
                "explanation_en": "15 has 1 ten and 5 ones"
            },
            {
                "question_sq": "Cili numër ka 3 dhjetëshe dhe 7 njësi?",
                "question_en": "Which number has 3 tens and 7 ones?",
                "options": ["37", "73", "30", "7"],
                "correct_answer": 0,
                "explanation_sq": "3 dhjetëshe dhe 7 njësi = 37",
                "explanation_en": "3 tens and 7 ones = 37"
            },
            {
                "question_sq": "Sa është 2 dhjetëshe?",
                "question_en": "How much is 2 tens?",
                "options": ["20", "2", "12", "22"],
                "correct_answer": 0,
                "explanation_sq": "2 dhjetëshe = 20",
                "explanation_en": "2 tens = 20"
            },
            {
                "question_sq": "Në numrin 41, cili është shifra e dhjetësheve?",
                "question_en": "In the number 41, which is the tens digit?",
                "options": ["4", "1", "5", "41"],
                "correct_answer": 0,
                "explanation_sq": "Në 41, shifra e dhjetësheve është 4",
                "explanation_en": "In 41, the tens digit is 4"
            },
            {
                "question_sq": "Sa është 5 dhjetëshe dhe 0 njësi?",
                "question_en": "How much is 5 tens and 0 ones?",
                "options": ["50", "5", "0", "55"],
                "correct_answer": 0,
                "explanation_sq": "5 dhjetëshe dhe 0 njësi = 50",
                "explanation_en": "5 tens and 0 ones = 50"
            },
            {
                "question_sq": "Cili numër ka vetëm njësi (pa dhjetëshe)?",
                "question_en": "Which number has only ones (no tens)?",
                "options": ["7", "17", "70", "27"],
                "correct_answer": 0,
                "explanation_sq": "7 ka vetëm njësi, pa dhjetëshe",
                "explanation_en": "7 has only ones, no tens"
            },
            {
                "question_sq": "Sa dhjetëshe ka numri 60?",
                "question_en": "How many tens are in 60?",
                "options": ["6", "0", "60", "66"],
                "correct_answer": 0,
                "explanation_sq": "60 ka 6 dhjetëshe",
                "explanation_en": "60 has 6 tens"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 4: Probleme të Thjeshta
    quizzes.append({
        "quiz_id": "math_grade2_word_problems",
        "title_en": "Simple Word Problems",
        "title_sq": "Probleme të Thjeshta",
        "subject_id": "math",
        "module_id": "grade2_problems",
        "theme_id": "word_problems",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Ana ka 5 mollë. Blerë edhe 3 mollë. Sa mollë ka gjithsej?",
                "question_en": "Ana has 5 apples. She buys 3 more. How many apples in total?",
                "options": ["8", "2", "5", "3"],
                "correct_answer": 0,
                "explanation_sq": "5 + 3 = 8 mollë",
                "explanation_en": "5 + 3 = 8 apples"
            },
            {
                "question_sq": "Marku ka 10 karamele. I jep 4 karamele Sarit. Sa karamele i mbeten?",
                "question_en": "Mark has 10 candies. He gives 4 to Sara. How many left?",
                "options": ["6", "14", "4", "10"],
                "correct_answer": 0,
                "explanation_sq": "10 - 4 = 6 karamele",
                "explanation_en": "10 - 4 = 6 candies"
            },
            {
                "question_sq": "Në klasë janë 12 vajza dhe 8 djem. Sa nxënës janë gjithsej?",
                "question_en": "There are 12 girls and 8 boys in class. How many students total?",
                "options": ["20", "4", "12", "8"],
                "correct_answer": 0,
                "explanation_sq": "12 + 8 = 20 nxënës",
                "explanation_en": "12 + 8 = 20 students"
            },
            {
                "question_sq": "Dita ka 7 lule. Mami i jep edhe 5 lule. Sa lule ka tani?",
                "question_en": "Dita has 7 flowers. Mom gives her 5 more. How many now?",
                "options": ["12", "2", "7", "5"],
                "correct_answer": 0,
                "explanation_sq": "7 + 5 = 12 lule",
                "explanation_en": "7 + 5 = 12 flowers"
            },
            {
                "question_sq": "Ardi kishte 15 euro. Bleu një lojë për 6 euro. Sa euro i mbeten?",
                "question_en": "Ardi had 15 euros. He bought a toy for 6 euros. How many left?",
                "options": ["9", "21", "6", "15"],
                "correct_answer": 0,
                "explanation_sq": "15 - 6 = 9 euro",
                "explanation_en": "15 - 6 = 9 euros"
            },
            {
                "question_sq": "Në park janë 8 qen dhe 6 mace. Sa kafshë janë gjithsej?",
                "question_en": "In the park are 8 dogs and 6 cats. How many animals total?",
                "options": ["14", "2", "8", "6"],
                "correct_answer": 0,
                "explanation_sq": "8 + 6 = 14 kafshë",
                "explanation_en": "8 + 6 = 14 animals"
            },
            {
                "question_sq": "Sara lexoi 9 libra këtë muaj dhe 7 libra muajin e kaluar. Sa libra lexoi gjithsej?",
                "question_en": "Sara read 9 books this month and 7 last month. How many books total?",
                "options": ["16", "2", "9", "7"],
                "correct_answer": 0,
                "explanation_sq": "9 + 7 = 16 libra",
                "explanation_en": "9 + 7 = 16 books"
            },
            {
                "question_sq": "Në pemë ishin 20 zogj. 8 fluturuan. Sa zogj mbetën në pemë?",
                "question_en": "There were 20 birds in a tree. 8 flew away. How many stayed?",
                "options": ["12", "28", "8", "20"],
                "correct_answer": 0,
                "explanation_sq": "20 - 8 = 12 zogj",
                "explanation_en": "20 - 8 = 12 birds"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 5: Numërimi me Hapa
    quizzes.append({
        "quiz_id": "math_grade2_skip_counting",
        "title_en": "Skip Counting",
        "title_sq": "Numërimi me Hapa",
        "subject_id": "math",
        "module_id": "grade2_numbers",
        "theme_id": "skip_counting",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Numëro me 2: 2, 4, 6, ___",
                "question_en": "Count by 2: 2, 4, 6, ___",
                "options": ["8", "7", "5", "10"],
                "correct_answer": 0,
                "explanation_sq": "Numërimi me 2: pas 6 vjen 8",
                "explanation_en": "Counting by 2: after 6 comes 8"
            },
            {
                "question_sq": "Numëro me 5: 5, 10, 15, ___",
                "question_en": "Count by 5: 5, 10, 15, ___",
                "options": ["20", "16", "25", "18"],
                "correct_answer": 0,
                "explanation_sq": "Numërimi me 5: pas 15 vjen 20",
                "explanation_en": "Counting by 5: after 15 comes 20"
            },
            {
                "question_sq": "Numëro me 10: 10, 20, 30, ___",
                "question_en": "Count by 10: 10, 20, 30, ___",
                "options": ["40", "31", "50", "35"],
                "correct_answer": 0,
                "explanation_sq": "Numërimi me 10: pas 30 vjen 40",
                "explanation_en": "Counting by 10: after 30 comes 40"
            },
            {
                "question_sq": "Cili numër mungon? 2, 4, ___, 8, 10",
                "question_en": "Which number is missing? 2, 4, ___, 8, 10",
                "options": ["6", "5", "7", "3"],
                "correct_answer": 0,
                "explanation_sq": "Numërimi me 2: mungon 6",
                "explanation_en": "Counting by 2: missing is 6"
            },
            {
                "question_sq": "Numëro me 5: 10, 15, 20, ___",
                "question_en": "Count by 5: 10, 15, 20, ___",
                "options": ["25", "21", "30", "22"],
                "correct_answer": 0,
                "explanation_sq": "Numërimi me 5: pas 20 vjen 25",
                "explanation_en": "Counting by 5: after 20 comes 25"
            },
            {
                "question_sq": "Cili numër mungon? 10, 20, ___, 40, 50",
                "question_en": "Which number is missing? 10, 20, ___, 40, 50",
                "options": ["30", "25", "35", "15"],
                "correct_answer": 0,
                "explanation_sq": "Numërimi me 10: mungon 30",
                "explanation_en": "Counting by 10: missing is 30"
            },
            {
                "question_sq": "Numëro me 2: 10, 12, 14, ___",
                "question_en": "Count by 2: 10, 12, 14, ___",
                "options": ["16", "15", "13", "18"],
                "correct_answer": 0,
                "explanation_sq": "Numërimi me 2: pas 14 vjen 16",
                "explanation_en": "Counting by 2: after 14 comes 16"
            },
            {
                "question_sq": "Sa është 5 + 5 + 5?",
                "question_en": "How much is 5 + 5 + 5?",
                "options": ["15", "10", "20", "25"],
                "correct_answer": 0,
                "explanation_sq": "5 + 5 + 5 = 15 (numërim me 5)",
                "explanation_en": "5 + 5 + 5 = 15 (counting by 5)"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # ==================== SHKENCË ====================
    
    # Kuiz 6: Uji
    quizzes.append({
        "quiz_id": "science_grade2_water",
        "title_en": "Water",
        "title_sq": "Uji",
        "subject_id": "science",
        "module_id": "grade2_nature",
        "theme_id": "water",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "A kemi nevojë për ujë?",
                "question_en": "Do we need water?",
                "options": ["Po", "Jo", "Ndonjëherë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Po, ne kemi nevojë për ujë çdo ditë",
                "explanation_en": "Yes, we need water every day"
            },
            {
                "question_sq": "Çfarë gjendja ka uji në akull?",
                "question_en": "What state is water in ice?",
                "options": ["I ngrirë", "Lëng", "Avull", "Gaz"],
                "correct_answer": 0,
                "explanation_sq": "Akulli është ujë i ngrirë (i ngurtë)",
                "explanation_en": "Ice is frozen water (solid)"
            },
            {
                "question_sq": "Ku gjejmë ujë?",
                "question_en": "Where do we find water?",
                "options": ["Në lumenj", "Në ajër", "Në dru", "Në shkëmb"],
                "correct_answer": 0,
                "explanation_sq": "Ujin e gjejmë në lumenj, liqene, dete",
                "explanation_en": "We find water in rivers, lakes, seas"
            },
            {
                "question_sq": "Çfarë ndodh kur uji nxehet shumë?",
                "question_en": "What happens when water gets very hot?",
                "options": ["Bëhet avull", "Bëhet akull", "Bëhet gur", "Bëhet dru"],
                "correct_answer": 0,
                "explanation_sq": "Kur nxehet shumë, uji bëhet avull",
                "explanation_en": "When very hot, water becomes steam"
            },
            {
                "question_sq": "A mund të pimë ujin e detit?",
                "question_en": "Can we drink sea water?",
                "options": ["Jo", "Po", "Gjithmonë", "Ndonjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Jo, uji i detit është i kripur dhe nuk pihet",
                "explanation_en": "No, sea water is salty and not drinkable"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë me ujin?",
                "question_en": "What should we do with water?",
                "options": ["Ta kursejmë", "Ta shpërdorojmë", "Ta hedhim", "Ta ndalojmë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të kursejmë ujin sepse është i rëndësishëm",
                "explanation_en": "We should save water because it's important"
            },
            {
                "question_sq": "Kur bie shi, çfarë është uji?",
                "question_en": "When it rains, what is the water?",
                "options": ["Lëng", "Akull", "Avull", "Gaz"],
                "correct_answer": 0,
                "explanation_sq": "Shiu është ujë lëng që bie nga retë",
                "explanation_en": "Rain is liquid water falling from clouds"
            },
            {
                "question_sq": "Çfarë ka nevojë bima për të rritur?",
                "question_en": "What does a plant need to grow?",
                "options": ["Ujë", "Sheqer", "Kripë", "Bojë"],
                "correct_answer": 0,
                "explanation_sq": "Bimët kanë nevojë për ujë për të rritur",
                "explanation_en": "Plants need water to grow"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 7: Ushqimi dhe Shëndeti
    quizzes.append({
        "quiz_id": "science_grade2_food_health",
        "title_en": "Food and Health",
        "title_sq": "Ushqimi dhe Shëndeti",
        "subject_id": "science",
        "module_id": "grade2_health",
        "theme_id": "food_health",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Cili ushqim është i shëndetshëm?",
                "question_en": "Which food is healthy?",
                "options": ["Mollë", "Ëmbëlsira", "Çips", "Pije gazuara"],
                "correct_answer": 0,
                "explanation_sq": "Mollët janë fruta të shëndetshme",
                "explanation_en": "Apples are healthy fruits"
            },
            {
                "question_sq": "Sa herë duhet të lajmë duart?",
                "question_en": "How often should we wash hands?",
                "options": ["Para se të hamë", "Asnjëherë", "Një herë në javë", "Vetëm natën"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të lajmë duart para se të hamë",
                "explanation_en": "We should wash hands before eating"
            },
            {
                "question_sq": "Çfarë na jep forcë?",
                "question_en": "What gives us energy?",
                "options": ["Ushqimi", "Era", "Uji i detit", "Druri"],
                "correct_answer": 0,
                "explanation_sq": "Ushqimi na jep forcë dhe energji",
                "explanation_en": "Food gives us strength and energy"
            },
            {
                "question_sq": "Sa herë duhet të lahen dhëmbët?",
                "question_en": "How often should we brush teeth?",
                "options": ["2 herë në ditë", "Asnjëherë", "Një herë në muaj", "Vetëm natën"],
                "correct_answer": 0,
                "explanation_sq": "Dhëmbët duhet të lahen 2 herë në ditë",
                "explanation_en": "Teeth should be brushed 2 times a day"
            },
            {
                "question_sq": "Cili është frut?",
                "question_en": "Which is a fruit?",
                "options": ["Banane", "Bukë", "Mish", "Peshk"],
                "correct_answer": 0,
                "explanation_sq": "Bananeja është frut i shëndetshëm",
                "explanation_en": "Banana is a healthy fruit"
            },
            {
                "question_sq": "Çfarë duhet të pimë më shumë?",
                "question_en": "What should we drink more?",
                "options": ["Ujë", "Coca Cola", "Pije gazuara", "Kafe"],
                "correct_answer": 0,
                "explanation_sq": "Duhet të pimë shumë ujë çdo ditë",
                "explanation_en": "We should drink lots of water every day"
            },
            {
                "question_sq": "Çfarë është perime?",
                "question_en": "What is a vegetable?",
                "options": ["Karrota", "Mollë", "Banane", "Portokall"],
                "correct_answer": 0,
                "explanation_sq": "Karrota është perime e shëndetshme",
                "explanation_en": "Carrot is a healthy vegetable"
            },
            {
                "question_sq": "Kur duhet të hamë mëngjes?",
                "question_en": "When should we eat breakfast?",
                "options": ["Në mëngjes", "Natën", "Asnjëherë", "Vetëm të shtunën"],
                "correct_answer": 0,
                "explanation_sq": "Mëngjesi hahet në mëngjes, para shkollës",
                "explanation_en": "Breakfast is eaten in the morning, before school"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 8: Mjedisi dhe Pastrimi
    quizzes.append({
        "quiz_id": "science_grade2_environment",
        "title_en": "Environment and Cleaning",
        "title_sq": "Mjedisi dhe Pastrimi",
        "subject_id": "science",
        "module_id": "grade2_nature",
        "theme_id": "environment",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Ku duhet të hedhim mbeturinat?",
                "question_en": "Where should we throw garbage?",
                "options": ["Në kosh", "Në rrugë", "Në park", "Në det"],
                "correct_answer": 0,
                "explanation_sq": "Mbeturinat hedhen në kosh",
                "explanation_en": "Garbage goes in the trash bin"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë me shkollën?",
                "question_en": "What should we do with our school?",
                "options": ["Ta mbajmë të pastër", "Ta ndotim", "Ta lëmë të pistë", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet ta mbajmë shkollën të pastër",
                "explanation_en": "We should keep our school clean"
            },
            {
                "question_sq": "A është mirë të mbjellim pemë?",
                "question_en": "Is it good to plant trees?",
                "options": ["Po", "Jo", "Ndonjëherë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Po, pemët janë të mira për natyrën",
                "explanation_en": "Yes, trees are good for nature"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë me letër të vjetër?",
                "question_en": "What should we do with old paper?",
                "options": ["Ta riciklojmë", "Ta hedhim në rrugë", "Ta djegim", "Ta lëmë"],
                "correct_answer": 0,
                "explanation_sq": "Letra e vjetër duhet të riciklohet",
                "explanation_en": "Old paper should be recycled"
            },
            {
                "question_sq": "A është mirë të kursejmë energjinë?",
                "question_en": "Is it good to save energy?",
                "options": ["Po", "Jo", "Ndonjëherë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Po, duhet të kursejmë energjinë",
                "explanation_en": "Yes, we should save energy"
            },
            {
                "question_sq": "Çfarë duhet të bëjmë me dritën kur dalim nga dhoma?",
                "question_en": "What should we do with the light when leaving the room?",
                "options": ["Ta fikemi", "Ta lemë ndezur", "Ta thyejmë", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Duhet ta fikemi dritën për të kursyer energji",
                "explanation_en": "We should turn off the light to save energy"
            },
            {
                "question_sq": "A duhet të kujdesemi për natyrën?",
                "question_en": "Should we take care of nature?",
                "options": ["Po", "Jo", "Ndonjëherë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Po, duhet të kujdesemi për natyrën",
                "explanation_en": "Yes, we should take care of nature"
            },
            {
                "question_sq": "Cila ngjyrë është koshi për mbeturinat e riciklueshme?",
                "question_en": "What color is the bin for recyclable waste?",
                "options": ["Blu ose jeshil", "Zi", "Kuq", "Portokalli"],
                "correct_answer": 0,
                "explanation_sq": "Koshi blu ose jeshil është për riciklim",
                "explanation_en": "Blue or green bin is for recycling"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 9: Dita dhe Nata
    quizzes.append({
        "quiz_id": "science_grade2_day_night",
        "title_en": "Day and Night",
        "title_sq": "Dita dhe Nata",
        "subject_id": "science",
        "module_id": "grade2_space",
        "theme_id": "day_night",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Çfarë shohim ditën në qiell?",
                "question_en": "What do we see during the day in the sky?",
                "options": ["Diellin", "Hënën", "Yjet", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Ditën shohim diellin në qiell",
                "explanation_en": "During the day we see the sun in the sky"
            },
            {
                "question_sq": "Çfarë shohim natën në qiell?",
                "question_en": "What do we see at night in the sky?",
                "options": ["Hënën dhe yjet", "Diellin", "Retë blu", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Natën shohim hënën dhe yjet",
                "explanation_en": "At night we see the moon and stars"
            },
            {
                "question_sq": "Kur është e ndriçuar jashtë?",
                "question_en": "When is it bright outside?",
                "options": ["Ditën", "Natën", "Asnjëherë", "Gjithmonë"],
                "correct_answer": 0,
                "explanation_sq": "Ditën është e ndriçuar sepse ka diell",
                "explanation_en": "During the day it's bright because of the sun"
            },
            {
                "question_sq": "Kur flemë?",
                "question_en": "When do we sleep?",
                "options": ["Natën", "Ditën", "Në mëngjes", "Në drekë"],
                "correct_answer": 0,
                "explanation_sq": "Ne flemë natën kur është errët",
                "explanation_en": "We sleep at night when it's dark"
            },
            {
                "question_sq": "Çfarë na jep dielli?",
                "question_en": "What does the sun give us?",
                "options": ["Dritë dhe ngrohtësi", "Ujë", "Tokë", "Ftohtësi"],
                "correct_answer": 0,
                "explanation_sq": "Dielli na jep dritë dhe ngrohtësi",
                "explanation_en": "The sun gives us light and warmth"
            },
            {
                "question_sq": "Kur shkojmë në shkollë?",
                "question_en": "When do we go to school?",
                "options": ["Ditën", "Natën", "Në mesnazë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Në shkollë shkojmë ditën",
                "explanation_en": "We go to school during the day"
            },
            {
                "question_sq": "Sa herë dal dhe perëndon dielli në ditë?",
                "question_en": "How many times does the sun rise and set in a day?",
                "options": ["1 herë", "2 herë", "3 herë", "Asnjëherë"],
                "correct_answer": 0,
                "explanation_sq": "Dielli dal një herë (mëngjes) dhe perëndon një herë (mbrëmje)",
                "explanation_en": "The sun rises once (morning) and sets once (evening)"
            },
            {
                "question_sq": "Çfarë ndodh pas ditës?",
                "question_en": "What comes after day?",
                "options": ["Nata", "Mëngjesi", "Dreka", "Dita përsëri"],
                "correct_answer": 0,
                "explanation_sq": "Pas ditës vjen nata",
                "explanation_en": "After day comes night"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Kuiz 10: Shqisat Tona
    quizzes.append({
        "quiz_id": "science_grade2_senses",
        "title_en": "Our Senses",
        "title_sq": "Shqisat Tona",
        "subject_id": "science",
        "module_id": "grade2_human",
        "theme_id": "senses",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Sa shqisa kemi?",
                "question_en": "How many senses do we have?",
                "options": ["5", "3", "7", "10"],
                "correct_answer": 0,
                "explanation_sq": "Ne kemi 5 shqisa",
                "explanation_en": "We have 5 senses"
            },
            {
                "question_sq": "Me çfarë shohim?",
                "question_en": "What do we see with?",
                "options": ["Me sy", "Me veshë", "Me hundë", "Me gojë"],
                "correct_answer": 0,
                "explanation_sq": "Shohim me sy - kjo është shqisa e të parit",
                "explanation_en": "We see with eyes - this is the sense of sight"
            },
            {
                "question_sq": "Me çfarë dëgjojmë muzikën?",
                "question_en": "What do we hear music with?",
                "options": ["Me veshë", "Me sy", "Me duar", "Me këmbë"],
                "correct_answer": 0,
                "explanation_sq": "Dëgjojmë me veshë - kjo është shqisa e të dëgjuarit",
                "explanation_en": "We hear with ears - this is the sense of hearing"
            },
            {
                "question_sq": "Me çfarë nuhasim lule?",
                "question_en": "What do we smell flowers with?",
                "options": ["Me hundë", "Me sy", "Me veshë", "Me duar"],
                "correct_answer": 0,
                "explanation_sq": "Nuhasim me hundë - kjo është shqisa e të nuhatrit",
                "explanation_en": "We smell with nose - this is the sense of smell"
            },
            {
                "question_sq": "Me çfarë ndiejmë shijen e ëmbëlsirave?",
                "question_en": "What do we taste sweets with?",
                "options": ["Me gjuhë", "Me sy", "Me hundë", "Me duar"],
                "correct_answer": 0,
                "explanation_sq": "Ndiejmë shijen me gjuhë - kjo është shqisa e të shijuarit",
                "explanation_en": "We taste with tongue - this is the sense of taste"
            },
            {
                "question_sq": "Me çfarë ndiejmë nëse diçka është e nxehtë?",
                "question_en": "What do we feel if something is hot?",
                "options": ["Me duar (duke prekur)", "Me sy", "Me veshë", "Me hundë"],
                "correct_answer": 0,
                "explanation_sq": "Ndiejmë nxehtësinë duke prekur - kjo është shqisa e të prekurit",
                "explanation_en": "We feel heat by touching - this is the sense of touch"
            },
            {
                "question_sq": "Cila shqisë na ndihmon të lexojmë?",
                "question_en": "Which sense helps us read?",
                "options": ["Të parit", "Të dëgjuarit", "Të shijuarit", "Të nuhatrit"],
                "correct_answer": 0,
                "explanation_sq": "Shqisa e të parit (sytë) na ndihmon të lexojmë",
                "explanation_en": "The sense of sight (eyes) helps us read"
            },
            {
                "question_sq": "Cila shqisë na ndihmon të dëgjojmë zërin e mësuesit?",
                "question_en": "Which sense helps us hear the teacher's voice?",
                "options": ["Të dëgjuarit", "Të parit", "Të nuhatrit", "Të shijuarit"],
                "correct_answer": 0,
                "explanation_sq": "Shqisa e të dëgjuarit (veshët) na ndihmon të dëgjojmë",
                "explanation_en": "The sense of hearing (ears) helps us listen"
            }
        ],
        "created_at": datetime.utcnow()
    })
    
    # Insert all quizzes
    try:
        # Delete existing if any
        quiz_ids = [q["quiz_id"] for q in quizzes]
        await db.quizzes.delete_many({"quiz_id": {"$in": quiz_ids}})
        
        # Insert new
        result = await db.quizzes.insert_many(quizzes)
        print(f"✅ Created {len(result.inserted_ids)} new quizzes for Grade 2!\n")
        
        print("📐 MATEMATIKË (5 kuize):")
        print("   1. Numrat Tek dhe Çift")
        print("   2. Krahasimi i Numrave")
        print("   3. Njësitë dhe Dhjetëshet")
        print("   4. Probleme të Thjeshta")
        print("   5. Numërimi me Hapa")
        
        print("\n🔬 SHKENCË (5 kuize):")
        print("   1. Uji")
        print("   2. Ushqimi dhe Shëndeti")
        print("   3. Mjedisi dhe Pastrimi")
        print("   4. Dita dhe Nata")
        print("   5. Shqisat Tona")
        
        print(f"\n📊 TOTAL: {len(quizzes)} kuize × 8 pyetje = {len(quizzes) * 8} pyetje të reja!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(create_more_grade2_quizzes())
