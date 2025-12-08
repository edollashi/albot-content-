"""
Add comprehensive content to empty science lessons
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

async def add_science_content():
    client = AsyncIOMotorClient(os.environ['MONGO_URL'])
    db = client[os.environ['DB_NAME']]
    
    print("Shtimi i përmbajtjes për mësimet e shkencave...")
    print("=" * 70)
    
    # Lesson 1: Trupi Ynë
    lesson1_content = [
        {
            "type": "text",
            "title": "Trupi Ynë - Një Makinë e Mahnitshme",
            "text": "Trupi ynë është si një makinë e mahnitshme që punon çdo ditë! Ai ka shumë pjesë të ndryshme që punojnë së bashku për të na mbajtur të shëndetshëm dhe aktivë.",
            "image_url": "https://images.unsplash.com/photo-1530497610245-94d3c16cda28?w=800"
        },
        {
            "type": "example",
            "title": "Pjesët Kryesore të Trupit",
            "examples": [
                "Koka - ku janë truri dhe shqisat",
                "Gjoksi - ku janë zemra dhe mushkëritë",
                "Barku - ku është stomaku dhe zorrët",
                "Krahët dhe këmbët - për të lëvizur"
            ]
        },
        {
            "type": "text",
            "title": "Si Kujdesemi për Trupin",
            "text": "Për të pasur një trup të shëndetshëm duhet: të hamë ushqime të shëndetshme, të pimë ujë të bollshëm, të flemë sa duhet, të lëmë trupin tonë çdo ditë, dhe të lajmë duart para se të hamë.",
            "image_url": "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=800"
        },
        {
            "type": "interactive",
            "title": "Praktikë",
            "question": "Shkruaj tre gjëra që bën për të kujdesur për trupin tënd çdo ditë."
        }
    ]
    
    # Lesson 2: Bota e Gjallë
    lesson2_content = [
        {
            "type": "text",
            "title": "Bota e Gjallë Përreth Nesh",
            "text": "Bota e gjallë përfshin të gjitha qeniet që rriten, hanë, lëvizin dhe riprodhojnë. Ka kafshë, bimë, insekte dhe shumë të tjera!",
            "image_url": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=800"
        },
        {
            "type": "example",
            "title": "Llojet e Qenieve të Gjalla",
            "examples": [
                "Kafshët - qen, mace, zog, peshk",
                "Bimët - pemë, lule, bari, shkurre",
                "Insektet - flutura, bletë, milingonat",
                "Mikroorganizmat - shumë të vegjël për t'i parë"
            ]
        },
        {
            "type": "text",
            "title": "Si Jetojnë Qeniet e Gjalla",
            "text": "Të gjitha qeniet e gjalla kanë nevoja të ngjashme: kanë nevojë për ushqim për të rritur, ujë për të pirë, ajër për të marrë frymë, dhe vend për të jetuar. Disa jetojnë në tokë, disa në ujë, dhe disa mund të fluturojnë në ajër!",
            "image_url": "https://images.unsplash.com/photo-1564760055775-d63b17a55c44?w=800"
        },
        {
            "type": "interactive",
            "title": "Ushtrim",
            "question": "Emërto 3 kafshë që jetojnë në ujë dhe 3 që jetojnë në tokë."
        }
    ]
    
    # Lesson 3: Materia dhe Energjia
    lesson3_content = [
        {
            "type": "text",
            "title": "Çfarë është Materia?",
            "text": "Materia është gjithçka që zë vend dhe ka peshë. Të gjitha gjërat që shohim dhe prekim janë bërë nga materia - librat, tryezat, uji, edhe ajri!",
            "image_url": "https://images.unsplash.com/photo-1635070041078-e363dbe005cb?w=800"
        },
        {
            "type": "example",
            "title": "Gjendje të Materies",
            "examples": [
                "E ngurtë - si guri, druri, akull",
                "E lëngët - si uji, qumështi, lëngu",
                "Gaz - si ajri, avulli i ujit"
            ]
        },
        {
            "type": "text",
            "title": "Çfarë është Energjia?",
            "text": "Energjia është aftësia për të bërë punë ose për të shkaktuar ndryshime. Ka lloje të ndryshme energjie: energjia e dritës (nga dielli), energjia e nxehtësisë (zjarri), energjia e lëvizjes, dhe energjia elektrike.",
            "image_url": "https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?w=800"
        },
        {
            "type": "example",
            "title": "Burime të Energjisë",
            "examples": [
                "Dielli - na jep dritë dhe nxehtësi",
                "Ushqimi - na jep energji për të lëvizur",
                "Era - energji për mullinjt e erës",
                "Uji - energji për hidrocentralet"
            ]
        },
        {
            "type": "interactive",
            "title": "Praktikë",
            "question": "Shkruaj 3 shembuj të gjërave të ngurta dhe 3 të lëngëta që përdor çdo ditë."
        }
    ]
    
    # Lesson 4: Toka dhe Qielli
    lesson4_content = [
        {
            "type": "text",
            "title": "Planeti Ynë - Toka",
            "text": "Toka është planeti ku jetojmë. Ajo ka tokë, ujë dhe ajër. Toka rrotullohet rreth vetes dhe rreth Diellit, që na jep ditën, natën dhe stinët e vitit.",
            "image_url": "https://images.unsplash.com/photo-1614730321146-b6fa6a46bcb4?w=800"
        },
        {
            "type": "example",
            "title": "Pjesët e Tokës",
            "examples": [
                "Toka e thatë - kontinentet dhe ishujt",
                "Uji - oqeanet, detet, lumenjtë, liqenet",
                "Ajri - atmosfera që na rrethon",
                "Malet, fushat, shkretëtirat"
            ]
        },
        {
            "type": "text",
            "title": "Qielli dhe Objektet Qiellore",
            "text": "Kur shikojmë lart, shohim qiellin. Ditën shohim Diellin që na jep dritë dhe nxehtësi. Natën shohim Hënën dhe yjet që shkëlqejnë. Dielli është një yll shumë i madh, ndërsa Hëna rrotullohet rreth Tokës.",
            "image_url": "https://images.unsplash.com/photo-1419242902214-272b3f66ee7a?w=800"
        },
        {
            "type": "example",
            "title": "Gjërat në Qiell",
            "examples": [
                "Dielli - ylli ynë që na jep dritë",
                "Hëna - sateliti i Tokës",
                "Yjet - trupat qiellorë që shkëlqejnë natën",
                "Retë - grumbuj uji në qiell",
                "Planetet - si Marsi, Jupiteri"
            ]
        },
        {
            "type": "interactive",
            "title": "Ushtrim",
            "question": "Përshkruaj se çfarë sheh kur shikon qiellin ditën dhe çfarë sheh natën."
        }
    ]
    
    # Update lessons
    print("Duke përditësuar mësimet...")
    
    result1 = await db.curriculum.update_one(
        {"id": "4836e458-efa0-43af-a461-8972f300130a"},
        {
            "$set": {
                "content": lesson1_content,
                "total_questions": 1,
                "estimated_time": 10,
                "total_slides": len(lesson1_content)
            }
        }
    )
    print(f"✅ Updated: Trupi Ynë ({result1.modified_count} doc)")
    
    result2 = await db.curriculum.update_one(
        {"id": "5edbae4d-8d62-4bb1-a634-15c9a777f94e"},
        {
            "$set": {
                "content": lesson2_content,
                "total_questions": 1,
                "estimated_time": 10,
                "total_slides": len(lesson2_content)
            }
        }
    )
    print(f"✅ Updated: Bota e Gjallë ({result2.modified_count} doc)")
    
    result3 = await db.curriculum.update_one(
        {"id": "b707aa11-c14f-4893-aada-f3c6e8ef69b2"},
        {
            "$set": {
                "content": lesson3_content,
                "total_questions": 1,
                "estimated_time": 12,
                "total_slides": len(lesson3_content)
            }
        }
    )
    print(f"✅ Updated: Materia dhe Energjia ({result3.modified_count} doc)")
    
    result4 = await db.curriculum.update_one(
        {"id": "d1c5b523-3807-4f70-8458-48748099d42f"},
        {
            "$set": {
                "content": lesson4_content,
                "total_questions": 1,
                "estimated_time": 12,
                "total_slides": len(lesson4_content)
            }
        }
    )
    print(f"✅ Updated: Toka dhe Qielli ({result4.modified_count} doc)")
    
    print("\n✅ Të gjitha mësimet e shkencave u shtuan!")
    client.close()

if __name__ == "__main__":
    asyncio.run(add_science_content())
