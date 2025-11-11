"""
Generate Interactive Lessons from Textbook Photos
Uses Emergent LLM Key with GPT-4o to create MyMaths-style lessons
"""
import asyncio
import os
import uuid
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
from emergentintegrations.llm.chat import LlmChat, UserMessage
from dotenv import load_dotenv

load_dotenv()

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
db = client["albot_edu"]

# Emergent LLM Key
EMERGENT_LLM_KEY = os.environ.get("EMERGENT_LLM_KEY")


# Book photos - URLs from get_assets_tool (these are the math book pages)
MATH_BOOK_PHOTOS = [
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/jpx157xa_8039cc51-2435-46b8-9dd6-25317cedf213.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/pire6o6z_d2bb6172-7319-48c9-aa34-dedc42972780.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/2639ngmy_a01a2ecd-29ca-4bba-8639-c5e7605e8860.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/2q76is72_12252a87-3f66-4b21-8749-317626094ebe.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/cw31bdez_340ef7b5-c650-41af-a338-9665afa047ea.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/8cllx1o6_7d6518fa-79d4-4ee3-b6e4-06d94e36a2eb.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/q3bul560_acdb9924-1e13-44f0-a350-8034baf6e499.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/3iviqhyy_36573373-2335-4889-89cc-6795491a20e6.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/m44un4kp_c544764a-535f-4403-b6bf-3e2252cf6157.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/e9hxs4dc_1f305400-73b2-4c9d-8d4c-c9b793e23723.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/vinrboys_ab4492f2-1959-4319-8db5-0be22b81c1c3.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/9wa10f6j_2fb81bd7-5e67-4c82-ac0b-278ebd277dd0.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/7vvafwtw_77553e25-ac59-460b-ba56-b69764bb48eb.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/hf5pwsw9_daba2771-80bb-43f2-9b6a-6dbe7a6a8085.jpeg",
    "https://customer-assets.emergentagent.com/job_techquiz-fix/artifacts/uc86yv48_5b7959e2-faab-48f2-828b-a8c05f25b4c9.jpeg",
]


