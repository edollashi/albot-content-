"""
Populate Diaspora Modules for ALBOT EDU
Creates module metadata for DiasporaHub lessons
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os

DIASPORA_MODULES = [
    {
        "id": "colors",
        "name_sq": "Numrat dhe Ngjyrat",
        "name_en": "Numbers and Colors",
        "description_sq": "Mëso numrat dhe ngjyrat në gjermanisht dhe gjuhë të tjera",
        "description_en": "Learn numbers and colors in German and other languages",
        "subject_id": "culture",
        "icon": "palette",
        "difficulty": "easy",
        "order": 1
    },
    {
        "id": "diaspora_family",
        "name_sq": "Familja dhe Miqtë",
        "name_en": "Family and Friends",
        "description_sq": "Mëso fjalë për familjen dhe miqtë në gjermanisht",
        "description_en": "Learn words for family and friends in German",
        "subject_id": "culture",
        "icon": "users",
        "difficulty": "easy",
        "order": 2
    },
    {
        "id": "diaspora_food",
        "name_sq": "Ushqimi dhe Pija",
        "name_en": "Food and Drinks",
        "description_sq": "Mëso fjalë për ushqimin dhe pijën në gjermanisht",
        "description_en": "Learn words for food and drinks in German",
        "subject_id": "culture",
        "icon": "utensils",
        "difficulty": "easy",
        "order": 3
    },
    {
        "id": "diaspora_school",
        "name_sq": "Në Shkollë",
        "name_en": "At School",
        "description_sq": "Mëso fjalë për shkollën në gjermanisht",
        "description_en": "Learn school vocabulary in German",
        "subject_id": "culture",
        "icon": "school",
        "difficulty": "easy",
        "order": 4
    },
    {
        "id": "diaspora_restaurant",
        "name_sq": "Në Restoran",
        "name_en": "At Restaurant",
        "description_sq": "Mëso fjalë dhe fraza për restoranin në gjermanisht",
        "description_en": "Learn words and phrases for restaurant in German",
        "subject_id": "culture",
        "icon": "restaurant",
        "difficulty": "easy",
        "order": 5
    },
    {
        "id": "diaspora_greetings",
        "name_sq": "Përshëndetje",
        "name_en": "Greetings",
        "description_sq": "Mëso përshëndetje dhe shprehje të zakonshme në gjermanisht",
        "description_en": "Learn greetings and common expressions in German",
        "subject_id": "culture",
        "icon": "hand-wave",
        "difficulty": "easy",
        "order": 0
    }
]

async def populate_diaspora_modules():
    """Populate diaspora module metadata"""
    mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
    db_name = os.environ.get('DB_NAME', 'albot_edu')
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    print(f"📦 Using database: {db_name}")
    print(f"🌍 Populating Diaspora Modules...")
    
    # Check how many diaspora modules already exist
    existing = await db.modules.count_documents({"id": {"$in": [m["id"] for m in DIASPORA_MODULES]}})
    
    if existing > 0:
        print(f"   ⚠️  Found {existing} existing diaspora modules, clearing them...")
        await db.modules.delete_many({"id": {"$in": [m["id"] for m in DIASPORA_MODULES]}})
    
    # Insert all diaspora modules
    if DIASPORA_MODULES:
        await db.modules.insert_many(DIASPORA_MODULES)
        print(f"\n🎉 SUCCESS! {len(DIASPORA_MODULES)} diaspora modules added!")
        
        for module in DIASPORA_MODULES:
            print(f"   ✅ {module['name_sq']} ({module['id']})")
    
    print("\n✅ Diaspora modules populated! 🌍")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(populate_diaspora_modules())
