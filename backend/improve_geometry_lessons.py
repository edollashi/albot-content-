"""
Improve geometry lessons with better explanations and images
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

async def improve_geometry():
    client = AsyncIOMotorClient(os.environ['MONGO_URL'])
    db = client[os.environ['DB_NAME']]
    
    print("Përmirësimi i mësimeve të gjeometrisë...")
    print("=" * 70)
    
    # Comprehensive Geometry Lesson Content
    geometry_content = [
        {
            "type": "text",
            "title": "Çfarë është Gjeometria?",
            "text": "Gjeometria është shkenca e formave! Ajo na mëson për format, madhësitë dhe pozicionet e objekteve. Kudo që shikojmë, shohim forma gjeometrike - rrathë, katrorë, trekëndësha dhe shumë të tjera. Le të zbulojmë së bashku botën e mahnitshme të formave!",
            "image_url": "https://images.unsplash.com/photo-1509228468518-180dd4864904?w=800"
        },
        {
            "type": "text",
            "title": "Format 2D (Dypërmasore)",
            "text": "Format 2D janë të sheshta, si një vizatim në letër. Ato kanë vetëm gjatësi dhe gjerësi, jo thellësi. Format 2D janë si hija e një objekti në tokë. Ato kanë anë (brinjë) dhe kënd. Le t'i mësojmë disa forma të rëndësishme!",
            "image_url": "https://images.unsplash.com/photo-1635372722656-389f87a941b7?w=800"
        },
        {
            "type": "example",
            "title": "Format 2D Kryesore",
            "examples": [
                "🔴 Rrethi - nuk ka anë, vetëm një vijë rrumbullake",
                "🔺 Trekëndëshi - ka 3 anë dhe 3 kënd",
                "⬜ Katrori - ka 4 anë të barabarta dhe 4 kënd të drejta",
                "▭ Drejtkëndëshi - ka 4 anë (2 të gjata, 2 të shkurtra) dhe 4 kënd të drejta",
                "⬟ Pesëkëndëshi - ka 5 anë dhe 5 kënd"
            ],
            "image_url": "https://images.unsplash.com/photo-1596495577886-d920f1fb7238?w=800"
        },
        {
            "type": "text",
            "title": "Format 3D (Trepërmasore)",
            "text": "Format 3D janë objekte që mund t'i prekësh! Ato kanë gjatësi, gjerësi DHE thellësi. Format 3D mund të mbajmë në duar, si një top ose një kuti. Shumica e gjërave përreth nesh janë forma 3D!",
            "image_url": "https://images.unsplash.com/photo-1551269901-5c5e14c25df7?w=800"
        },
        {
            "type": "example",
            "title": "Format 3D Kryesore",
            "examples": [
                "🔮 Sfera (Topi) - e rrumbullakët nga të gjitha anët, si një top futbolli",
                "📦 Kubi - si një kuti me të gjitha anët e barabarta",
                "🎁 Kuboid - si një kuti dhurate, më i gjatë se kubi",
                "🔺 Piramida - si piramida e Egjiptit, me bazë dhe anë që takohen në majë",
                "🥫 Cilindri - si një kanaçe, me rrathë në krye dhe poshtë"
            ],
            "image_url": "https://images.unsplash.com/photo-1581368135153-a506cf13b1e1?w=800"
        },
        {
            "type": "text",
            "title": "Format në Jetën e Përditshme",
            "text": "Format gjeometrike janë kudo përreth nesh! Shiko rreth teje: dritarja është drejtkëndësh, orët janë rrethore, tryeza mund të jetë katror. Listat, letrova dhe top i futbollit - të gjitha janë forma gjeometrike. Duke njohur format, e kuptojmë më mirë botën!",
            "image_url": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=800"
        },
        {
            "type": "example",
            "title": "Shembuj nga Jeta Reale",
            "examples": [
                "Tryeza e dhomës - drejtkëndësh (2D) ose kuboid (3D)",
                "Topi i futbollit - sferë (3D)",
                "Porta - drejtkëndësh (2D)",
                "Kutia e lecrove - kuboid (3D)",
                "Pjata - rreth (2D)",
                "Çatia e shtëpisë - trekëndësh (2D) ose piramidë (3D)"
            ]
        },
        {
            "type": "interactive",
            "title": "Gjej Format!",
            "question": "Shiko rreth dhomës tënde dhe shkruaj 5 objekte që sheh. Për çdo objekt, shkruaj çfarë forme ka (p.sh. 'Dritarja - drejtkëndësh')."
        }
    ]
    
    # Update the enhanced_lessons geometry lesson
    result1 = await db.enhanced_lessons.update_one(
        {"lesson_id": "math_klasa2_gjeometria"},
        {
            "$set": {
                "slides": [
                    {
                        "id": f"slide_{i}",
                        "type": item.get("type", "teaching"),
                        "slide_type": item.get("type", "teaching"),
                        "title_sq": item.get("title"),
                        "content_sq": item.get("text", "") if item.get("type") != "example" else "\n".join([f"• {ex}" for ex in item.get("examples", [])]),
                        "image_url": item.get("image_url", ""),
                        "question_sq": item.get("question", "") if "question" in item else "",
                        "question_type": "fill_blank" if "question" in item else ""
                    }
                    for i, item in enumerate(geometry_content)
                ]
            }
        }
    )
    print(f"✅ Updated: Gjeometria - Format 2D dhe 3D ({result1.modified_count} doc)")
    
    # Add content to the empty curriculum geometry lesson
    result2 = await db.curriculum.update_one(
        {"id": "da81f50d-5a59-4328-b159-a73eabde8b15"},
        {
            "$set": {
                "content": geometry_content,
                "total_questions": 1,
                "estimated_time": 15,
                "total_slides": len(geometry_content)
            }
        }
    )
    print(f"✅ Updated: Gjeometria (curriculum) ({result2.modified_count} doc)")
    
    print("\n✅ Mësimet e gjeometrisë u përmirësuan!")
    print("   - Shtuar shpjegime të hollësishme")
    print("   - Shtuar 6 figura/imazhe")
    print("   - Shtuar shembuj nga jeta reale")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(improve_geometry())
