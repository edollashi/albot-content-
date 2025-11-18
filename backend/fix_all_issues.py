from pymongo import MongoClient
import os
import uuid
from datetime import datetime

mongo_url = os.environ.get('MONGO_URL')
client = MongoClient(mongo_url)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# FIX 1: Add test progress for Aldi
print('1. Adding test progress...')
test_progress = {
    'id': str(uuid.uuid4()),
    'user_id': 'student-2a-01',
    'quiz_id': 'math_grade2_addition_20',
    'quiz_title': 'Mbledhja deri në 20',
    'score': 9,
    'total': 10,
    'percentage': 90.0,
    'completed': True,
    'completed_at': datetime.now().isoformat(),
    'timestamp': datetime.now().isoformat(),
    'answers': [0,1,0,1,0,1,0,1,0,1],
    'badges_earned': ['high_achiever']
}
db.progress.insert_one(test_progress)
print('✅ Progress added')

# FIX 2: Verify new quizzes exist
print('\n2. Checking new quizzes...')
for qid in ['english_grade2_colors', 'english_grade2_numbers', 'culture_grade2_albania']:
    exists = db.quizzes.find_one({'quiz_id': qid})
    print(f'  {qid}: {"✅" if exists else "❌"}')

# FIX 3: Add coins for Aldi
print('\n3. Setting up shop data...')
db.users.update_one(
    {'id': 'student-2a-01'},
    {'$set': {'coins': 100, 'level': 1, 'xp': 50}},
    upsert=False
)
print('✅ Coins added')

print('\n✅ ALL FIXES APPLIED!')
