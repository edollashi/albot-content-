"""
Routes for Coins System and Shop
Handles: User coins, Shop items, Purchases
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorClient
import os
from datetime import datetime

router = APIRouter()
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")

# Pydantic Models
class UserCoins(BaseModel):
    user_id: str
    coins: int = 0
    total_earned: int = 0
    last_updated: str

class ShopItem(BaseModel):
    item_id: str
    name: str
    name_sq: str
    description: str
    description_sq: str
    category: str  # avatar, theme, badge, effect
    price: int
    image_url: Optional[str] = None
    icon: str
    unlocked_by_default: bool = False

class Purchase(BaseModel):
    user_id: str
    item_id: str
    purchased_at: str
    price_paid: int

class UserInventory(BaseModel):
    user_id: str
    owned_items: List[str] = []
    equipped_avatar: Optional[str] = None
    equipped_theme: Optional[str] = None

# Shop Items Database
SHOP_ITEMS = [
    # Avatars
    {
        "item_id": "avatar_rocket",
        "name": "Rocket Avatar",
        "name_sq": "Avatar Raketë",
        "description": "Fly to the stars!",
        "description_sq": "Fluturoni drejt yjeve!",
        "category": "avatar",
        "price": 500,
        "icon": "🚀",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_star",
        "name": "Star Avatar",
        "name_sq": "Avatar Yll",
        "description": "Shine bright!",
        "description_sq": "Shkëlqe ndriçuar!",
        "category": "avatar",
        "price": 300,
        "icon": "⭐",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_crown",
        "name": "Crown Avatar",
        "name_sq": "Avatar Kurorë",
        "description": "You're royalty!",
        "description_sq": "Je mbret!",
        "category": "avatar",
        "price": 1000,
        "icon": "👑",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_trophy",
        "name": "Trophy Avatar",
        "name_sq": "Avatar Trofe",
        "description": "Champion style!",
        "description_sq": "Stil kampioni!",
        "category": "avatar",
        "price": 800,
        "icon": "🏆",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_wizard",
        "name": "Wizard Avatar",
        "name_sq": "Avatar Magjistar",
        "description": "Master of knowledge!",
        "description_sq": "Mjeshtër i njohurive!",
        "category": "avatar",
        "price": 1200,
        "icon": "🧙",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_robot",
        "name": "Robot Avatar",
        "name_sq": "Avatar Robot",
        "description": "High-tech learner!",
        "description_sq": "Nxënës teknologjik!",
        "category": "avatar",
        "price": 600,
        "icon": "🤖",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_unicorn",
        "name": "Unicorn Avatar",
        "name_sq": "Avatar Njëbrirësh",
        "description": "Magical and rare!",
        "description_sq": "Magjik dhe i rrallë!",
        "category": "avatar",
        "price": 1500,
        "icon": "🦄",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_fire",
        "name": "Fire Avatar",
        "name_sq": "Avatar Zjarr",
        "description": "You're on fire!",
        "description_sq": "Je në flakë!",
        "category": "avatar",
        "price": 900,
        "icon": "🔥",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_lightning",
        "name": "Lightning Avatar",
        "name_sq": "Avatar Rrufë",
        "description": "Fast as lightning!",
        "description_sq": "I shpejtë si rrufeja!",
        "category": "avatar",
        "price": 700,
        "icon": "⚡",
        "unlocked_by_default": False
    },
    {
        "item_id": "avatar_brain",
        "name": "Brain Avatar",
        "name_sq": "Avatar Tru",
        "description": "Super smart!",
        "description_sq": "Super i zgjuar!",
        "category": "avatar",
        "price": 850,
        "icon": "🧠",
        "unlocked_by_default": False
    },
    
    # Themes
    {
        "item_id": "theme_ocean",
        "name": "Ocean Theme",
        "name_sq": "Tema Oqeani",
        "description": "Blue ocean vibes",
        "description_sq": "Ngjyrat e oqeanit",
        "category": "theme",
        "price": 400,
        "icon": "🌊",
        "unlocked_by_default": False
    },
    {
        "item_id": "theme_forest",
        "name": "Forest Theme",
        "name_sq": "Tema Pyll",
        "description": "Green nature theme",
        "description_sq": "Tema e gjelbër e natyrës",
        "category": "theme",
        "price": 400,
        "icon": "🌲",
        "unlocked_by_default": False
    },
    {
        "item_id": "theme_space",
        "name": "Space Theme",
        "name_sq": "Tema Hapësirë",
        "description": "Explore the cosmos",
        "description_sq": "Eksploro hapësirën",
        "category": "theme",
        "price": 600,
        "icon": "🌌",
        "unlocked_by_default": False
    },
    {
        "item_id": "theme_sunset",
        "name": "Sunset Theme",
        "name_sq": "Tema Perëndimi",
        "description": "Beautiful sunset colors",
        "description_sq": "Ngjyrat e bukura të perëndimit",
        "category": "theme",
        "price": 500,
        "icon": "🌅",
        "unlocked_by_default": False
    },
    
    # Special Effects
    {
        "item_id": "effect_confetti",
        "name": "Confetti Effect",
        "name_sq": "Efekt Konfeti",
        "description": "Extra confetti on correct answers!",
        "description_sq": "Konfeti shtesë për përgjigje të sakta!",
        "category": "effect",
        "price": 350,
        "icon": "🎊",
        "unlocked_by_default": False
    },
    {
        "item_id": "effect_sparkles",
        "name": "Sparkles Effect",
        "name_sq": "Efekt Shkëlqimi",
        "description": "Sparkly animations everywhere!",
        "description_sq": "Animacione shkëlqyese kudo!",
        "category": "effect",
        "price": 300,
        "icon": "✨",
        "unlocked_by_default": False
    }
]

@router.get("/coins/{user_id}")
async def get_user_coins(user_id: str):
    """Get user's current coins"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    try:
        user_coins = await db.user_coins.find_one({"user_id": user_id}, {"_id": 0})
        
        if not user_coins:
            # Initialize coins for new user
            new_coins = {
                "user_id": user_id,
                "coins": 0,
                "total_earned": 0,
                "last_updated": datetime.utcnow().isoformat()
            }
            await db.user_coins.insert_one(new_coins)
            return {"coins": 0, "total_earned": 0}
        
        return {"coins": user_coins.get("coins", 0), "total_earned": user_coins.get("total_earned", 0)}
    
    finally:
        client.close()

