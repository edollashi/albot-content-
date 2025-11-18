"""
Remove all old avatar items and keep only robot parts
Clean the shop to only have robot customization items
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def clean_and_keep_robots():
    """Remove all non-robot items"""
    print("🧹 Duke pastruar dyqanin...")
    print("=" * 70)
    
    # Categories to REMOVE (old items)
    categories_to_remove = [
        "body",           # Ngjyrat emoji
        "face",           # Fytyrat emoji
        "hair",           # Flokët
        "clothes",        # Rrobat e zakonshme
        "accessory"       # Aksesorët e vjetër (jo robot)
    ]
    
    # Categories to KEEP (robot items)
    categories_to_keep = [
        "robot_head",
        "robot_body", 
        "robot_arms",
        "robot_legs",
        "robot_accessory",
        "robot_effect",
        "background"
    ]
    
    print("\n🗑️ Duke hequr artikujt e vjetër...")
    total_deleted = 0
    
    for category in categories_to_remove:
        result = await db.avatar_items.delete_many({"category": category})
        if result.deleted_count > 0:
            print(f"   ❌ Hequr {result.deleted_count} artikuj nga '{category}'")
            total_deleted += result.deleted_count
    
    print(f"\n✅ Gjithsej u hoqën: {total_deleted} artikuj të vjetër")
    
    # Count remaining items by category
    print("\n📦 Artikujt që mbetën në dyqan:")
    remaining_total = 0
    
    for category in categories_to_keep:
        count = await db.avatar_items.count_documents({"category": category})
        if count > 0:
            print(f"   ✅ {category}: {count} artikuj")
            remaining_total += count
    
    print(f"\n📊 Total artikuj në dyqan: {remaining_total}")
    print("\n🎉 Dyqani tani ka vetëm pjesë robotësh!")


async def main():
    """Main function"""
    try:
        await clean_and_keep_robots()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
