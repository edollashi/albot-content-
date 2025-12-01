"""
Remove duplicate alphabet lesson
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

async def remove_duplicate():
    client = AsyncIOMotorClient(os.environ['MONGO_URL'])
    db = client[os.environ['DB_NAME']]
    
    print("Fshirja e mësimit të vjetër 'Shkronjat dhe Alfabeti'...")
    
    # Delete the old lesson
    result = await db.enhanced_lessons.delete_one({"lesson_id": "albanian_klasa2_shkronjat"})
    
    if result.deleted_count > 0:
        print(f"✅ U fshi mësimi i vjetër: albanian_klasa2_shkronjat")
    else:
        print("⚠️  Mësimi nuk u gjet ose ishte fshirë më parë")
    
    # Verify remaining Albanian lessons
    all_lessons = await db.curriculum.find({"subject_id": "albanian"}, {"_id": 0}).to_list(100)
    enhanced = await db.enhanced_lessons.find({"subject_id": "albanian"}, {"_id": 0}).to_list(100)
    
    total = len(all_lessons) + len(enhanced)
    print(f"\n✅ Gjithsej mësime shqipe mbetur: {total}")
    print(f"   - Curriculum: {len(all_lessons)}")
    print(f"   - Enhanced: {len(enhanced)}")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(remove_duplicate())
