"""
Create all 26 parents for the 26 students
Each parent is linked to their child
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


async def create_all_parents():
    """Create parent for each student"""
    print("=" * 70)
    print("👪 DUKE KRIJUAR TË GJITHË PRINDËRIT")
    print("=" * 70)
    
    # Get all students
    students = await db.users_clean.find({"role": "student"}, {"_id": 0}).to_list(100)
    
    default_password = "albot2024"
    hashed_password = hash_password(default_password)
    
    created_count = 0
    
    for student in students:
        # Create parent email from student name
        student_name = student['first_name'].lower()
        if student.get('last_name'):
            student_name += "." + student['last_name'].lower().replace(" ", ".")
        
        parent_email = f"prind.{student_name}@albot.edu"
        parent_id = f"parent-{student['id'].replace('student-', '')}"
        
        # Check if parent already exists
        existing = await db.users_clean.find_one({"id": parent_id})
        if existing:
            print(f"   ⏭️  Ekziston: {parent_email}")
            continue
        
        # Create parent
        parent = {
            "id": parent_id,
            "first_name": "Prindi i",
            "last_name": student['first_name'],
            "email": parent_email,
            "role": "parent",
            "password_hash": hashed_password,
            "class_id": None,
            "grade": None,
            "children_ids": [student['id']],
            "created_at": student['created_at']
        }
        
        await db.users_clean.insert_one(parent)
        created_count += 1
        
        print(f"   ✅ {created_count}. {parent['first_name']} {parent['last_name']}")
        print(f"      Email: {parent_email}")
        print(f"      Fëmija: {student['first_name']} {student.get('last_name', '')}")
    
    print("\n" + "=" * 70)
    print(f"✅ U krijuan {created_count} prindër të rinj!")
    print(f"📊 Total prindër në sistem: {await db.users_clean.count_documents({'role': 'parent'})}")
    print("\n🔑 Të gjithë prindërit përdorin password: albot2024")
    print("=" * 70)


async def main():
    """Main function"""
    try:
        await create_all_parents()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
