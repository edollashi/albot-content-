#!/usr/bin/env python3
"""
Randomize correct answer positions across all quizzes
This prevents patterns where students can guess the answer is always A
"""
import os
import random
from pymongo import MongoClient

mongo_url = os.environ.get('MONGO_URL')
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
client = MongoClient(mongo_url)
db = client[DB_NAME]

def shuffle_question_options(question):
    """
    Shuffle the options array and update correct_answer index accordingly
    """
    if 'options' not in question or 'correct_answer' not in question:
        return question
    
    options = question['options']
    correct_index = question['correct_answer']
    
    # Create pairs of (option, is_correct)
    paired = [(opt, i == correct_index) for i, opt in enumerate(options)]
    
    # Shuffle
    random.shuffle(paired)
    
    # Extract back
    new_options = [opt for opt, _ in paired]
    new_correct_index = next(i for i, (_, is_correct) in enumerate(paired) if is_correct)
    
    question['options'] = new_options
    question['correct_answer'] = new_correct_index
    
    return question

# Get all quizzes
all_quizzes = list(db.quizzes.find())
print(f"🔄 Randomizing answers for {len(all_quizzes)} quizzes...\n")

updated_count = 0
question_count = 0

for quiz in all_quizzes:
    questions = quiz.get('questions', [])
    
    if not questions:
        continue
    
    # Shuffle each question's options
    shuffled_questions = []
    for q in questions:
        shuffled_q = shuffle_question_options(q.copy())
        shuffled_questions.append(shuffled_q)
        question_count += 1
    
    # Update quiz in database
    result = db.quizzes.update_one(
        {'_id': quiz['_id']},
        {'$set': {'questions': shuffled_questions}}
    )
    
    if result.modified_count > 0:
        updated_count += 1
        quiz_title = quiz.get('title_sq', quiz.get('title', 'Unknown'))
        print(f"✅ {quiz_title}: {len(shuffled_questions)} pyetje")

print(f"\n{'='*60}")
print(f"📊 Përmbledhje:")
print(f"   ✅ Kuize të përditësuar: {updated_count}")
print(f"   📝 Pyetje të randomizuara: {question_count}")
print(f"{'='*60}")

# Verify the distribution
print(f"\n🔍 Verifikim i shpërndarjes së re...")
from collections import Counter

all_quizzes = list(db.quizzes.find())
correct_positions = []

for quiz in all_quizzes:
    for q in quiz.get('questions', []):
        correct_pos = q.get('correct_answer', 0)
        correct_positions.append(correct_pos)

position_counts = Counter(correct_positions)
total_questions = len(correct_positions)

print(f"\n📈 Shpërndarja e re e përgjigjeve:")
for pos in sorted(position_counts.keys()):
    count = position_counts[pos]
    percentage = (count / total_questions) * 100
    bar = "█" * int(percentage / 2)
    print(f"   Pozicioni {pos} (Opcioni {chr(65+pos)}): {count:4d} ({percentage:5.1f}%) {bar}")

print(f"\n✅ Tani përgjigjet janë të shpërndara rastësisht!")
