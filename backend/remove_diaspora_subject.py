"""Remove diaspora subject from database"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

async def fix():
    result = await db.subjects.delete_one({"id": "diaspora"})
    print(f"✅ Deleted {result.deleted_count} diaspora subject")
    
    # Also remove diaspora modules
    result2 = await db.modules.delete_many({"subject_id": "diaspora"})
    print(f"✅ Deleted {result2.deleted_count} diaspora modules")
    
    # Show remaining subjects
    subjects = await db.subjects.find({}, {"_id": 0, "id": 1, "name_sq": 1}).to_list(100)
    print("\n📚 Remaining subjects:")
    for s in subjects:
        print(f"  {s['id']}: {s['name_sq']}")

asyncio.run(fix())
