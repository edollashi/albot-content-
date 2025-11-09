"""
Deep investigation of quiz schema in MongoDB
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
import json

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

async def investigate():
    print("🔍 INVESTIGATING QUIZ SCHEMA\n")
    print("="*60)
    
    # Get all quizzes
    all_quizzes = await db.quizzes.find({}).to_list(1000)
    print(f"Total quizzes in database: {len(all_quizzes)}\n")
    
    # Check field variations
    print("📊 FIELD ANALYSIS:")
    print("-"*60)
    
    has_id = 0
    has_quiz_id = 0
    has_both = 0
    has_neither = 0
    
    id_examples = []
    quiz_id_examples = []
    
    for quiz in all_quizzes:
        has_id_field = 'id' in quiz and quiz['id'] is not None
        has_quiz_id_field = 'quiz_id' in quiz and quiz['quiz_id'] is not None
        
        if has_id_field and has_quiz_id_field:
            has_both += 1
        elif has_id_field:
            has_id += 1
            if len(id_examples) < 3:
                id_examples.append({
                    'id': quiz.get('id'),
                    'quiz_id': quiz.get('quiz_id'),
                    'title': quiz.get('title_sq', 'N/A')[:40]
                })
        elif has_quiz_id_field:
            has_quiz_id += 1
            if len(quiz_id_examples) < 3:
                quiz_id_examples.append({
                    'id': quiz.get('id'),
                    'quiz_id': quiz.get('quiz_id'),
                    'title': quiz.get('title_sq', 'N/A')[:40]
                })
        else:
            has_neither += 1
    
    print(f"Quizzes with 'id' field only: {has_id}")
    print(f"Quizzes with 'quiz_id' field only: {has_quiz_id}")
    print(f"Quizzes with BOTH fields: {has_both}")
    print(f"Quizzes with NEITHER field: {has_neither}")
    
    if id_examples:
        print(f"\nExamples with 'id' only:")
        for ex in id_examples:
            print(f"  - id: {ex['id']}")
            print(f"    quiz_id: {ex['quiz_id']}")
            print(f"    title: {ex['title']}")
    
    if quiz_id_examples:
        print(f"\nExamples with 'quiz_id' only:")
        for ex in quiz_id_examples:
            print(f"  - id: {ex['id']}")
            print(f"    quiz_id: {ex['quiz_id']}")
            print(f"    title: {ex['title']}")
    
    # Check other important fields
    print("\n" + "="*60)
    print("🔑 OTHER IMPORTANT FIELDS:")
    print("-"*60)
    
    missing_subject = sum(1 for q in all_quizzes if not q.get('subject_id'))
    missing_module = sum(1 for q in all_quizzes if not q.get('module_id'))
    missing_age = sum(1 for q in all_quizzes if not q.get('age_group'))
    missing_questions = sum(1 for q in all_quizzes if not q.get('questions'))
    
    print(f"Missing 'subject_id': {missing_subject}")
    print(f"Missing 'module_id': {missing_module}")
    print(f"Missing 'age_group': {missing_age}")
    print(f"Missing 'questions': {missing_questions}")
    
    # Sample quiz structure
    print("\n" + "="*60)
    print("📝 SAMPLE QUIZ STRUCTURE:")
    print("-"*60)
    
    sample = all_quizzes[0] if all_quizzes else None
    if sample:
        # Remove _id for readability
        if '_id' in sample:
            del sample['_id']
        # Limit questions to 1 for brevity
        if 'questions' in sample and len(sample['questions']) > 1:
            sample['questions'] = [sample['questions'][0], '... (truncated)']
        
        print(json.dumps(sample, indent=2, default=str)[:1000])
    
    print("\n" + "="*60)
    print("✅ Investigation complete!")

if __name__ == "__main__":
    asyncio.run(investigate())
