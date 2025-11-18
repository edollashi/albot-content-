"""
Populate Clean Data for Attendance & Grades System
Teacher: Teuta Molla
Class: 2A
Students: 26 real students
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from models_attendance_grades import User, Class

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def populate_data():
    """Populate clean data"""
    print("=" * 70)
    print("🎓 DUKE KRIJUAR TË DHËNA TË PASTRA")
    print("=" * 70)
    
    # Step 1: Create Teacher - Teuta Molla
    print("\n👩‍🏫 Duke krijuar mësuesen...")
    teacher = User(
        id="teacher-teuta-molla",
        first_name="Teuta",
        last_name="Molla",
        email="teuta.molla@albot.edu",
        role="teacher"
    )
    
    await db.users_clean.delete_one({"id": teacher.id})
    await db.users_clean.insert_one(teacher.model_dump())
    print(f"   ✅ {teacher.first_name} {teacher.last_name} - Mësuese e Përgjithshme")
    
    # Step 2: Create Class 2A
    print("\n🏫 Duke krijuar klasën...")
    classroom = Class(
        id="class-2a-teuta",
        grade="2",
        section="A",
        teacher_id=teacher.id,
        teacher_name=f"{teacher.first_name} {teacher.last_name}",
        school_year="2024-2025"
    )
    
    await db.classes_clean.delete_one({"id": classroom.id})
    await db.classes_clean.insert_one(classroom.model_dump())
    print(f"   ✅ Klasa {classroom.grade}{classroom.section} - Viti Shkollor {classroom.school_year}")
    
    # Step 3: Create 26 Students
    print("\n👨‍🎓 Duke krijuar 26 nxënës...")
    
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
    
    for i, name in enumerate(students_raw, 1):
        name = name.strip()
        parts = name.split()
        
        if len(parts) >= 2:
            first_name = parts[0].capitalize()
            last_name = " ".join(parts[1:]).capitalize()
        else:
            first_name = parts[0].capitalize()
            last_name = ""
        
        email_part = name.lower().replace(" ", ".")
        email = f"{email_part}@student.albot.edu"
        
        student = User(
            id=f"student-2a-{i:02d}",
            first_name=first_name,
            last_name=last_name,
            email=email,
            role="student",
            class_id=classroom.id,
            grade="2"
        )
        
        await db.users_clean.delete_one({"id": student.id})
        await db.users_clean.insert_one(student.model_dump())
        
        full_name = f"{student.first_name} {student.last_name}".strip()
        print(f"   {i:2d}. {full_name}")
    
    # Step 4: Create a sample parent
    print("\n👪 Duke krijuar një prind shembull...")
    parent = User(
        id="parent-aldi",
        first_name="Prindi",
        last_name="i Aldit",
        email="parent.aldi@albot.edu",
        role="parent",
        children_ids=["student-2a-01"]  # Aldi
    )
    
    await db.users_clean.delete_one({"id": parent.id})
    await db.users_clean.insert_one(parent.model_dump())
    print(f"   ✅ {parent.first_name} {parent.last_name} (prind i Aldit)")
    
    # Summary
    print("\n" + "=" * 70)
    print("✅ TË DHËNAT U KRIJUAN ME SUKSES!")
    print("=" * 70)
    print(f"\n📊 Përmbledhje:")
    print(f"   👩‍🏫 Mësues: 1 (Teuta Molla)")
    print(f"   🏫 Klasa: 1 (Klasa 2A)")
    print(f"   👨‍🎓 Nxënës: 26")
    print(f"   👪 Prindër: 1")
    
    print(f"\n🔑 Kredenciale për testim:")
    print(f"   Mësuese: teacher-teuta-molla")
    print(f"   Nxënës: student-2a-01 deri student-2a-26")
    print(f"   Prind: parent-aldi")
    
    print(f"\n🔗 API Endpoints për testim:")
    print(f"   GET  /api/attendance-grades/users/teacher-teuta-molla")
    print(f"   GET  /api/attendance-grades/classes?teacher_id=teacher-teuta-molla")
    print(f"   GET  /api/attendance-grades/students?class_id=class-2a-teuta")
    print(f"   POST /api/attendance-grades/attendance")
    print(f"   POST /api/attendance-grades/grades")
    print("=" * 70)


async def main():
    """Main function"""
    try:
        await populate_data()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
