"""
Fix missing fields in existing lessons
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def fix_lessons():
    """Add missing fields to existing enhanced lessons"""
    print("=" * 70)
    print("🔧 DUKE NDREQUR MËSIMET")
    print("=" * 70)
    
    lessons = await db.enhanced_lessons.find({}).to_list(100)
    
    fixed_count = 0
    for lesson in lessons:
        updates = {}
        
        # Add lesson_id if missing
        if not lesson.get('lesson_id'):
            updates['lesson_id'] = lesson.get('id')
        
        # Calculate total_questions if missing
        slides = lesson.get('slides', [])
        if 'total_questions' not in lesson:
            updates['total_questions'] = len([s for s in slides if s.get('type') == 'question'])
        
        # Add estimated_time if missing
        if 'estimated_time' not in lesson:
            updates['estimated_time'] = len(slides) * 3
        
        # Add objectives if missing
        if 'objectives' not in lesson or not lesson.get('objectives'):
            objectives = []
            for slide in slides[:3]:
                if slide.get('type') == 'teaching' and slide.get('title_sq'):
                    objectives.append(f"• {slide['title_sq']}")
            updates['objectives'] = objectives[:3] if objectives else ["• Mëso konceptet bazë"]
        
        # Apply updates if any
        if updates:
            await db.enhanced_lessons.update_one(
                {"id": lesson['id']},
                {"$set": updates}
            )
            fixed_count += 1
            print(f"   ✅ {fixed_count}. {lesson.get('title_sq', 'Unknown')}")
    
    print("\n" + "=" * 70)
    print(f"✅ U ndreqën {fixed_count} mësime!")
    print("=" * 70)


async def main():
    try:
        await fix_lessons()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
