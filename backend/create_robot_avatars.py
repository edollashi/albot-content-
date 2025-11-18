"""
Remove Traditional Costumes and Add Robot Avatar System
Creates a fun robot customization system for kids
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


# Robot Avatar Items
ROBOT_ITEMS = [
    # ============ ROBOT HEADS (Kokat) ============
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kokë Robotike Klasike",
        "name_en": "Classic Robot Head",
        "category": "robot_head",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=classic-head&eyes=eva&mouth=smile01",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Kokë bazë robotike",
        "description_en": "Basic robot head",
        "emoji": "🤖"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kokë me Sy të Mëdhenj",
        "name_en": "Big Eyes Head",
        "category": "robot_head",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=big-eyes&eyes=bulging&mouth=grill02",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Sy të mëdhenj dhe të ëmbël",
        "description_en": "Big cute eyes",
        "emoji": "👀"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kokë me Antenë",
        "name_en": "Antenna Head",
        "category": "robot_head",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=antenna&eyes=sensor&mouth=diagram",
        "cost": 150,
        "rarity": "uncommon",
        "description_sq": "Me antenë për komunikim",
        "description_en": "With communication antenna",
        "emoji": "📡"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kokë Ekran Dixhital",
        "name_en": "Digital Screen Head",
        "category": "robot_head",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=screen&eyes=dizzy&mouth=bite",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Ekran dixhital ekspresiv",
        "description_en": "Expressive digital screen",
        "emoji": "💻"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Kokë Holografike",
        "name_en": "Holographic Head",
        "category": "robot_head",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=hologram&eyes=happy&mouth=smile02",
        "cost": 500,
        "rarity": "epic",
        "description_sq": "Kokë holografike futuristike!",
        "description_en": "Futuristic holographic head!",
        "emoji": "✨"
    },
    
    # ============ ROBOT BODIES (Trupi) ============
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Trup Metalik Argjend",
        "name_en": "Silver Metal Body",
        "category": "robot_body",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=silver-body&colors=silver",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Trup bazë metalik",
        "description_en": "Basic metal body",
        "emoji": "⚪"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Trup i Kaltër",
        "name_en": "Blue Body",
        "category": "robot_body",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=blue-body&colors=blue",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Trup robotik i kaltër",
        "description_en": "Blue robotic body",
        "emoji": "🔵"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Trup i Kuq",
        "name_en": "Red Body",
        "category": "robot_body",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=red-body&colors=red",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Trup robotik i kuq",
        "description_en": "Red robotic body",
        "emoji": "🔴"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Trup i Gjelbër",
        "name_en": "Green Body",
        "category": "robot_body",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=green-body&colors=green",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Trup robotik i gjelbër",
        "description_en": "Green robotic body",
        "emoji": "🟢"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Trup Ari",
        "name_en": "Golden Body",
        "category": "robot_body",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=gold-body&colors=yellow",
        "cost": 400,
        "rarity": "rare",
        "description_sq": "Trup prej ari",
        "description_en": "Golden body",
        "emoji": "🟡"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Trup Ylberi",
        "name_en": "Rainbow Body",
        "category": "robot_body",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=rainbow-body&colors=orange,yellow,green,blue,purple",
        "cost": 600,
        "rarity": "epic",
        "description_sq": "Trup me ngjyra ylberi!",
        "description_en": "Rainbow colored body!",
        "emoji": "🌈"
    },
    
    # ============ ROBOT ARMS (Krahët) ============
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Krahë të Thjeshtë",
        "name_en": "Simple Arms",
        "category": "robot_arms",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=simple-arms",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Krahë bazë robotikë",
        "description_en": "Basic robot arms",
        "emoji": "💪"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Krahë me Mjete",
        "name_en": "Tool Arms",
        "category": "robot_arms",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=tool-arms&texture=camo01",
        "cost": 200,
        "rarity": "uncommon",
        "description_sq": "Krahë me vegla të integruara",
        "description_en": "Arms with integrated tools",
        "emoji": "🔧"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Krahë me Drita LED",
        "name_en": "LED Light Arms",
        "category": "robot_arms",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=led-arms&texture=circuits",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Krahë që ndriçojnë në errësirë",
        "description_en": "Arms that glow in the dark",
        "emoji": "💡"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Krahë Rakete",
        "name_en": "Rocket Arms",
        "category": "robot_arms",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=rocket-arms&texture=solid01",
        "cost": 500,
        "rarity": "epic",
        "description_sq": "Krahë me raketë për fluturim!",
        "description_en": "Rocket arms for flight!",
        "emoji": "🚀"
    },
    
    # ============ ROBOT LEGS (Këmbët) ============
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Këmbë të Thjeshtë",
        "name_en": "Simple Legs",
        "category": "robot_legs",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=simple-legs",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Këmbë bazë robotike",
        "description_en": "Basic robot legs",
        "emoji": "🦿"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Këmbë me Rrota",
        "name_en": "Wheel Legs",
        "category": "robot_legs",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=wheel-legs&texture=dots",
        "cost": 150,
        "rarity": "uncommon",
        "description_sq": "Lëviz shpejt me rrota!",
        "description_en": "Move fast with wheels!",
        "emoji": "⚙️"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Këmbë Spring",
        "name_en": "Spring Legs",
        "category": "robot_legs",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=spring-legs&texture=camo02",
        "cost": 250,
        "rarity": "rare",
        "description_sq": "Hidhu shumë lart!",
        "description_en": "Jump very high!",
        "emoji": "⬆️"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Këmbë Propeler",
        "name_en": "Propeller Legs",
        "category": "robot_legs",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=propeller-legs&texture=circuits",
        "cost": 400,
        "rarity": "epic",
        "description_sq": "Fluturoj me propelerë!",
        "description_en": "Fly with propellers!",
        "emoji": "🚁"
    },
    
    # ============ ROBOT ACCESSORIES (Aksesorë) ============
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Jetpack",
        "name_en": "Jetpack",
        "category": "robot_accessory",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=jetpack&texture=solid02",
        "cost": 500,
        "rarity": "rare",
        "description_sq": "Fluturoj në hapësirë!",
        "description_en": "Fly to space!",
        "emoji": "🎒"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Krahë Fluturimi",
        "name_en": "Flying Wings",
        "category": "robot_accessory",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=wings&texture=camo01",
        "cost": 600,
        "rarity": "epic",
        "description_sq": "Krahë për të fluturuar!",
        "description_en": "Wings for flying!",
        "emoji": "🦅"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Shkëndija Elektrike",
        "name_en": "Electric Sparks",
        "category": "robot_effect",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=sparks&texture=circuits",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Shkëndija rreth robotit!",
        "description_en": "Sparks around robot!",
        "emoji": "⚡"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Re Dixhitale",
        "name_en": "Digital Cloud",
        "category": "robot_effect",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=cloud&texture=dots",
        "cost": 400,
        "rarity": "epic",
        "description_sq": "Re të të dhënave dixhitale!",
        "description_en": "Digital data clouds!",
        "emoji": "☁️"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Hologram Futuristik",
        "name_en": "Futuristic Hologram",
        "category": "robot_effect",
        "image_url": "https://api.dicebear.com/7.x/bottts/svg?seed=hologram-effect&texture=circuits",
        "cost": 800,
        "rarity": "legendary",
        "description_sq": "Efekt holografik i shkëlqyer!",
        "description_en": "Brilliant holographic effect!",
        "emoji": "✨"
    },
    
    # ============ BACKGROUNDS (Sfondet) ============
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Hapësirë Kozmike",
        "name_en": "Cosmic Space",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1419242902214-272b3f66ee7a?w=400&h=400&fit=crop",
        "cost": 200,
        "rarity": "uncommon",
        "description_sq": "Hapësira e jashtme",
        "description_en": "Outer space",
        "emoji": "🌌"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Qyteti Futuristik",
        "name_en": "Futuristic City",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1514565131-fce0801e5785?w=400&h=400&fit=crop",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Qytet i së ardhmes",
        "description_en": "City of the future",
        "emoji": "🏙️"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Laboratori Shkencor",
        "name_en": "Science Laboratory",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1532094349884-543bc11b234d?w=400&h=400&fit=crop",
        "cost": 250,
        "rarity": "uncommon",
        "description_sq": "Laborator për eksperimente",
        "description_en": "Laboratory for experiments",
        "emoji": "🔬"
    },
    {
        "id": str(uuid.uuid4()),
        "name_sq": "Matrica Dixhitale",
        "name_en": "Digital Matrix",
        "category": "background",
        "image_url": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=400&h=400&fit=crop",
        "cost": 500,
        "rarity": "legendary",
        "description_sq": "Matrica e të dhënave!",
        "description_en": "Data matrix!",
        "emoji": "💾"
    }
]


async def remove_traditional_and_add_robots():
    """Remove traditional costumes and add robot system"""
    print("🤖 Duke krijuar sistemin e robotëve...")
    print("=" * 70)
    
    # Step 1: Remove traditional costumes
    print("\n🗑️ Duke hequr veshjet tradicionale...")
    traditional_items = [
        "Kostum Tradicional i Kuq",
        "Fustan Tradicional Shqiptar",
        "Fustan Popullor me Lule",
        "Fustanella Tradicionale",
        "Kostum Fustanella i Plotë",
        "Kapelë Tradicionale",
        "Shami Tradicionale",
        "Shqiponja",
        "Flamuri Shqiptar"
    ]
    
    deleted_count = 0
    for item_name in traditional_items:
        result = await db.avatar_items.delete_one({"name_sq": item_name})
        if result.deleted_count > 0:
            deleted_count += 1
            print(f"   ❌ Hequr: {item_name}")
    
    print(f"\n✅ {deleted_count} veshje tradicionale u hoqën")
    
    # Step 2: Add robot items
    print("\n🤖 Duke shtuar pjesët e robotit...")
    inserted_count = 0
    
    for item in ROBOT_ITEMS:
        # Check if already exists
        existing = await db.avatar_items.find_one({"name_sq": item["name_sq"]})
        if not existing:
            await db.avatar_items.insert_one(item)
            inserted_count += 1
            print(f"   ✅ Shtuar: {item['name_sq']} ({item['category']}) - {item['cost']} monedha")
    
    print("\n" + "=" * 70)
    print(f"✅ U shtuan {inserted_count} pjesë robotike!")
    
    # Count totals
    total_items = await db.avatar_items.count_documents({})
    print(f"📊 Total artikuj në dyqan: {total_items}")
    
    # Count by category
    print("\n📦 Artikuj sipas kategorive:")
    categories = await db.avatar_items.distinct("category")
    for category in sorted(categories):
        count = await db.avatar_items.count_documents({"category": category})
        print(f"   {category}: {count} artikuj")
    
    print("\n🎉 Sistemi i robotëve u krijua me sukses!")


async def main():
    """Main function"""
    try:
        await remove_traditional_and_add_robots()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
