from pymongo import MongoClient
import os

mongo_url = os.environ.get('MONGO_URL')
client = MongoClient(mongo_url)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Update the Albanian Grade 2 Advanced quiz with explanations
quiz_id = 'albanian_grade2_advanced_2'

# Find the quiz
quiz = db.quizzes.find_one({'quiz_id': quiz_id})

if not quiz:
    print(f"❌ Quiz {quiz_id} not found!")
    exit(1)

print(f"✅ Found quiz: {quiz['title_sq']}")
print(f"   Questions: {len(quiz['questions'])}")

# Add explanations to each question
explanations_sq = [
    "Shkruan 'shtëpia' me 'ë' sepse është zanore në mes të fjalës.",
    "'Vaj' përmban dy zanore afër (a-j) që e bëjnë zërin e fjalës të veçantë.",
    "Fjala 'këndoj' ka 2 rrokje: kën-doj.",
    "Fjala 'lopata' ndahet: lo-pa-ta (3 rrokje).",
    "'Vrapon' është folje sepse tregon veprimin e të vrapuarit.",
    "'Lartë' është mbiemër sepse përshkruan cilësinë e pemës.",
    "'Yti' është përemër pronor që tregon pronësinë e sendeve të tua (libri YT).",
    "Përdorim 'të' para 'librat' sepse këtu duhet nyje e caktuar në shumës.",
    "Arti gjeti një qenush të vogël të zi me njolla të bardha pas shkurrës.",
    "Qenushi tundte bishtin kur pa Artin - ishte shenjë gëzimi dhe miqësie."
]

# Update questions with explanations
for i, q in enumerate(quiz['questions']):
    if i < len(explanations_sq):
        q['explanation_sq'] = explanations_sq[i]
        q['explanation_en'] = explanations_sq[i]  # Using Albanian for now

# Update the quiz in database
result = db.quizzes.update_one(
    {'quiz_id': quiz_id},
    {'$set': {'questions': quiz['questions']}}
)

if result.modified_count > 0:
    print(f"✅ Updated {len(explanations_sq)} explanations in quiz '{quiz['title_sq']}'")
    print("\n📝 Explanations added:")
    for i, exp in enumerate(explanations_sq, 1):
        print(f"   {i}. {exp}")
else:
    print("❌ Failed to update quiz")
