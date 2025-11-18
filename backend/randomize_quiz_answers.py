"""
Përzjej përgjigjet e kuizeve për të mos qenë gjithmonë e para e saktë
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
import random

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')

async def randomize_all_quizzes():
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    # Merr të gjitha kuizet
    all_quizzes = await db.quizzes.find({}).to_list(length=1000)
    
    print(f"Gjeta {len(all_quizzes)} kuize për të përzjerë...")
    
    updated_count = 0
    
    for quiz in all_quizzes:
        quiz_updated = False
        
        for question in quiz.get('questions', []):
            options = question.get('options', [])
            correct_idx = question.get('correct_answer')
            
            if not options or correct_idx is None:
                continue
            
            # Nëse correct_answer është tashmë një integer dhe është valid
            if isinstance(correct_idx, int) and 0 <= correct_idx < len(options):
                # Ruaj përgjigjen e saktë
                correct_text = options[correct_idx]
                
                # Përzje opsionet
                random.shuffle(options)
                
                # Gjej indeksin e ri të përgjigjes së saktë
                new_idx = options.index(correct_text)
                
                # Përditëso question
                question['options'] = options
                question['correct_answer'] = new_idx
                quiz_updated = True
        
        # Përditëso kuizin në databazë
        if quiz_updated:
            await db.quizzes.update_one(
                {"_id": quiz["_id"]},
                {"$set": {"questions": quiz["questions"]}}
            )
            updated_count += 1
            print(f"  ✅ Përditësuar: {quiz.get('title_sq', 'N/A')}")
    
    print(f"\n✅ Përfunduar! {updated_count} kuize u përditësuan.")
    client.close()

if __name__ == "__main__":
    asyncio.run(randomize_all_quizzes())
