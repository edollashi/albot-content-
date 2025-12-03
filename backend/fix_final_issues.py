"""
Fix final content issues in Albanian lessons
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

async def fix_all():
    client = AsyncIOMotorClient(os.environ['MONGO_URL'])
    db = client[os.environ['DB_NAME']]
    
    print("Rregullimi i çështjeve të fundit...")
    print("=" * 70)
    
    # Fix 1: Update punctuation rules to include ! and ?
    lesson1 = await db.curriculum.find_one({"lesson_id": "albanian_g2_l03_shkronja_pika"})
    if lesson1:
        content = lesson1.get('content', [])
        for item in content:
            if 'Rregullat' in item.get('title', '') and 'rules' in item:
                # Update the rule about sentence endings
                item['rules'] = [
                    "Çdo fjali fillon me shkronjë të madhe",
                    "Çdo fjali mbaron me pikë (.), pikëpyetje (?) ose pikëçuditje (!)",
                    "Emrat e njerëzve fillojnë me shkronjë të madhe",
                    "Emrat e vendeve fillojnë me shkronjë të madhe"
                ]
        await db.curriculum.update_one(
            {"lesson_id": "albanian_g2_l03_shkronja_pika"},
            {"$set": {"content": content}}
        )
        print("✅ Fixed: Punctuation rules now include ! and ?")
    
    # Fix 2: Correct the vowel examples
    lesson2 = await db.curriculum.find_one({"id": "02aeb3f5-aebe-4771-803e-2694196e8be6"})
    if lesson2:
        content = lesson2.get('content', [])
        for item in content:
            if item.get('type') == 'example' and 'examples' in item:
                # Fix the examples
                item['examples'] = [
                    "A - Ari (gold)",
                    "E - Elb (barley)",
                    "I - Isa (Jesus)",
                    "O - Ora (hour)",
                    "U - Ura (bridge)"
                ]
        await db.curriculum.update_one(
            {"id": "02aeb3f5-aebe-4771-803e-2694196e8be6"},
            {"$set": {"content": content}}
        )
        print("✅ Fixed: Vowel examples corrected (Ari=gold, not cat)")
    
    # Fix 3: Remove answer validation for practice slides (free text)
    # Make sure practice slides don't require specific answers
    lessons = await db.curriculum.find({"subject_id": "albanian"}).to_list(100)
    fixed_count = 0
    for lesson in lessons:
        content = lesson.get('content', [])
        modified = False
        for item in content:
            if item.get('type') == 'interactive' and item.get('title') in ['Praktikë', 'Ushtrim']:
                # Remove answer field or set it to empty for free text
                if 'answer' in item:
                    item['answer'] = ''  # Empty means no validation
                    modified = True
        
        if modified:
            await db.curriculum.update_one(
                {"_id": lesson['_id']},
                {"$set": {"content": content}}
            )
            fixed_count += 1
    
    print(f"✅ Fixed: {fixed_count} lessons - removed answer validation for practice")
    
    print("\n✅ Të gjitha rregullimet u bënë!")
    client.close()

if __name__ == "__main__":
    asyncio.run(fix_all())
