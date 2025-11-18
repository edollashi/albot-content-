"""
Update all users with hashed passwords
For demo: All passwords will be "albot2024"
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from auth_utils import hash_password

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def update_passwords():
    """Update all users with hashed passwords"""
    print("=" * 70)
    print("🔐 DUKE PËRDITËSUAR PASSWORDS")
    print("=" * 70)
    
    # Default password for all users (demo)
    default_password = "albot2024"
    hashed_password = hash_password(default_password)
    
    print(f"\n🔑 Password demo për të gjithë: {default_password}")
    print(f"🔒 Hashed: {hashed_password[:50]}...")
    
    # Update all users
    result = await db.users_clean.update_many(
        {},
        {"$set": {"password_hash": hashed_password}}
    )
    
    print(f"\n✅ U përditësuan {result.modified_count} përdorues")
    
    # Show login credentials
    print("\n" + "=" * 70)
    print("🔑 KREDENCIALE PËR TESTIM")
    print("=" * 70)
    
    # Teacher
    teacher = await db.users_clean.find_one({"role": "teacher"}, {"_id": 0})
    if teacher:
        print(f"\n👩‍🏫 MËSUESE:")
        print(f"   Email: {teacher['email']}")
        print(f"   Password: {default_password}")
        print(f"   Roli: Teacher")
    
    # Parent
    parent = await db.users_clean.find_one({"role": "parent"}, {"_id": 0})
    if parent:
        print(f"\n👪 PRIND:")
        print(f"   Email: {parent['email']}")
        print(f"   Password: {default_password}")
        print(f"   Roli: Parent")
    
    # A few students
    students = await db.users_clean.find({"role": "student"}, {"_id": 0}).to_list(3)
    if students:
        print(f"\n👨‍🎓 NXËNËS (shembuj):")
        for student in students:
            print(f"   Email: {student['email']}")
            print(f"   Password: {default_password}")
    
    print("\n" + "=" * 70)
    print("✅ Të gjithë mund të login-ojnë me password: albot2024")
    print("=" * 70)


async def main():
    """Main function"""
    try:
        await update_passwords()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
