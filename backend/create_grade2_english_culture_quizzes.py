from pymongo import MongoClient
import os, uuid
mongo_url = os.environ.get('MONGO_URL')
client = MongoClient(mongo_url)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

quizzes = [
    # ENGLISH
    {'quiz_id': 'english_grade2_colors', 'title_sq': 'Ngjyrat në Anglisht', 'subject_id': 'english', 'grade_level': 2, 'difficulty': 'easy', 
     'questions': [
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "i kuq" në anglisht?', 'options': ['Red', 'Blue', 'Green', 'Yellow'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "blu" në anglisht?', 'options': ['Blue', 'Red', 'Green', 'Black'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "jeshil" në anglisht?', 'options': ['Green', 'Red', 'Blue', 'White'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "verdhë" në anglisht?', 'options': ['Yellow', 'Red', 'Blue', 'Green'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "zi" në anglisht?', 'options': ['Black', 'White', 'Red', 'Blue'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''}
     ], 'module_id': 'general', 'theme_id': 'default', 'age_group': '6-10'},
    
    {'quiz_id': 'english_grade2_numbers', 'title_sq': 'Numrat në Anglisht', 'subject_id': 'english', 'grade_level': 2, 'difficulty': 'easy',
     'questions': [
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "1" në anglisht?', 'options': ['One', 'Two', 'Three', 'Four'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "5" në anglisht?', 'options': ['Five', 'Six', 'Seven', 'Eight'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Si quhet "10" në anglisht?', 'options': ['Ten', 'Nine', 'Eleven', 'Twelve'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Cili është numri: Three?', 'options': ['3', '2', '4', '5'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Cili është numri: Seven?', 'options': ['7', '6', '8', '9'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''}
     ], 'module_id': 'general', 'theme_id': 'default', 'age_group': '6-10'},
    
    # CULTURE
    {'quiz_id': 'culture_grade2_albania', 'title_sq': 'Shqipëria Ime', 'subject_id': 'culture', 'grade_level': 2, 'difficulty': 'easy',
     'questions': [
         {'id': str(uuid.uuid4()), 'question_sq': 'Cila është kryeqyteti i Shqipërisë?', 'options': ['Tirana', 'Durrësi', 'Vlora', 'Shkodra'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Çfarë ngjyrash ka flamuri shqiptar?', 'options': ['I kuq me shqiponjë të zezë', 'Blu dhe bardhë', 'Jeshil dhe kuq', 'Verdhë dhe zi'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Në cilin kontinent është Shqipëria?', 'options': ['Evropë', 'Azi', 'Afrikë', 'Amerika'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Çfarë deti ka Shqipëria?', 'options': ['Detin Adriatik dhe Jon', 'Detin e Zi', 'Oqeanin Atlantik', 'Detin Egje'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''},
         {'id': str(uuid.uuid4()), 'question_sq': 'Kush është heroi kombëtar i Shqipërisë?', 'options': ['Skënderbeu', 'Napolioni', 'Çezari', 'Aleksandri'], 'correct_answer': 0, 'explanation_sq': '', 'explanation_en': ''}
     ], 'module_id': 'general', 'theme_id': 'default', 'age_group': '6-10'}
]

for q in quizzes:
    db.quizzes.delete_one({'quiz_id': q['quiz_id']})
    db.quizzes.insert_one(q)
    print(f"✅ {q['title_sq']}")

print(f"\n✅ Created {len(quizzes)} new quizzes!")
