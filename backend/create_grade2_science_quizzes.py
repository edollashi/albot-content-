"""
Krijoj kuize të lehta për Shkencë - Klasa 2 (7-8 vjeç)
Tema: Kafshët, Bimët, Trupi i Njeriut, Natyra
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from datetime import datetime

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')

async def create_grade2_science_quizzes():
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    # Kuiz 1: Kafshët - Bazë
    quiz1 = {
        "quiz_id": "science_grade2_animals",
        "title_en": "Animals Around Us",
        "title_sq": "Kafshët Rreth Nesh",
        "subject_id": "science",
        "module_id": "grade2_nature",
        "theme_id": "animals",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Ku jeton peshku?",
                "question_en": "Where does a fish live?",
                "options": ["Në ujë", "Në tokë", "Në pemë", "Në ajër"],
                "correct_answer": 0,
                "explanation_sq": "Peshku jeton në ujë",
                "explanation_en": "Fish live in water"
            },
            {
                "question_sq": "Cilën kafshë kemi në shtëpi?",
                "question_en": "Which animal do we have at home?",
                "options": ["Qen", "Luan", "Elefant", "Majmun"],
                "correct_answer": 0,
                "explanation_sq": "Qeni është kafshë shtëpiake",
                "explanation_en": "Dog is a pet"
            },
            {
                "question_sq": "Sa këmbë ka macja?",
                "question_en": "How many legs does a cat have?",
                "options": ["4", "2", "6", "8"],
                "correct_answer": 0,
                "explanation_sq": "Macja ka 4 këmbë",
                "explanation_en": "Cat has 4 legs"
            },
            {
                "question_sq": "Çfarë ha lepuri?",
                "question_en": "What does a rabbit eat?",
                "options": ["Karrota", "Mish", "Peshk", "Bukë"],
                "correct_answer": 0,
                "explanation_sq": "Lepuri ha perime, sidomos karrota",
                "explanation_en": "Rabbit eats vegetables, especially carrots"
            },
            {
                "question_sq": "Cili fluturon?",
                "question_en": "Which one flies?",
                "options": ["Zogu", "Miu", "Qeni", "Macja"],
                "correct_answer": 0,
                "explanation_sq": "Zogu mund të fluturojë",
                "explanation_en": "Bird can fly"
            },
            {
                "question_sq": "Sa krahë ka zogu?",
                "question_en": "How many wings does a bird have?",
                "options": ["2", "4", "6", "0"],
                "correct_answer": 0,
                "explanation_sq": "Zogu ka 2 krahë",
                "explanation_en": "Bird has 2 wings"
            },
            {
                "question_sq": "Cili ka bisht të gjatë?",
                "question_en": "Which has a long tail?",
                "options": ["Miu", "Pula", "Peshku", "Zogu i vogël"],
                "correct_answer": 0,
                "explanation_sq": "Miu ka bisht të gjatë",
                "explanation_en": "Mouse has a long tail"
            },
            {
                "question_sq": "Ku jeton pulëbardha?",
                "question_en": "Where does a chicken live?",
                "options": ["Në fermë", "Në det", "Në mal", "Në shkretëtirë"],
                "correct_answer": 0,
                "explanation_sq": "Pulëbardha jeton në fermë",
                "explanation_en": "Chicken lives on a farm"
            }
        ],
        "created_at": datetime.utcnow()
    }
    
    # Kuiz 2: Bimët - Bazë
    quiz2 = {
        "quiz_id": "science_grade2_plants",
        "title_en": "Plants Around Us",
        "title_sq": "Bimët Rreth Nesh",
        "subject_id": "science",
        "module_id": "grade2_nature",
        "theme_id": "plants",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Çfarë duhet bima për të rritur?",
                "question_en": "What does a plant need to grow?",
                "options": ["Ujë", "Lojëra", "Libra", "Televizor"],
                "correct_answer": 0,
                "explanation_sq": "Bimët kanë nevojë për ujë",
                "explanation_en": "Plants need water"
            },
            {
                "question_sq": "Nga cili ngjyrë janë gjethet?",
                "question_en": "What color are leaves?",
                "options": ["Jeshile", "Kuqe", "Blu", "Portokalli"],
                "correct_answer": 0,
                "explanation_sq": "Gjethet janë zakonisht jeshile",
                "explanation_en": "Leaves are usually green"
            },
            {
                "question_sq": "Ku rrit luleja?",
                "question_en": "Where does a flower grow?",
                "options": ["Në tokë", "Në ujë të thellë", "Në ajër", "Nën shkëmb"],
                "correct_answer": 0,
                "explanation_sq": "Luleja rritet në tokë",
                "explanation_en": "Flower grows in soil"
            },
            {
                "question_sq": "Çfarë na jep pema e mollës?",
                "question_en": "What does an apple tree give us?",
                "options": ["Mollë", "Banane", "Portokall", "Qershí"],
                "correct_answer": 0,
                "explanation_sq": "Pema e mollës na jep mollë",
                "explanation_en": "Apple tree gives us apples"
            },
            {
                "question_sq": "Sa i madh është një fryti?",
                "question_en": "How big is a fruit?",
                "options": ["I vogël", "Sa një makinë", "Sa një shtëpi", "Sa një mal"],
                "correct_answer": 0,
                "explanation_sq": "Fryti është i vogël, mblidhet me dorë",
                "explanation_en": "Fruit is small, can be held in hand"
            },
            {
                "question_sq": "Çfarë bëjnë rrënjët e bimës?",
                "question_en": "What do plant roots do?",
                "options": ["Thithin ujë", "Fluturojnë", "Këndojnë", "Bëjnë zhurmë"],
                "correct_answer": 0,
                "explanation_sq": "Rrënjët thithin ujë nga toka",
                "explanation_en": "Roots absorb water from soil"
            },
            {
                "question_sq": "Ku gjendet luleja?",
                "question_en": "Where is the flower found?",
                "options": ["Në majë të bimës", "Nën tokë", "Në rrënjë", "Në shkëmb"],
                "correct_answer": 0,
                "explanation_sq": "Luleja është në majë të bimës",
                "explanation_en": "Flower is at the top of the plant"
            },
            {
                "question_sq": "Çfarë jep dielli për bimët?",
                "question_en": "What does the sun give to plants?",
                "options": ["Dritë", "Ujë", "Tokë", "Gurë"],
                "correct_answer": 0,
                "explanation_sq": "Dielli jep dritë për bimët",
                "explanation_en": "Sun gives light to plants"
            }
        ],
        "created_at": datetime.utcnow()
    }
    
    # Kuiz 3: Trupi i Njeriut - Bazë
    quiz3 = {
        "quiz_id": "science_grade2_body",
        "title_en": "Our Body",
        "title_sq": "Trupi Ynë",
        "subject_id": "science",
        "module_id": "grade2_human",
        "theme_id": "body_parts",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Sa sy kemi?",
                "question_en": "How many eyes do we have?",
                "options": ["2", "1", "3", "4"],
                "correct_answer": 0,
                "explanation_sq": "Ne kemi 2 sy",
                "explanation_en": "We have 2 eyes"
            },
            {
                "question_sq": "Me çfarë shohim?",
                "question_en": "What do we see with?",
                "options": ["Me sy", "Me veshë", "Me hundë", "Me gojë"],
                "correct_answer": 0,
                "explanation_sq": "Shohim me sy",
                "explanation_en": "We see with eyes"
            },
            {
                "question_sq": "Me çfarë dëgjojmë?",
                "question_en": "What do we hear with?",
                "options": ["Me veshë", "Me sy", "Me duar", "Me këmbë"],
                "correct_answer": 0,
                "explanation_sq": "Dëgjojmë me veshë",
                "explanation_en": "We hear with ears"
            },
            {
                "question_sq": "Sa duar kemi?",
                "question_en": "How many hands do we have?",
                "options": ["2", "1", "3", "4"],
                "correct_answer": 0,
                "explanation_sq": "Ne kemi 2 duar",
                "explanation_en": "We have 2 hands"
            },
            {
                "question_sq": "Sa gishta ka një dorë?",
                "question_en": "How many fingers does one hand have?",
                "options": ["5", "3", "10", "2"],
                "correct_answer": 0,
                "explanation_sq": "Një dorë ka 5 gishta",
                "explanation_en": "One hand has 5 fingers"
            },
            {
                "question_sq": "Me çfarë nuhasim?",
                "question_en": "What do we smell with?",
                "options": ["Me hundë", "Me sy", "Me veshë", "Me duar"],
                "correct_answer": 0,
                "explanation_sq": "Nuhasim me hundë",
                "explanation_en": "We smell with nose"
            },
            {
                "question_sq": "Ku është koka jonë?",
                "question_en": "Where is our head?",
                "options": ["Në krye", "Në fund", "Në mes", "Anash"],
                "correct_answer": 0,
                "explanation_sq": "Koka është në krye të trupit",
                "explanation_en": "Head is at the top of body"
            },
            {
                "question_sq": "Sa këmbë kemi?",
                "question_en": "How many legs do we have?",
                "options": ["2", "1", "3", "4"],
                "correct_answer": 0,
                "explanation_sq": "Ne kemi 2 këmbë",
                "explanation_en": "We have 2 legs"
            }
        ],
        "created_at": datetime.utcnow()
    }
    
    # Kuiz 4: Stinët dhe Moti
    quiz4 = {
        "quiz_id": "science_grade2_seasons",
        "title_en": "Seasons and Weather",
        "title_sq": "Stinët dhe Moti",
        "subject_id": "science",
        "module_id": "grade2_nature",
        "theme_id": "seasons",
        "age_group": "6-10",
        "difficulty": "easy",
        "grade_level": 2,
        "duration_minutes": 8,
        "questions": [
            {
                "question_sq": "Sa stinë ka viti?",
                "question_en": "How many seasons are in a year?",
                "options": ["4", "2", "6", "12"],
                "correct_answer": 0,
                "explanation_sq": "Viti ka 4 stinë",
                "explanation_en": "Year has 4 seasons"
            },
            {
                "question_sq": "Në cilën stinë bie borë?",
                "question_en": "In which season does snow fall?",
                "options": ["Në dimër", "Në verë", "Në pranverë", "Në vjeshtë"],
                "correct_answer": 0,
                "explanation_sq": "Bora bie në dimër",
                "explanation_en": "Snow falls in winter"
            },
            {
                "question_sq": "Kur është shumë nxehtë?",
                "question_en": "When is it very hot?",
                "options": ["Në verë", "Në dimër", "Në vjeshtë", "Kurrë"],
                "correct_answer": 0,
                "explanation_sq": "Në verë është shumë nxehtë",
                "explanation_en": "In summer it is very hot"
            },
            {
                "question_sq": "Kur lulëzojnë lulet?",
                "question_en": "When do flowers bloom?",
                "options": ["Në pranverë", "Në dimër", "Asnjëherë", "Gjithmonë"],
                "correct_answer": 0,
                "explanation_sq": "Lulet lulëzojnë në pranverë",
                "explanation_en": "Flowers bloom in spring"
            },
            {
                "question_sq": "Në cilën stinë bien gjethet?",
                "question_en": "In which season do leaves fall?",
                "options": ["Në vjeshtë", "Në verë", "Në pranverë", "Në dimër"],
                "correct_answer": 0,
                "explanation_sq": "Gjethet bien në vjeshtë",
                "explanation_en": "Leaves fall in autumn"
            },
            {
                "question_sq": "Çfarë na jep dielli?",
                "question_en": "What does the sun give us?",
                "options": ["Ngrohtësi", "Ftohtësi", "Ujë", "Erë"],
                "correct_answer": 0,
                "explanation_sq": "Dielli na jep ngrohtësi dhe dritë",
                "explanation_en": "Sun gives us warmth and light"
            },
            {
                "question_sq": "Kur bie shi?",
                "question_en": "When does rain fall?",
                "options": ["Nga retë", "Nga dielli", "Nga hëna", "Nga yjet"],
                "correct_answer": 0,
                "explanation_sq": "Shiu bie nga retë",
                "explanation_en": "Rain falls from clouds"
            },
            {
                "question_sq": "Çfarë shohim natën në qiell?",
                "question_en": "What do we see at night in the sky?",
                "options": ["Hënën dhe yjet", "Diellin", "Retë blu", "Asgjë"],
                "correct_answer": 0,
                "explanation_sq": "Natën shohim hënën dhe yjet",
                "explanation_en": "At night we see moon and stars"
            }
        ],
        "created_at": datetime.utcnow()
    }
    
    # Insert kuize në databazë
    try:
        # Delete existing if any
        await db.quizzes.delete_many({
            "quiz_id": {"$in": [
                "science_grade2_animals",
                "science_grade2_plants",
                "science_grade2_body",
                "science_grade2_seasons"
            ]}
        })
        
        # Insert new
        result = await db.quizzes.insert_many([quiz1, quiz2, quiz3, quiz4])
        print(f"✅ Created {len(result.inserted_ids)} Grade 2 Science quizzes!")
        print("   - Kafshët Rreth Nesh (8 pyetje)")
        print("   - Bimët Rreth Nesh (8 pyetje)")
        print("   - Trupi Ynë (8 pyetje)")
        print("   - Stinët dhe Moti (8 pyetje)")
        print(f"\nTotal: 32 pyetje për Shkencë - Klasa 2")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(create_grade2_science_quizzes())
