"""
Cleanup duplicate and empty math lessons from production database
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/backend/.env')

async def cleanup():
    # Connect to Atlas (production database)
    mongo_url = os.environ.get('MONGO_URL')
    if not mongo_url:
        print("❌ MONGO_URL not found!")
        return
    print(f"Connecting to: {mongo_url[:60]}...")
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[os.environ.get('DB_NAME', 'albot_edu')]
    
    # Lessons to delete
    lessons_to_delete = [
        "102005b9-8a87-4561-a978-d55fbb0acfbb",  # Numrat deri në 100 (empty)
        "9542d39d-3071-4848-bd82-c65e0e3664b0",  # Mbledhja dhe Zbritja (empty)
        "3af361c9-178c-4e50-96ad-bc3ab20504f9",  # Shumëzimi dhe Pjesëtimi (empty)
        "33a333ec-e1c5-42cc-8a22-461e39ae1b6c",  # Matja dhe Njësitë (empty)
        "da81f50d-5a59-4328-b159-a73eabde8b15"   # Gjeometria (duplicate - no "Format 2D dhe 3D" in title)
    ]
    
    print("\nDeleting lessons...")
    total_deleted = 0
    
    for lesson_id in lessons_to_delete:
        # Try all collections
        for coll_name in ['curriculum', 'enhanced_lessons', 'lessons']:
            result = await db[coll_name].delete_one({"lesson_id": lesson_id})
            if result.deleted_count > 0:
                print(f"✅ Deleted {lesson_id} from {coll_name}")
                total_deleted += 1
            
            # Also try with 'id' field
            result2 = await db[coll_name].delete_one({"id": lesson_id})
            if result2.deleted_count > 0:
                print(f"✅ Deleted {lesson_id} (via id) from {coll_name}")
                total_deleted += 1
    
    print(f"\n✅ Total deleted: {total_deleted} lessons")
    
    # Verify remaining
    print("\nVerifying remaining math lessons...")
    for coll_name in ['curriculum', 'enhanced_lessons', 'lessons']:
        count = await db[coll_name].count_documents({"subject_id": "math"})
        if count > 0:
            print(f"  {coll_name}: {count} math lessons")
            lessons = await db[coll_name].find(
                {"subject_id": "math"}, 
                {"_id": 0, "lesson_id": 1, "id": 1, "title_sq": 1, "title": 1}
            ).to_list(20)
            for l in lessons:
                lid = l.get('lesson_id') or l.get('id')
                title = l.get('title_sq') or l.get('title')
                print(f"    - {lid}: {title}")
    
    client.close()
    print("\n✅ Cleanup complete!")

if __name__ == "__main__":
    asyncio.run(cleanup())
