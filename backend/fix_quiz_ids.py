"""
Fix quizzes: Add subject_id and quiz_id to all quizzes
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
import uuid

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Map module_id to subject_id
MODULE_TO_SUBJECT = {
    # Math modules
    'numbers': 'math',
    'operations': 'math',
    'fractions': 'math',
    'geometry': 'math',
    'measurements': 'math',
    'word_problems': 'math',
    'algebra': 'math',
    'decimals': 'math',
    
    # Science modules
    'animals': 'science',
    'plants': 'science',
    'human_body': 'science',
    'weather': 'science',
    'space': 'science',
    'matter': 'science',
    'energy': 'science',
    'earth': 'science',
    
    # Albanian language modules
    'grammar': 'albanian',
    'vocabulary': 'albanian',
    'reading': 'albanian',
    'writing': 'albanian',
    'literature': 'albanian',
    'spelling': 'albanian',
    
    # History
    'history_albania': 'history',
    'history_world': 'history',
    
    # Geography
    'geography_albania': 'geography',
    'geography_world': 'geography',
    
    # Culture & Diaspora
    'culture': 'culture',
    'diaspora_food': 'culture',
    'diaspora_family': 'culture',
    'diaspora_school': 'culture',
    'diaspora_shopping': 'culture',
    'diaspora_restaurant': 'culture',
    
    # Technology
    'technology': 'technology',
}

async def fix_quizzes():
    print("🔧 Fixing quiz IDs and subject mappings...")
    
    # Get all quizzes
    all_quizzes = await db.quizzes.find({}, {"_id": 1}).to_list(1000)
    print(f"   Found {len(all_quizzes)} quizzes to fix\n")
    
    fixed_count = 0
    
    for quiz_doc in all_quizzes:
        quiz_obj_id = quiz_doc['_id']
        
        # Get full quiz
        quiz = await db.quizzes.find_one({"_id": quiz_obj_id})
        
        updates = {}
        
        # Add quiz_id if missing
        if not quiz.get('quiz_id'):
            updates['quiz_id'] = str(uuid.uuid4())
        
        # Add subject_id based on module_id
        module_id = quiz.get('module_id')
        if module_id and not quiz.get('subject_id'):
            subject_id = MODULE_TO_SUBJECT.get(module_id)
            if subject_id:
                updates['subject_id'] = subject_id
            else:
                # Fallback: try to guess from title
                title = quiz.get('title_sq', '').lower()
                if any(word in title for word in ['numra', 'mbledhje', 'zbritje', 'shumëzim', 'pjesëtim']):
                    updates['subject_id'] = 'math'
                elif any(word in title for word in ['gramatikë', 'fjalë', 'shkrim', 'lexim']):
                    updates['subject_id'] = 'albanian'
                elif any(word in title for word in ['bimë', 'kafshë', 'trup', 'moti']):
                    updates['subject_id'] = 'science'
                else:
                    updates['subject_id'] = 'math'  # Default to math
        
        # Apply updates
        if updates:
            await db.quizzes.update_one(
                {"_id": quiz_obj_id},
                {"$set": updates}
            )
            fixed_count += 1
            
            if fixed_count % 10 == 0:
                print(f"   ✅ Fixed {fixed_count} quizzes...")
    
    print(f"\n🎉 Fixed {fixed_count} quizzes total!")
    
    # Show stats
    print("\n📊 Quizzes by subject:")
    subjects = await db.quizzes.distinct("subject_id")
    for subject in sorted(subjects):
        if subject:
            count = await db.quizzes.count_documents({"subject_id": subject})
            print(f"   {subject}: {count} kuize")

if __name__ == "__main__":
    asyncio.run(fix_quizzes())
