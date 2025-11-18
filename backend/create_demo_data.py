"""
Create Demo Data for Testing
Creates demo teacher, class, and students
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


async def create_demo_data():
    """Create demo teacher, class, and students"""
    print("🎓 Duke krijuar të dhëna demo...")
    print("=" * 70)
    
    # Create demo teacher
    teacher = {
        "id": "teacher-demo-1",
        "first_name": "Marko",
        "last_name": "Hoxha",
        "email": "marko.hoxha@albot.edu",
        "password_hash": "demo_password",  # In real app, this would be hashed
        "role": "teacher",
        "subjects": ["math", "albanian"],
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    
    await db.users.update_one(
        {"id": teacher["id"]},
        {"$set": teacher},
        upsert=True
    )
    print(f"✅ Mësues: {teacher['first_name']} {teacher['last_name']}")
    
    # Create demo class
    demo_class = {
        "id": "class-demo-2a",
        "grade": "2",
        "section": "A",
        "teacher_id": "teacher-demo-1",
        "school_year": "2024-2025",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    
    await db.classes.update_one(
        {"id": demo_class["id"]},
        {"$set": demo_class},
        upsert=True
    )
    print(f"✅ Klasa: {demo_class['grade']}{demo_class['section']}")
    
    # Create demo students
    students = [
        {"first_name": "Andi", "last_name": "Kola", "email": "andi.kola@student.albot.edu"},
        {"first_name": "Besa", "last_name": "Meta", "email": "besa.meta@student.albot.edu"},
        {"first_name": "Dritan", "last_name": "Beqiri", "email": "dritan.beqiri@student.albot.edu"},
        {"first_name": "Era", "last_name": "Rama", "email": "era.rama@student.albot.edu"},
        {"first_name": "Fatos", "last_name": "Nushi", "email": "fatos.nushi@student.albot.edu"},
        {"first_name": "Gerta", "last_name": "Dervishi", "email": "gerta.dervishi@student.albot.edu"},
        {"first_name": "Ilir", "last_name": "Shala", "email": "ilir.shala@student.albot.edu"},
        {"first_name": "Jonida", "last_name": "Zeneli", "email": "jonida.zeneli@student.albot.edu"},
        {"first_name": "Kledi", "last_name": "Hoxha", "email": "kledi.hoxha@student.albot.edu"},
        {"first_name": "Luana", "last_name": "Gjoka", "email": "luana.gjoka@student.albot.edu"}
    ]
    
    print("\n📚 Duke shtuar nxënës:")
    for i, student_data in enumerate(students, 1):
        student = {
            "id": f"student-demo-{i}",
            "first_name": student_data["first_name"],
            "last_name": student_data["last_name"],
            "email": student_data["email"],
            "password_hash": "demo_password",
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
        
        print(f"   {i}. {student['first_name']} {student['last_name']}")
    
    # Create demo parent
    parent = {
        "id": "parent-demo-1",
        "first_name": "Altin",
        "last_name": "Kola",
        "email": "altin.kola@parent.albot.edu",
        "password_hash": "demo_password",
        "role": "parent",
        "children_ids": ["student-demo-1"],  # Parent of Andi Kola
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    
    await db.users.update_one(
        {"id": parent["id"]},
        {"$set": parent},
        upsert=True
    )
    print(f"\n✅ Prind: {parent['first_name']} {parent['last_name']} (prind i Andi Kola)")
    
    print("\n" + "=" * 70)
    print("✅ Të dhënat demo u krijuan me sukses!")
    print("\n📊 Përmbledhje:")
    print(f"   👨‍🏫 Mësues: 1")
    print(f"   🏫 Klasa: 1 (Klasa 2A)")
    print(f"   👨‍🎓 Nxënës: {len(students)}")
    print(f"   👪 Prindër: 1")
    
    print("\n🔑 Kredencialet për testim:")
    print(f"   Mësues: teacher-demo-1")
    print(f"   Nxënës: student-demo-1 deri student-demo-{len(students)}")
    print(f"   Prind: parent-demo-1")


async def main():
    """Main function"""
    try:
        await create_demo_data()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
