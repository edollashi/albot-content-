"""
Fix lesson: Randomize answer positions and improve question wording
"""
import asyncio
import os
import random
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def fix_lesson():
    """
    Fix the lesson:
    1. Randomize answer positions
    2. Improve question wording
    """
    print("=" * 70)
    print("🔧 DUKE NDREQUR MËSIMIN")
    print("=" * 70)
    
    # Get the lesson
    lesson = await db.enhanced_lessons.find_one({'id': 'math_klasa2_curriculum_real'})
    
    if not lesson:
        print("❌ Mësimi nuk u gjet!")
        return
    
    print(f"📚 Mësimi: {lesson['title_sq']}")
    print(f"📊 Slides: {len(lesson.get('slides', []))}")
    
    fixed_count = 0
    
    # Process each slide
    for i, slide in enumerate(lesson.get('slides', [])):
        if slide.get('type') == 'question' and slide.get('question_type') == 'multiple_choice':
            
            # Get options and correct answer
            options = slide.get('options', [])
            correct_answer = slide.get('correct_answer')
            
            if options and correct_answer:
                # Create a copy of options to shuffle
                shuffled_options = options.copy()
                random.shuffle(shuffled_options)
                
                # Update slide with shuffled options and new correct answer
                slide['options'] = shuffled_options
                slide['correct_answer'] = correct_answer  # Keep the VALUE same
                
                fixed_count += 1
                print(f"   ✅ Slide {i+1}: Randomizuar - Përgjigja tani në pozicionin {shuffled_options.index(correct_answer) + 1}")
    
    # IMPROVE SPECIFIC QUESTION WORDINGS
    for slide in lesson['slides']:
        # Fix "Sa dhjetëshe ka" question
        if 'Sa dhjetëshe ka numri 56?' in slide.get('question_sq', ''):
            slide['question_sq'] = "Numri 56 ka sa dhjetëshe? (Shembull: 56 = 5 dhjetëshe + 6 njëshes)"
            slide['explanation_sq'] = "56 = 5 dhjetëshe dhe 6 njëshes. Përgjigja: 5 dhjetëshe! 🎯"
            print(f"   📝 Përmirësuar formulimi: 'Sa dhjetëshe ka 56?'")
        
        # Fix "Sa njëshes ka" question
        if 'Sa njëshes ka numri 73?' in slide.get('question_sq', ''):
            slide['question_sq'] = "Numri 73 ka sa njëshes? (Shembull: 73 = 7 dhjetëshe + 3 njëshes)"
            slide['explanation_sq'] = "73 = 7 dhjetëshe dhe 3 njëshes. Përgjigja: 3 njëshes! ⭐"
            print(f"   📝 Përmirësuar formulimi: 'Sa njëshes ka 73?'")
    
    # Update in database
    await db.enhanced_lessons.update_one(
        {'id': 'math_klasa2_curriculum_real'},
        {'$set': {'slides': lesson['slides']}}
    )
    
    print("\n" + "=" * 70)
    print(f"✅ U ndreqën {fixed_count} pyetje!")
    print("🎲 Tani përgjigjet janë në pozicione të rastësishme!")
    print("📝 Formulimet janë përmirësuar!")
    print("=" * 70)


async def main():
    try:
        await fix_lesson()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
