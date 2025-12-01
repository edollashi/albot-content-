"""
Script to migrate local MongoDB data to MongoDB Atlas
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os

# Local MongoDB
LOCAL_MONGO_URL = "mongodb://localhost:27017"
LOCAL_DB_NAME = "albot_edu"

# MongoDB Atlas
ATLAS_MONGO_URL = "mongodb+srv://edollashi_db_user:MDZr3N3WTCFUnQs8@cluster0.h7ct1yp.mongodb.net/?retryWrites=true&w=majority"
ATLAS_DB_NAME = "albot_edu"

async def migrate_data():
    print("=" * 70)
    print("MIGRATING DATA FROM LOCAL TO MONGODB ATLAS")
    print("=" * 70)
    
    # Connect to both databases
    local_client = AsyncIOMotorClient(LOCAL_MONGO_URL)
    local_db = local_client[LOCAL_DB_NAME]
    
    atlas_client = AsyncIOMotorClient(ATLAS_MONGO_URL)
    atlas_db = atlas_client[ATLAS_DB_NAME]
    
    # Collections to migrate
    collections = [
        "curriculum",
        "quizzes",
        "lessons",
        "enhanced_lessons",
        "users",
        "subjects",
        "progress"
    ]
    
    total_migrated = 0
    
    for collection_name in collections:
        print(f"\n📦 Migrating collection: {collection_name}")
        
        # Get all documents from local
        local_docs = await local_db[collection_name].find({}).to_list(10000)
        
        if not local_docs:
            print(f"   ⚠️  No documents found in {collection_name}")
            continue
        
        print(f"   Found {len(local_docs)} documents")
        
        # Clear existing data in Atlas (optional - be careful!)
        # await atlas_db[collection_name].delete_many({})
        
        # Insert into Atlas
        try:
            if len(local_docs) > 0:
                result = await atlas_db[collection_name].insert_many(local_docs)
                print(f"   ✅ Migrated {len(result.inserted_ids)} documents to Atlas")
                total_migrated += len(result.inserted_ids)
        except Exception as e:
            print(f"   ❌ Error migrating {collection_name}: {str(e)}")
            # If duplicate key error, try updating existing docs
            if "duplicate" in str(e).lower():
                print(f"   ⚠️  Some documents already exist, skipping...")
    
    print("\n" + "=" * 70)
    print(f"✅ MIGRATION COMPLETE: {total_migrated} total documents migrated")
    print("=" * 70)
    
    # Verify Albanian lessons in Atlas
    print("\n🔍 Verifying Albanian lessons in Atlas...")
    albanian_count = await atlas_db.curriculum.count_documents({"subject_id": "albanian"})
    print(f"   Albanian lessons in Atlas: {albanian_count}")
    
    local_client.close()
    atlas_client.close()

if __name__ == "__main__":
    asyncio.run(migrate_data())
