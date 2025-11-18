"""
Add Traditional Albanian Costume Avatars to Shop
Adds authentic Albanian traditional clothing items with real images
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
import uuid

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Traditional Albanian Costume Items
TRADITIONAL_COSTUMES = [
    # VESHJE TRADICIONALE PER VAJZA/GRA
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kostum Tradicional i Kuq",
        "name_en": "Red Traditional Costume",
        "category": "clothes",
        "image_url": "https://images.unsplash.com/photo-1713007007033-98b90cd32169",
        "cost": 800,
        "rarity": "epic",
        "description_sq": "Veshje tradicionale shqiptare me fustan të kuq dhe pelerinë e zezë",
        "description_en": "Albanian traditional costume with red dress and black cape",
        "emoji": "👗"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Fustan Tradicional Shqiptar",
        "name_en": "Traditional Albanian Dress",
        "category": "clothes",
        "image_url": "https://images.unsplash.com/photo-1713007007149-689bdeb8360d",
        "cost": 750,
        "rarity": "epic",
        "description_sq": "Fustan tradicional shqiptar me zbukurime të bukura",
        "description_en": "Traditional Albanian dress with beautiful decorations",
        "emoji": "👗"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Fustan Popullor me Lule",
        "name_en": "Floral Folk Dress",
        "category": "clothes",
        "image_url": "https://images.unsplash.com/photo-1563385069264-7685ff860987",
        "cost": 700,
        "rarity": "rare",
        "description_sq": "Fustan popullor me motive lulesh tradicionale",
        "description_en": "Folk dress with traditional floral patterns",
        "emoji": "🌺"
    },
    
    # VESHJE TRADICIONALE PER DJEM/BURRA
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Fustanella Tradicionale",
        "name_en": "Traditional Fustanella",
        "category": "clothes",
        "image_url": "https://images.pexels.com/photos/10924615/pexels-photo-10924615.jpeg",
        "cost": 900,
        "rarity": "epic",
        "description_sq": "Fustanella tradicionale shqiptare - simbol i traditës",
        "description_en": "Traditional Albanian fustanella - symbol of tradition",
        "emoji": "👔"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kostum Fustanella i Plotë",
        "name_en": "Complete Fustanella Costume",
        "category": "clothes",
        "image_url": "https://images.pexels.com/photos/10924613/pexels-photo-10924613.jpeg",
        "cost": 950,
        "rarity": "legendary",
        "description_sq": "Kostum tradicional i plotë me fustanella dhe aksesorë",
        "description_en": "Complete traditional costume with fustanella and accessories",
        "emoji": "🎖️"
    },
    
    # AKSESORË TRADICIONALË
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kapelë Tradicionale",
        "name_en": "Traditional Hat",
        "category": "accessory",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=traditional-hat&top=hat&hatColor=red",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Kapelë tradicionale shqiptare",
        "description_en": "Traditional Albanian hat",
        "emoji": "🎩"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Shami Tradicionale",
        "name_en": "Traditional Scarf",
        "category": "accessory",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=traditional-scarf&top=hijab&hatColor=red",
        "cost": 250,
        "rarity": "uncommon",
        "description_sq": "Shami tradicionale me zbukurime",
        "description_en": "Traditional scarf with decorations",
        "emoji": "🧣"
    },
    
    # SFONDET ME TEMA SHQIPTARE
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Shqiponja",
        "name_en": "Eagle",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1551522435-a13afa10f103?w=400&h=400&fit=crop",
        "cost": 500,
        "rarity": "legendary",
        "description_sq": "Shqiponja - simbol kombëtar",
        "description_en": "Eagle - national symbol",
        "emoji": "🦅"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Flamuri Shqiptar",
        "name_en": "Albanian Flag",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1555992336-fb0d29498b13?w=400&h=400&fit=crop",
        "cost": 600,
        "rarity": "legendary",
        "description_sq": "Flamuri kuq e zi - krenaria jonë",
        "description_en": "Red and black flag - our pride",
        "emoji": "🇦🇱"
    }
]


async def add_traditional_costumes():
    """Add traditional Albanian costumes to avatar shop"""
    print("🇦🇱 Shtimi i Kostumeve Tradicionale Shqiptare...")
    print("=" * 70)
    
    inserted_count = 0
    updated_count = 0
    
    for item in TRADITIONAL_COSTUMES:
        # Check if item already exists by name
        existing = await db.avatar_items.find_one({"name_sq": item["name_sq"]})
        
        if existing:
            # Update existing item with image_url
            await db.avatar_items.update_one(
                {"name_sq": item["name_sq"]},
                {"$set": item}
            )
            updated_count += 1
            print(f"🔄 Përditësuar: {item['name_sq']} - {item['cost']} monedha")
        else:
            # Insert new item
            await db.avatar_items.insert_one(item)
            inserted_count += 1
            print(f"✅ Shtuar: {item['name_sq']} - {item['cost']} monedha")
    
    print("\n" + "=" * 70)
    print(f"✅ Procesi përfundoi!")
    print(f"   📥 Artikuj të rinj: {inserted_count}")
    print(f"   🔄 Artikuj të përditësuar: {updated_count}")
    
    # Count total items
    total_items = await db.avatar_items.count_documents({})
    print(f"   📊 Total artikuj në dyqan: {total_items}")
    
    # Count by category
    categories = ["body", "hair", "face", "clothes", "accessory", "background"]
    print("\n📦 Artikuj sipas kategorive:")
    for category in categories:
        count = await db.avatar_items.count_documents({"category": category})
        if count > 0:
            print(f"   {category}: {count} artikuj")
    
    print("\n🎉 Veshjet tradicionale shqiptare u shtuan me sukses!")


async def main():
    """Main function"""
    try:
        await add_traditional_costumes()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
