"""
Initialize Avatar Shop with items
Run this script to populate the shop with avatar customization items
"""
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

SHOP_ITEMS = [
    # ============ BODY (Trupi/Ngjyrat) ============
    {
        "id": "body-yellow",
        "name_sq": "Ngjyrë e Verdhë",
        "name_en": "Yellow Color",
        "category": "body",
        "emoji": "😊",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Ngjyrë e verdhë për personazhin"
    },
    {
        "id": "body-brown",
        "name_sq": "Ngjyrë Kafe",
        "name_en": "Brown Color",
        "category": "body",
        "emoji": "🧒",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Ngjyrë kafe për personazhin"
    },
    {
        "id": "body-peach",
        "name_sq": "Ngjyrë Lëkure",
        "name_en": "Peach Color",
        "category": "body",
        "emoji": "👦",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Ngjyrë natyrale e lëkurës"
    },
    {
        "id": "body-robot",
        "name_sq": "Robot",
        "name_en": "Robot",
        "category": "body",
        "emoji": "🤖",
        "cost": 500,
        "rarity": "epic",
        "description_sq": "Bëhu një robot teknologjik!"
    },
    
    # ============ FACE (Fytyra/Shprehjet) ============
    {
        "id": "face-happy",
        "name_sq": "I Lumtur",
        "name_en": "Happy",
        "category": "face",
        "emoji": "😊",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Buzëqeshje e lumtur"
    },
    {
        "id": "face-cool",
        "name_sq": "Cool me Syze",
        "name_en": "Cool with Sunglasses",
        "category": "face",
        "emoji": "😎",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Syze dielli për të qenë cool"
    },
    {
        "id": "face-star-eyes",
        "name_sq": "Sy me Yje",
        "name_en": "Star Eyes",
        "category": "face",
        "emoji": "🤩",
        "cost": 200,
        "rarity": "rare",
        "description_sq": "Sy plot yje magjikë"
    },
    {
        "id": "face-nerd",
        "name_sq": "Nerd Inteligjent",
        "name_en": "Smart Nerd",
        "category": "face",
        "emoji": "🤓",
        "cost": 150,
        "rarity": "common",
        "description_sq": "Syze për studim"
    },
    
    # ============ HAIR (Flokët) ============
    {
        "id": "hair-short",
        "name_sq": "Flokë të Shkurtër",
        "name_en": "Short Hair",
        "category": "hair",
        "emoji": "👦",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Prerje klasike e shkurtër"
    },
    {
        "id": "hair-long",
        "name_sq": "Flokë të Gjatë",
        "name_en": "Long Hair",
        "category": "hair",
        "emoji": "👧",
        "cost": 50,
        "rarity": "common",
        "description_sq": "Flokë të gjatë dhe të bukur"
    },
    {
        "id": "hair-curly",
        "name_sq": "Flokë Kaçurrela",
        "name_en": "Curly Hair",
        "category": "hair",
        "emoji": "👨‍🦱",
        "cost": 100,
        "rarity": "common",
        "description_sq": "Kaçurrela të bukura"
    },
    {
        "id": "hair-rainbow",
        "name_sq": "Flokë Ylberi",
        "name_en": "Rainbow Hair",
        "category": "hair",
        "emoji": "🌈",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Flokë me ngjyra ylberi!"
    },
    
    # ============ ACCESSORIES (Aksesorë) ============
    {
        "id": "acc-crown",
        "name_sq": "Kurorë Mbretërore",
        "name_en": "Royal Crown",
        "category": "accessory",
        "emoji": "👑",
        "cost": 500,
        "rarity": "epic",
        "description_sq": "Kurorë për kampionë!"
    },
    {
        "id": "acc-party-hat",
        "name_sq": "Kapelë Feste",
        "name_en": "Party Hat",
        "category": "accessory",
        "emoji": "🎉",
        "cost": 150,
        "rarity": "common",
        "description_sq": "Kapelë për festë"
    },
    {
        "id": "acc-headphones",
        "name_sq": "Kufje Muzike",
        "name_en": "Headphones",
        "category": "accessory",
        "emoji": "🎧",
        "cost": 200,
        "rarity": "rare",
        "description_sq": "Dëgjo muzikën tënde"
    },
    {
        "id": "acc-wizard-hat",
        "name_sq": "Kapelë Magjistari",
        "name_en": "Wizard Hat",
        "category": "accessory",
        "emoji": "🧙",
        "cost": 400,
        "rarity": "epic",
        "description_sq": "Kapelë magjike për magjistarë"
    },
    {
        "id": "acc-graduation",
        "name_sq": "Kapelë Diplomimi",
        "name_en": "Graduation Cap",
        "category": "accessory",
        "emoji": "🎓",
        "cost": 350,
        "rarity": "rare",
        "description_sq": "Për studentë të shkëlqyer"
    },
    
    # ============ BACKGROUNDS (Sfondet) ============
    {
        "id": "bg-basic",
        "name_sq": "Sfond i Thjeshtë",
        "name_en": "Basic Background",
        "category": "background",
        "emoji": "⬜",
        "cost": 0,
        "rarity": "common",
        "description_sq": "Sfond i thjeshtë"
    },
    {
        "id": "bg-stars",
        "name_sq": "Sfond me Yje",
        "name_en": "Starry Background",
        "category": "background",
        "emoji": "✨",
        "cost": 200,
        "rarity": "rare",
        "description_sq": "Yje magjikë"
    },
    {
        "id": "bg-fire",
        "name_sq": "Flakë Zjarri",
        "name_en": "Fire Background",
        "category": "background",
        "emoji": "🔥",
        "cost": 300,
        "rarity": "rare",
        "description_sq": "Flakë për kampionë"
    },
    {
        "id": "bg-rainbow",
        "name_sq": "Ylber Magjik",
        "name_en": "Magic Rainbow",
        "category": "background",
        "emoji": "🌈",
        "cost": 400,
        "rarity": "epic",
        "description_sq": "Ylber magjik"
    },
    {
        "id": "bg-trophy",
        "name_sq": "Trofetë Fitues",
        "name_en": "Trophy Winner",
        "category": "background",
        "emoji": "🏆",
        "cost": 600,
        "rarity": "legendary",
        "description_sq": "Për fitues të mëdhenj!"
    },
    {
        "id": "bg-space",
        "name_sq": "Hapësirë Kozmike",
        "name_en": "Cosmic Space",
        "category": "background",
        "emoji": "🌌",
        "cost": 500,
        "rarity": "epic",
        "description_sq": "Udhëtim në hapësirë"
    }
]

async def init_shop():
    """Initialize the avatar shop"""
    print("🛍️ Initializing Avatar Shop...")
    
    # Clear existing items
    await db.avatar_items.delete_many({})
    print("   Cleared old items")
    
    # Insert new items
    await db.avatar_items.insert_many(SHOP_ITEMS)
    print(f"   ✅ Added {len(SHOP_ITEMS)} items to shop")
    
    # Show summary
    categories = {}
    for item in SHOP_ITEMS:
        cat = item['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    print("\n📊 Shop Summary:")
    for cat, count in categories.items():
        print(f"   {cat}: {count} items")
    
    print("\n✅ Avatar Shop initialized successfully!")

if __name__ == "__main__":
    asyncio.run(init_shop())