@router.post("/coins/{user_id}/add")
async def add_coins(user_id: str, amount: int):
    """Add coins to user account"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    try:
        user_coins = await db.user_coins.find_one({"user_id": user_id}, {"_id": 0})
        
        if not user_coins:
            # Create new record
            new_coins = {
                "user_id": user_id,
                "coins": amount,
                "total_earned": amount,
                "last_updated": datetime.utcnow().isoformat()
            }
            await db.user_coins.insert_one(new_coins)
            return {"success": True, "coins": amount, "total_earned": amount}
        
        # Update existing
        new_total = user_coins.get("coins", 0) + amount
        new_earned = user_coins.get("total_earned", 0) + amount
        
        await db.user_coins.update_one(
            {"user_id": user_id},
            {"$set": {
                "coins": new_total,
                "total_earned": new_earned,
                "last_updated": datetime.utcnow().isoformat()
            }}
        )
        
        return {"success": True, "coins": new_total, "total_earned": new_earned}
    
    finally:
        client.close()

@router.get("/shop/items")
async def get_shop_items():
    """Get all shop items"""
    return SHOP_ITEMS

@router.get("/shop/items/{category}")
async def get_shop_items_by_category(category: str):
    """Get shop items by category"""
    items = [item for item in SHOP_ITEMS if item["category"] == category]
    return items

@router.get("/inventory/{user_id}")
async def get_user_inventory(user_id: str):
    """Get user's inventory (owned items)"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    try:
        inventory = await db.user_inventory.find_one({"user_id": user_id}, {"_id": 0})
        
        if not inventory:
            # Initialize inventory
            new_inventory = {
                "user_id": user_id,
                "owned_items": [],
                "equipped_avatar": None,
                "equipped_theme": None
            }
            await db.user_inventory.insert_one(new_inventory)
            # Return without _id
            return {
                "user_id": user_id,
                "owned_items": [],
                "equipped_avatar": None,
                "equipped_theme": None
            }
        
        return inventory
    
    finally:
        client.close()

@router.post("/shop/purchase")
async def purchase_item(user_id: str, item_id: str):
    """Purchase an item from the shop"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    try:
        # Find the item
        item = next((i for i in SHOP_ITEMS if i["item_id"] == item_id), None)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        # Get user coins
        user_coins = await db.user_coins.find_one({"user_id": user_id}, {"_id": 0})
        if not user_coins or user_coins.get("coins", 0) < item["price"]:
            raise HTTPException(status_code=400, detail="Not enough coins")
        
        # Check if already owned
        inventory = await db.user_inventory.find_one({"user_id": user_id}, {"_id": 0})
        if inventory and item_id in inventory.get("owned_items", []):
            raise HTTPException(status_code=400, detail="Already owned")
        
        # Deduct coins
        new_coins = user_coins.get("coins", 0) - item["price"]
        await db.user_coins.update_one(
            {"user_id": user_id},
            {"$set": {"coins": new_coins, "last_updated": datetime.utcnow().isoformat()}}
        )
        
        # Add to inventory
        if not inventory:
            await db.user_inventory.insert_one({
                "user_id": user_id,
                "owned_items": [item_id],
                "equipped_avatar": item_id if item["category"] == "avatar" else None,
                "equipped_theme": item_id if item["category"] == "theme" else None
            })
        else:
            await db.user_inventory.update_one(
                {"user_id": user_id},
                {"$push": {"owned_items": item_id}}
            )
        
        # Record purchase
        purchase = {
            "user_id": user_id,
            "item_id": item_id,
            "purchased_at": datetime.utcnow().isoformat(),
            "price_paid": item["price"]
        }
        await db.purchases.insert_one(purchase)
        
        return {"success": True, "coins_remaining": new_coins, "item": item}
    
    finally:
        client.close()

@router.post("/inventory/equip")
async def equip_item(user_id: str, item_id: str):
    """Equip an avatar or theme"""
    client = AsyncIOMotorClient(MONGO_URL)
    DB_NAME = os.environ.get("DB_NAME", "albot_edu")

    db = client[DB_NAME]
    
    try:
        inventory = await db.user_inventory.find_one({"user_id": user_id}, {"_id": 0})
        if not inventory or item_id not in inventory.get("owned_items", []):
            raise HTTPException(status_code=400, detail="Item not owned")
        
        # Find item to determine category
        item = next((i for i in SHOP_ITEMS if i["item_id"] == item_id), None)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        # Equip based on category
        if item["category"] == "avatar":
            await db.user_inventory.update_one(
                {"user_id": user_id},
                {"$set": {"equipped_avatar": item_id}}
            )
        elif item["category"] == "theme":
            await db.user_inventory.update_one(
                {"user_id": user_id},
                {"$set": {"equipped_theme": item_id}}
            )
        
        return {"success": True, "equipped": item_id}
    
    finally:
        client.close()
