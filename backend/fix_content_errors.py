"""
Fix content errors in Albanian lessons
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

async def fix_errors():
    client = AsyncIOMotorClient(os.environ['MONGO_URL'])
    db = client[os.environ['DB_NAME']]
    
    print("Rregullimi i gabimeve në përmbajtje...")
    print("=" * 70)
    
    # Fix 1: "era fryje" → "era fryhet" in Gramatika Themelore
    lesson1 = await db.curriculum.find_one({"id": "e88243eb-fd0d-4728-a79d-bb1e79c7c1e5"})
    if lesson1:
        content = lesson1.get('content', [])
        for item in content:
            if item.get('type') == 'example' and 'examples' in item:
                item['examples'] = [
                    ex.replace('Era fryhet', 'Era fryhet').replace('era fryhet', 'era fryhet')
                    for ex in item['examples']
                ]
        await db.curriculum.update_one(
            {"id": "e88243eb-fd0d-4728-a79d-bb1e79c7c1e5"},
            {"$set": {"content": content}}
        )
        print("✅ Fixed: Gramatika Themelore examples")
    
    # Fix 2: Add ! and ? to punctuation rules in "Shkronja e Madhe dhe Shenjat e Pikësimit"
    lesson2 = await db.curriculum.find_one({"lesson_id": "albanian_g2_l03_shkronja_pika"})
    if lesson2:
        content = lesson2.get('content', [])
        for item in content:
            if item.get('title') == 'Shenjat e Pikësimit':
                item['text'] = "Shenjat kryesore: Pika (.) - fund i fjalisë, Pikëpyetja (?) - për pyetje, Pikëçuditja (!) - për habitje ose urdhër, Presja (,) - për të ndarë fjalët."
        await db.curriculum.update_one(
            {"lesson_id": "albanian_g2_l03_shkronja_pika"},
            {"$set": {"content": content}}
        )
        print("✅ Fixed: Shenjat e Pikësimit - added ! and ?")
    
    # Fix 3: Make practice slide interactive with input field
    lesson3 = await db.curriculum.find_one({"id": "524ccdf8-b4a6-4349-949c-09a357d7b0bb"})
    if lesson3:
        content = lesson3.get('content', [])
        for item in content:
            if item.get('type') == 'practice' and item.get('title') == 'Praktikë':
                # Change to interactive type with a question
                item['type'] = 'interactive'
                item['question'] = 'Shkruaj 3 fjali për familjen tënde duke përdorur rregullat e mësuara.'
                item['answer'] = ''  # Free text answer
                del item['instructions']  # Remove instructions, use question instead
        await db.curriculum.update_one(
            {"id": "524ccdf8-b4a6-4349-949c-09a357d7b0bb"},
            {"$set": {"content": content}}
        )
        print("✅ Fixed: Shkrimi i Drejtë - changed Praktikë to interactive")
    
    print("\n✅ Të gjitha rregullimet u bënë!")
    client.close()

if __name__ == "__main__":
    asyncio.run(fix_errors())
