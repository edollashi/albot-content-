"""
Populate Enhanced Avatar Shop with Full Characters
Includes proper image URLs and more variety
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime, timezone
import uuid

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


# Enhanced Avatar Items with Image URLs
ENHANCED_AVATARS = [
    # BODY/CHARACTERS (Full Characters)
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Djali Shqiptar",
        "name_en": "Albanian Boy",
        "category": "body",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=albanian-boy&backgroundColor=b6e3f4",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Karakter bazë për djem",
        "description_en": "Basic character for boys"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Vajza Shqiptare",
        "name_en": "Albanian Girl",
        "category": "body",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=albanian-girl&backgroundColor=ffd5dc",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Karakter bazë për vajza",
        "description_en": "Basic character for girls"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Superhero Shqiptar",
        "name_en": "Albanian Superhero",
        "category": "body",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=superhero&backgroundColor=ffdfbf&accessories=sunglasses",
        "cost": 500,
        "rarity": "rare",
        "description_sq": "Bëhu superhero!",
        "description_en": "Become a superhero!"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Shkencëtar",
        "name_en": "Scientist",
        "category": "body",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=scientist&backgroundColor=c0aede&accessories=prescription02",
        "cost": 400,
        "rarity": "rare",
        "description_sq": "Për dashamirët e shkencës",
        "description_en": "For science lovers"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Artist",
        "name_en": "Artist",
        "category": "body",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=artist&backgroundColor=ffb6b9",
        "cost": 300,
        "rarity": "uncommon",
        "description_sq": "Për artistët e vegjël",
        "description_en": "For little artists"
    },
    
    # HAIR STYLES
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Flokë të Shkurtra",
        "name_en": "Short Hair",
        "category": "hair",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=short-hair&top=shortHairShortFlat",
        "cost": 50,
        "rarity": "common",
        "description_sq": "Flokë klasike të shkurtra",
        "description_en": "Classic short hair"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Flokë të Gjata",
        "name_en": "Long Hair",
        "category": "hair",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=long-hair&top=longHairStraight",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Flokë të bukura të gjata",
        "description_en": "Beautiful long hair"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Flokë Kaçurrela",
        "name_en": "Curly Hair",
        "category": "hair",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=curly&top=longHairCurly",
        "cost": 150,
        "rarity": "uncommon",
        "description_sq": "Flokë kaçurrela të bukura",
        "description_en": "Beautiful curly hair"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Flokë me Ngjyrë",
        "name_en": "Colored Hair",
        "category": "hair",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=colored&top=longHairStraight2&hairColor=pinkPastel",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Flokë me ngjyra fantastike!",
        "description_en": "Fantastic colored hair!"
    },
    
    # ACCESSORIES
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Syze Dielli",
        "name_en": "Sunglasses",
        "category": "accessory",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=sunglasses&accessories=sunglasses",
        "cost": 200,
        "rarity": "uncommon",
        "description_sq": "Syze të bukura dielli",
        "description_en": "Cool sunglasses"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Syze Leximi",
        "name_en": "Reading Glasses",
        "category": "accessory",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=reading&accessories=prescription02",
        "cost": 150,
        "rarity": "common",
        "description_sq": "Për lexuesit e zellshëm",
        "description_en": "For avid readers"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kapelë Magjike",
        "name_en": "Magic Hat",
        "category": "accessory",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=magic-hat&top=hat",
        "cost": 400,
        "rarity": "rare",
        "description_sq": "Kapelë e vërtetë magjike!",
        "description_en": "Real magic hat!"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kurorë",
        "name_en": "Crown",
        "category": "accessory",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=crown&top=winterHat2",
        "cost": 1000,
        "rarity": "legendary",
        "description_sq": "Për mbretër dhe mbretëresha!",
        "description_en": "For kings and queens!"
    },
    
    # CLOTHES
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Bluze e Kuqe",
        "name_en": "Red T-Shirt",
        "category": "clothes",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=red-shirt&clotheColor=red",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Bluze klasike e kuqe",
        "description_en": "Classic red t-shirt"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Bluze e Gjelbër",
        "name_en": "Green T-Shirt",
        "category": "clothes",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=green-shirt&clotheColor=green",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Bluze e gjelbër natyrore",
        "description_en": "Natural green t-shirt"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kostum Superhero",
        "name_en": "Superhero Costume",
        "category": "clothes",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=hero-costume&clotheType=graphicShirt&clotheColor=blue01",
        "cost": 500,
        "rarity": "rare",
        "description_sq": "Vish si superhero!",
        "description_en": "Dress like a superhero!"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Fustan Princeshe",
        "name_en": "Princess Dress",
        "category": "clothes",
        "image_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=princess&clotheColor=pinkLight",
        "cost": 600,
        "rarity": "rare",
        "description_sq": "Fustan i vërtetë princeshe!",
        "description_en": "Real princess dress!"
    },
    
    # BACKGROUNDS
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Qiell me Yje",
        "name_en": "Starry Sky",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1419242902214-272b3f66ee7a?w=400&h=400&fit=crop",
        "cost": 200,
        "rarity": "uncommon",
        "description_sq": "Qiell me yje të bukur",
        "description_en": "Beautiful starry sky"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Pylli Gjelbër",
        "name_en": "Green Forest",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1511497584788-876760111969?w=400&h=400&fit=crop",
        "cost": 250,
        "rarity": "uncommon",
        "description_sq": "Pyje e gjelbër shqiptare",
        "description_en": "Albanian green forest"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Plazh Shqiptar",
        "name_en": "Albanian Beach",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=400&h=400&fit=crop",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Plazhet e bukura shqiptare",
        "description_en": "Beautiful Albanian beaches"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Malet Shqiptare",
        "name_en": "Albanian Mountains",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=400&fit=crop",
        "cost": 350,
        "rarity": "rare",
        "description_sq": "Malet madhështore shqiptare",
        "description_en": "Majestic Albanian mountains"
    }
]


async def populate_avatars():
    """Populate enhanced avatars in database"""
    print("🚀 Starting avatar population...")
    print("=" * 60)
    
    # Clear existing items (optional)
    # await db.avatar_items.delete_many({})
    # print("Cleared existing items")
    
    # Insert new items
    inserted_count = 0
    for item in ENHANCED_AVATARS:
        # Check if item already exists
        existing = await db.avatar_items.find_one({"name_en": item["name_en"]})
        if not existing:
            await db.avatar_items.insert_one(item)
            inserted_count += 1
            print(f"✅ Added: {item['name_sq']} ({item['category']}) - {item['cost']} coins")
    
    print("\n" + "=" * 60)
    print(f"✅ Population complete! {inserted_count} new items added.")
    
    # Count total
    total_items = await db.avatar_items.count_documents({})
    print(f"📊 Total items in shop: {total_items}")
    
    # Count by category
    categories = await db.avatar_items.distinct("category")
    print("\n📦 Items by category:")
    for category in categories:
        count = await db.avatar_items.count_documents({"category": category})
        print(f"   {category}: {count} items")


async def main():
    """Main function"""
    try:
        await populate_avatars()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
