"""
Përzjej përgjigjet e pyetjeve në mësime
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
import random

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')

async def randomize_all_lessons():
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    # Merr të gjitha mësimet
    all_lessons = await db.enhanced_lessons.find({}).to_list(length=1000)
    
    print(f"Gjeta {len(all_lessons)} mësime për të përzjerë...")
    
    updated_count = 0
    
    for lesson in all_lessons:
        lesson_updated = False
        
        for slide in lesson.get('slides', []):
            # Vetëm për slide me pyetje
            if slide.get('type') != 'question':
                continue
            
            options = slide.get('options', [])
            correct_answer = slide.get('correct_answer')
            
            if not options or not correct_answer:
                continue
            
            # correct_answer është një string (teksti i përgjigjes së saktë)
            if correct_answer in options:
                # Përzje opsionet
                random.shuffle(options)
                
                # Përditëso slide
                slide['options'] = options
                # correct_answer mbetet si string, frontend do të krahasojë me option text
                lesson_updated = True
        
        # Përditëso mësimin në databazë
        if lesson_updated:
            await db.enhanced_lessons.update_one(
                {"_id": lesson["_id"]},
                {"$set": {"slides": lesson["slides"]}}
            )
            updated_count += 1
            print(f"  ✅ Përditësuar: {lesson.get('title_sq', 'N/A')}")
    
    print(f"\n✅ Përfunduar! {updated_count} mësime u përditësuan.")
    client.close()

if __name__ == "__main__":
    asyncio.run(randomize_all_lessons())
