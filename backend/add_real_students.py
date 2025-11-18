"""
Add Real Students to Class 2A
Adds actual student names provided by teacher
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
import uuid
from datetime import datetime, timezone

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def add_real_students():
    """Add real students from Class 2A"""
    print("👨‍🎓 Duke shtuar nxënësit e vërtetë...")
    print("=" * 70)
    
    # First, delete old demo students
    print("\n🗑️ Duke fshirë nxënësit demo të vjetër...")
    result = await db.users.delete_many({"id": {"$regex": "^student-demo-"}})
    print(f"   Fshirë: {result.deleted_count} nxënës demo")
    
    # Delete their avatars too
    await db.user_avatars.delete_many({"user_id": {"$regex": "^student-demo-"}})
    
    # Real students list (with full names where available)
    students_raw = [
        "ALDI",
        "AMEIS LEVONJA",
        "AMEIS SPAHIU",
        "AMELA",
        "ARIA",
        "ARMANDO",
        "ARSEO",
        "DEAN",
        "DEVI",
        "ELJON",
        "ELOIS DEMIRLIKA",
        "ELOIS XHEPA",
        "ELOISE",
        "EMIR",
        "ENRI",
        "EVA",
        "GERALD",
        "IRENA",
        "JASEMINA",
        "KATALEA",
        "KEJSAN",
        "MATEO",
        "NOEMI",
        "ORKIDERIO",
        "SANTI",
        "XHOANA"
    ]
    
    # Process names
    students = []
    for name in students_raw:
        name = name.strip()
        parts = name.split()
        
        if len(parts) >= 2:
            # Has first and last name
            first_name = parts[0].capitalize()
            last_name = " ".join(parts[1:]).capitalize()
        else:
            # Only first name
            first_name = parts[0].capitalize()
            last_name = ""  # No last name
        
        # Create email from name
        email_part = name.lower().replace(" ", ".")
        email = f"{email_part}@student.albot.edu"
        
        students.append({
            "first_name": first_name,
            "last_name": last_name,
            "email": email
        })
    
    print(f"\n📚 Duke shtuar {len(students)} nxënës në Klasën 2A:")
    
    for i, student_data in enumerate(students, 1):
        student_id = f"student-2a-{i:02d}"
        
        student = {
            "id": student_id,
            "first_name": student_data["first_name"],
            "last_name": student_data["last_name"],
            "email": student_data["email"],
            "password_hash": "demo_password",  # In real app, would be hashed
            "role": "student",
            "class_id": "class-demo-2a",
            "grade": "2",
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        
        await db.users.update_one(
            {"id": student["id"]},
            {"$set": student},
            upsert=True
        )
        
        # Create user_avatar for each student
        avatar = {
            "id": str(uuid.uuid4()),
            "user_id": student["id"],
            "total_coins": 50,  # Start with 50 coins
            "available_coins": 50,
            "coins_spent": 0,
            "experience_points": 0,
            "level": 1,
            "owned_items": [],
            "equipped_items": {},
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        
        await db.user_avatars.update_one(
            {"user_id": student["id"]},
            {"$set": avatar},
            upsert=True
        )
        
        # Display with or without last name
        full_name = f"{student['first_name']} {student['last_name']}".strip()
        print(f"   {i:2d}. {full_name}")
    
    print("\n" + "=" * 70)
    print(f"✅ U shtuan {len(students)} nxënës të vërtetë në Klasën 2A!")
    print("\n🎓 Sistemi është gati për përdorim me nxënësit tuaj!")


async def main():
    """Main function"""
    try:
        await add_real_students()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
