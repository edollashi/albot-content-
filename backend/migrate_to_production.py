"""
Migrate all data from local MongoDB to MongoDB Atlas production
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os

# Local MongoDB
LOCAL_URL = "mongodb://localhost:27017"
LOCAL_DB = "albot_edu"

# MongoDB Atlas (Production)
ATLAS_URL = "mongodb+srv://edollashi_db_user:MDZr3N3WTCFUnQs8@cluster0.h7ct1yp.mongodb.net/?retryWrites=true&w=majority"
ATLAS_DB = "albot_edu"

async def migrate_all_data():
    print("=" * 70)
    print("MIGRIMI I TË DHËNAVE NGA LOCAL NË PRODUCTION")
    print("=" * 70)
    
    # Connect to both databases
    print("\n🔌 Duke u lidhur me bazat e të dhënave...")
    local_client = AsyncIOMotorClient(LOCAL_URL)
    local_db = local_client[LOCAL_DB]
    
    try:
        atlas_client = AsyncIOMotorClient(ATLAS_URL, serverSelectionTimeoutMS=5000)
        atlas_db = atlas_client[ATLAS_DB]
        
        # Test connection
        await atlas_client.server_info()
        print("✅ Lidhja me MongoDB Atlas u vendos!")
    except Exception as e:
        print(f"❌ Gabim në lidhjen me Atlas: {e}")
        return
    
    # Collections to migrate
    collections = [
        "curriculum",
        "quizzes",
        "lessons",
        "enhanced_lessons",
        "users",
        "subjects",
        "progress",
        "quiz_progress"
    ]
    
    total_docs = 0
    
    for coll_name in collections:
        print(f"\n📦 Koleksioni: {coll_name}")
        
        # Get all documents from local
        local_docs = await local_db[coll_name].find({}).to_list(10000)
        
        if not local_docs:
            print(f"   ⚠️  Asnjë dokument në {coll_name}")
            continue
        
        print(f"   📊 Gjetur: {len(local_docs)} dokumente")
        
        # Clear existing data in Atlas (optional - be careful!)
        deleted = await atlas_db[coll_name].delete_many({})
        if deleted.deleted_count > 0:
            print(f"   🗑️  Fshirë: {deleted.deleted_count} dokumente të vjetra")
        
        # Insert into Atlas
        try:
            result = await atlas_db[coll_name].insert_many(local_docs, ordered=False)
            print(f"   ✅ Migruar: {len(result.inserted_ids)} dokumente")
            total_docs += len(result.inserted_ids)
        except Exception as e:
            print(f"   ⚠️  Gabim: {str(e)[:100]}")
            # Try one by one if bulk insert fails
            success = 0
            for doc in local_docs:
                try:
                    await atlas_db[coll_name].insert_one(doc)
                    success += 1
                except:
                    pass
            if success > 0:
                print(f"   ✅ Migruar (një nga një): {success} dokumente")
                total_docs += success
    
    print("\n" + "=" * 70)
    print(f"✅ MIGRIMI U PËRFUNDUA: {total_docs} dokumente totale")
    print("=" * 70)
    
    # Verify critical data
    print("\n🔍 Verifikimi i të dhënave...")
    
    albanian_count = await atlas_db.curriculum.count_documents({"subject_id": "albanian"})
    print(f"   ✅ Mësime Shqipe: {albanian_count}")
    
    science_count = await atlas_db.curriculum.count_documents({"subject_id": "science"})
    enhanced_science = await atlas_db.enhanced_lessons.count_documents({"subject_id": "science"})
    print(f"   ✅ Mësime Shkence: {science_count + enhanced_science}")
    
    geometry = await atlas_db.curriculum.find_one({"id": "da81f50d-5a59-4328-b159-a73eabde8b15"})
    if geometry and len(geometry.get('content', [])) > 0:
        print(f"   ✅ Gjeometria: {len(geometry['content'])} slides")
    else:
        print(f"   ❌ Gjeometria: Problem!")
    
    local_client.close()
    atlas_client.close()
    
    print("\n🎉 GATI! Bëni deployment tani që të përdorni MongoDB Atlas në prodhim!")

if __name__ == "__main__":
    asyncio.run(migrate_all_data())
