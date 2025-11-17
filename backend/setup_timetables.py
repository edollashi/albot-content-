"""
Create Demo Classes and Timetables for Grades 1-12
"""

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
import requests

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Backend API
API_URL = "https://learning-platform-23.preview.emergentagent.com/api"


async def create_all_demo_classes():
    """Create demo classes for grades 1-12"""
    print("🏫 Creating Demo Classes for All Grades (1-12)...")
    
    created = 0
    
    for grade in range(1, 13):
        class_id = f"class-{grade}a"
        
        # Check if exists
        existing = await db.classes.find_one({"id": class_id})
        if existing:
            print(f"  ⚠️  Class {grade}A already exists")
            continue
        
        # Create class
        class_doc = {
            "id": class_id,
            "grade": grade,
            "section": "A",
            "academic_year": "2024-2025",
            "school_id": "demo-school",
            "teacher_id": "demo-teacher",
            "student_ids": [],
            "student_count": 0
        }
        
        await db.classes.insert_one(class_doc)
        created += 1
        print(f"  ✅ Created Class {grade}A")
    
    print(f"\n✅ Total classes created: {created}")
    return created


async def generate_all_timetables():
    """Generate timetables for all classes"""
    print("\n📅 Generating Timetables for All Classes...")
    
    generated = 0
    
    for grade in range(1, 13):
        class_id = f"class-{grade}a"
        
        # Check if timetable already exists
        existing = await db.timetable.find_one({"class_id": class_id})
        if existing:
            print(f"  ⚠️  Timetable for Class {grade}A already exists")
            continue
        
        # Generate via API
        try:
            response = requests.post(
                f"{API_URL}/generate-timetable/{class_id}",
                params={"grade": grade},
                timeout=30
            )
            
            if response.status_code == 200:
                generated += 1
                print(f"  ✅ Generated timetable for Class {grade}A")
            else:
                print(f"  ❌ Failed for Class {grade}A: {response.status_code}")
        
        except Exception as e:
            print(f"  ❌ Error for Class {grade}A: {e}")
    
    print(f"\n✅ Total timetables generated: {generated}")
    return generated


async def verify_setup():
    """Verify all classes and timetables"""
    print("\n🔍 Verifying Setup...")
    
    # Count classes
    total_classes = await db.classes.count_documents({})
    print(f"  Total classes in DB: {total_classes}")
    
    # Count timetables
    total_timetables = await db.timetable.count_documents({})
    print(f"  Total timetable entries in DB: {total_timetables}")
    
    # Check each grade
    print("\n  Per Grade Status:")
    for grade in range(1, 13):
        class_id = f"class-{grade}a"
        has_class = await db.classes.find_one({"id": class_id})
        has_timetable = await db.timetable.find_one({"class_id": class_id})
        
        status = "✅" if (has_class and has_timetable) else "❌"
        print(f"    {status} Grade {grade}: Class={bool(has_class)}, Timetable={bool(has_timetable)}")


if __name__ == "__main__":
    print("🚀 ALBOT EDU - Setup Demo Classes & Timetables\n")
    
    async def main():
        await create_all_demo_classes()
        await generate_all_timetables()
        await verify_setup()
        client.close()
        print("\n✅ Setup Complete!")
    
    asyncio.run(main())
