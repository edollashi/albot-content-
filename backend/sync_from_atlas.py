"""
Sync data back from MongoDB Atlas to local
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os

LOCAL_URL = "mongodb://localhost:27017"
ATLAS_URL = os.environ.get('ATLAS_MONGO_URL', '')
DB_NAME = "albot_edu"

async def sync_from_atlas():
    print("🔄 Syncing data from Atlas to Local...")
    
    atlas_client = AsyncIOMotorClient(ATLAS_URL)
    atlas_db = atlas_client[DB_NAME]
    
    local_client = AsyncIOMotorClient(LOCAL_URL)
    local_db = local_client[DB_NAME]
    
    collections = ["curriculum", "enhanced_lessons", "quizzes"]
    
    for coll in collections:
        docs = await atlas_db[coll].find({}).to_list(10000)
        if docs:
            await local_db[coll].delete_many({})
            await local_db[coll].insert_many(docs)
            print(f"✅ {coll}: {len(docs)} docs")
    
    print("✅ Sync complete!")
    atlas_client.close()
    local_client.close()

asyncio.run(sync_from_atlas())