async def generate_lesson_from_content(chapter_id: str, title: str, content_description: str) -> dict:
    """
    Generate an interactive lesson using GPT-4o
    """
    print(f"\n🤖 Duke gjeneruar mësimin: {title}")
    
    # Initialize LLM Chat
    chat = LlmChat(
        api_key=EMERGENT_LLM_KEY,
        session_id=f"lesson-gen-{uuid.uuid4()}",
        system_message="""Ti je një mësues ekspert i matematikës për fëmijët e klasës 2. 
Krijo mësime interaktive në stilin MyMaths me qasjen Concrete-Pictorial-Abstract (CPA).
Gjithçka duhet të jetë në gjuhën shqipe.
Përgjigju VETËM me JSON, pa tekst shtesë."""
    ).with_model("openai", "gpt-4o")
    
    # Prepare the prompt
    prompt = f"""Krijo një mësim interaktiv për temën: "{title}" ({chapter_id})

Përmbajtja: {content_description}

Formati duhet të jetë JSON me këtë strukturë:
{{
  "id": "math_2_{chapter_id}_lesson",
  "subject_id": "math",
  "grade": 2,
  "title_sq": "{title}",
  "title_en": "English translation",
  "chapter": "{chapter_id}",
  "difficulty": "beginner",
  "slides": [
    {{
      "id": "slide_1",
      "type": "teaching",
      "title_sq": "Titull",
      "content_sq": "Shpjegim i qartë për fëmijët",
      "visual_type": "number_line",
      "visual_config": {{"start": 0, "end": 20, "highlight": [5, 10]}}
    }},
    {{
      "id": "slide_2",
      "type": "question",
      "title_sq": "Pyetje",
      "question_sq": "Teksti i pyetjes?",
      "question_type": "multiple_choice",
      "options": ["Opsioni 1", "Opsioni 2", "Opsioni 3", "Opsioni 4"],
      "correct_answer": 0,
      "explanation_sq": "Shpjegim i përgjigjes së saktë"
    }}
  ]
}}

Krijo 6-8 slides: fillim me teaching, pastaj question, teaching, question, practice, summary.
Vizualizimet mund të jenë: number_line, grid, shapes, counters, diagram.
Pyetjet mund të jenë: multiple_choice, fill_blank, drag_drop, true_false.

Përgjigju VETËM me JSON, pa shpjegime."""

    user_message = UserMessage(text=prompt)
    
    try:
        response = await chat.send_message(user_message)
        
        # Parse JSON from response
        import json
        # Remove markdown code blocks if present
        response_text = response.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.startswith("```"):
            response_text = response_text[3:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        
        lesson_data = json.loads(response_text.strip())
        
        # Add metadata and missing fields for compatibility
        lesson_data["lesson_id"] = lesson_data.get("id")  # Duplicate id as lesson_id for frontend
        lesson_data["created_at"] = datetime.now(timezone.utc).isoformat()
        lesson_data["updated_at"] = datetime.now(timezone.utc).isoformat()
        lesson_data["is_active"] = True
        
        # Calculate fields for frontend display
        slides = lesson_data.get('slides', [])
        lesson_data["total_questions"] = len([s for s in slides if s.get('type') == 'question'])
        lesson_data["estimated_time"] = len(slides) * 3  # 3 min per slide estimate
        
        # Generate objectives from first 2 teaching slides
        objectives = []
        for slide in slides[:3]:
            if slide.get('type') == 'teaching' and slide.get('title_sq'):
                objectives.append(f"• {slide['title_sq']}")
        lesson_data["objectives"] = objectives[:3] if objectives else ["• Mëso konceptet bazë"]
        
        print(f"   ✅ Mësimi u gjenerua: {len(slides)} slides, {lesson_data['total_questions']} pyetje")
        return lesson_data
        
    except Exception as e:
        print(f"   ❌ Gabim në gjenerimin e mësimit: {e}")
        return None


async def generate_lessons_batch_1():
    """
    Generate first batch of 10 lessons based on the math curriculum
    """
    print("=" * 70)
    print("📚 GJENERIMI I MËSIMEVE INTERAKTIVE - BATCH 1")
    print("=" * 70)
    
    # Define lessons to generate based on curriculum
    lessons_to_generate = [
        {
            "chapter_id": "1a",
            "title": "Numërojmë me nga dhjetë dhe me nga një",
            "content": "Mëso të numërosh me dhjetësha dhe njësha deri në 100. Përdor vizualizime me grida dhe linja numerike."
        },
        {
            "chapter_id": "1b",
            "title": "Vlerat e shifrës",
            "content": "Kupto vlerën e pozitës së shifrës (dhjetësha dhe njësha). Përdor blloka dhe diagrama."
        },
        {
            "chapter_id": "2a",
            "title": "Numra tek dhe numra çift",
            "content": "Identifiko numrat tek dhe çift. Përdor vizualizime me çifte objektesh."
        },
        {
            "chapter_id": "2b",
            "title": "Dyfishat",
            "content": "Mëso konceptin e dyfishimit (doubling). Përdor vizualizime me pasqyra dhe çifte."
        },
        {
            "chapter_id": "2c",
            "title": "Renditim dhe gjejmë numrat ndërmjet",
            "content": "Rendis numrat dhe gjej numrat që mungojnë në sekuenca. Përdor linja numerike."
        },
        {
            "chapter_id": "2d",
            "title": "Më i vogël se, më i madh se",
            "content": "Krahaso numrat duke përdorur simbolet <, >, =. Përdor balancat dhe vizualizime."
        },
        {
            "chapter_id": "3a",
            "title": "Çiftet e numrave që formojnë 10",
            "content": "Gjej të gjitha çiftet e numrave që bashkë japin 10. Përdor gishtat dhe diagrama."
        },
        {
            "chapter_id": "4a",
            "title": "Një më shumë, një më pak",
            "content": "Gjej numrin që është një më shumë ose një më pak se një numër i dhënë."
        },
        {
            "chapter_id": "4b",
            "title": "Mbledhim numra të vegjël",
            "content": "Mëso të mbledhësh numra njëshifrorë. Përdor gishtat, gurrë dhe vizualizime."
        },
        {
            "chapter_id": "4c",
            "title": "Mbledhim dhe zbresim një numër 1-shifror",
            "content": "Mbledhje dhe zbritje e numrave njëshifrorë me numra dyshifrorë."
        }
    ]
    
    generated_count = 0
    
    for lesson_info in lessons_to_generate:
        lesson_data = await generate_lesson_from_content(
            chapter_id=lesson_info["chapter_id"],
            title=lesson_info["title"],
            content_description=lesson_info["content"]
        )
        
        if lesson_data:
            # Check if lesson already exists
            existing = await db.enhanced_lessons.find_one({"id": lesson_data["id"]})
            if existing:
                await db.enhanced_lessons.replace_one({"id": lesson_data["id"]}, lesson_data)
                print(f"   ♻️  Përditësuar: {lesson_data['id']}")
            else:
                await db.enhanced_lessons.insert_one(lesson_data)
                print(f"   ✅ Ruajtur: {lesson_data['id']}")
            
            generated_count += 1
        
        # Small delay between requests
        await asyncio.sleep(1)
    
    print("\n" + "=" * 70)
    print(f"✅ U gjeneruan {generated_count}/{len(lessons_to_generate)} mësime!")
    print(f"📊 Total mësime në databazë: {await db.enhanced_lessons.count_documents({})}")
    print("=" * 70)


async def generate_lessons_batch_2():
    """
    Generate second batch of 10 more lessons
    """
    print("\n" + "=" * 70)
    print("📚 GJENERIMI I MËSIMEVE INTERAKTIVE - BATCH 2")
    print("=" * 70)
    
    lessons_to_generate = [
        {
            "chapter_id": "4d",
            "title": "Mbledhim dy numra 2-shifrorë",
            "content": "Mbledhje e numrave dyshifrorë. Përdor metodën e ndarjes në dhjetësha dhe njësha."
        },
        {
            "chapter_id": "5a",
            "title": "Familje faktesh për çiftet e numrave deri në 20",
            "content": "Kupto marrëdhëniet e familjes së fakteve (fact families) për mbledhje dhe zbritje."
        },
        {
            "chapter_id": "6a",
            "title": "Shumëzimi me nga dy",
            "content": "Mëso tabelën e 2-shit. Përdor vizualizime me çifte dhe grupe."
        },
        {
            "chapter_id": "6b",
            "title": "Shumëzimi me nga pesë dhe me nga dhjetë",
            "content": "Mëso tabelat e 5-shit dhe 10-shit. Përdor ora dhe gishtat."
        },
        {
            "chapter_id": "7a",
            "title": "Gjysma e një figure",
            "content": "Kupto konceptin e gjysmës. Përdor figura gjeometrike dhe vizualizime."
        },
        {
            "chapter_id": "7c",
            "title": "Çereku dhe treçereku i një figure",
            "content": "Mëso për çerekët (1/4) dhe treçerekët (3/4). Vizualizime me figura."
        },
        {
            "chapter_id": "8a",
            "title": "Figurat (format 2D)",
            "content": "Identifiko dhe emërto figurat 2D: rreth, katror, drejtkëndësh, trekëndësh."
        },
        {
            "chapter_id": "8b",
            "title": "Trupat (format 3D)",
            "content": "Identifiko dhe emërto trupat 3D: top, kub, cilindër, kon, piramidë."
        },
        {
            "chapter_id": "9a",
            "title": "Matim me centimetra",
            "content": "Mëso të matësh gjatësinë me centimetra. Përdor vizore dhe objekte."
        },
        {
            "chapter_id": "11a",
            "title": "Sekondat dhe minutat",
            "content": "Kupto kohën: sekonda, minuta, orë. Përdor ora dhe vizualizime."
        }
    ]
    
    generated_count = 0
    
    for lesson_info in lessons_to_generate:
        lesson_data = await generate_lesson_from_content(
            chapter_id=lesson_info["chapter_id"],
            title=lesson_info["title"],
            content_description=lesson_info["content"]
        )
        
        if lesson_data:
            existing = await db.enhanced_lessons.find_one({"id": lesson_data["id"]})
            if existing:
                await db.enhanced_lessons.replace_one({"id": lesson_data["id"]}, lesson_data)
                print(f"   ♻️  Përditësuar: {lesson_data['id']}")
            else:
                await db.enhanced_lessons.insert_one(lesson_data)
                print(f"   ✅ Ruajtur: {lesson_data['id']}")
            
            generated_count += 1
        
        await asyncio.sleep(1)
    
    print("\n" + "=" * 70)
    print(f"✅ U gjeneruan {generated_count}/{len(lessons_to_generate)} mësime shtesë!")
    print(f"📊 Total mësime në databazë: {await db.enhanced_lessons.count_documents({})}")
    print("=" * 70)


async def main():
    """Main function"""
    try:
        print("\n🚀 Fillim i gjenerimit të mësimeve interaktive...")
        print(f"🔑 Duke përdorur Emergent LLM Key: {EMERGENT_LLM_KEY[:20]}...")
        print(f"🤖 Model: GPT-4o (OpenAI)\n")
        
        # Generate batch 1 (10 lessons)
        await generate_lessons_batch_1()
        
        # Generate batch 2 (10 more lessons)
        await generate_lessons_batch_2()
        
        print("\n🎉 Gjenerimi i mësimeve u përfundua me sukses!")
        
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
