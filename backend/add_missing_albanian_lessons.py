"""
Script to add content to empty Albanian lessons
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

async def add_lesson_content():
    client = AsyncIOMotorClient(os.environ['MONGO_URL'])
    db = client[os.environ['DB_NAME']]
    
    # Lesson 1: Shkrimi (Writing skills)
    lesson_1_content = [
        {
            "type": "text",
            "title": "Shkrimi - Art i Komunikimit",
            "text": "Shkrimi është një aftësi e rëndësishme që na ndihmon të shprehim mendimet, ndjenjat dhe idetë tona. Nëpërmjet shkrimit, ne mund të komunikojmë me të tjerët edhe kur nuk jemi të pranishëm fizikisht."
        },
        {
            "type": "image_text",
            "title": "Pse është i Rëndësishëm Shkrimi?",
            "text": "Shkrimi na ndihmon në: Të ruajmë informacion, Të ndajmë mendime me të tjerët, Të mësojmë gjëra të reja, Të krijojmë histori dhe poezi.",
            "image_url": "https://images.unsplash.com/photo-1455390582262-044cdead277a?w=800"
        },
        {
            "type": "text",
            "title": "Llojet e Shkrimit",
            "text": "Ka lloje të ndryshme shkrimesh: Shkrim narrativ (tregime), Shkrim përshkrues (përshkrime), Shkrim informues (të dhëna), Shkrim bindës (mendime)."
        },
        {
            "type": "example",
            "title": "Shembull Shkrimi të Mirë",
            "text": "Një shembull i shkrimit të qartë: 'Sot është një ditë e bukur pranverore. Dielli shkëlqen në qiell dhe zogjt këndojnë në pemë. Unë jam shumë i lumtur.'"
        },
        {
            "type": "interactive",
            "title": "Ushtrim: Shkruaj një Fjali",
            "text": "Tani është radha jote! Mendo për një gjë që të pëlqen dhe shkruaj një fjali për të."
        }
    ]
    
    # Lesson 2: Fjalia
    lesson_2_content = [
        {
            "type": "text",
            "title": "Çfarë është Fjalia?",
            "text": "Fjalia është një grup fjalësh që shpreh një mendim të plotë. Çdo fjali fillon me shkronjë të madhe dhe mbaron me shenjë pikësimi (. ! ?)"
        },
        {
            "type": "example",
            "title": "Shembuj Fjalish",
            "text": "Shembuj të fjalive: 'Unë lexoj libër.' (fjali dëftore), 'Sa e bukur është kjo lule!' (fjali habitore), 'A do të luash me mua?' (fjali pyetëse)"
        },
        {
            "type": "text",
            "title": "Pjesët Kryesore të Fjalisë",
            "text": "Fjalia ka dy pjesë kryesore: Kryefjala (kush/çfarë) dhe Kallëzuesi (çfarë bën). Shembull: 'Fëmija luan.' - Fëmija = kryefjala, luan = kallëzuesi."
        },
        {
            "type": "interactive",
            "title": "Gjej Kryefjalen",
            "text": "Lexo fjalizën: 'Macja ha peshk.' - Cila është kryefjala? (Përgjigja: Macja)"
        }
    ]
    
    # Lesson 3: Fjala dhe Fjalia
    lesson_3_content = [
        {
            "type": "text",
            "title": "Nga Fjala te Fjalia",
            "text": "Fjalët janë copëzat më të vogla që kanë kuptim. Kur bashkojmë fjalët në mënyrë të saktë, krijojmë fjali."
        },
        {
            "type": "example",
            "title": "Shembull",
            "text": "Fjalë të veçanta: qen, bukur, luan. Kur i bashkojmë: 'Qeni i bukur luan.' - Kjo është një fjali e plotë."
        },
        {
            "type": "text",
            "title": "Rëndësia e Rendit të Fjalëve",
            "text": "Rendi i fjalëve në fjali është i rëndësishëm. Krahasoni: 'Motra lexon libër' vs 'Libër motra lexon' - E para është e saktë!"
        },
        {
            "type": "interactive",
            "title": "Ushtrim: Rreshtim Fjalësh",
            "text": "Rreshto fjalët në mënyrë të saktë për të krijuar një fjali: [bukur, Lule, janë, shumë]"
        }
    ]
    
    # Lesson 4: Shkronja e Madhe dhe Shenjat e Pikësimit
    lesson_4_content = [
        {
            "type": "text",
            "title": "Shkronja e Madhe",
            "text": "Shkronjën e madhe e përdorim: Në fillim të fjalisë, Për emrat e personave (Ardit, Elda), Për emrat e vendeve (Tiranë, Shqipëri)."
        },
        {
            "type": "example",
            "title": "Shembuj",
            "text": "Të sakta: 'Agimi jeton në Durrës.' - Të pasaktë: 'agimi jeton në durrës.' (mungojnë shkronjat e mëdha)"
        },
        {
            "type": "text",
            "title": "Shenjat e Pikësimit",
            "text": "Shenjat kryesore: Pika (.) - fund i fjalisë, Pikëpyetja (?) - për pyetje, Pikëçuditja (!) - për habitje ose urdhër, Presja (,) - për të ndarë fjalët."
        },
        {
            "type": "example",
            "title": "Përdorimi i Shenjave",
            "text": "Shembuj: 'Unë jam nxënës.' (pika), 'Si quhesh?' (pikëpyetje), 'Sa e bukur!' (pikëçuditje)"
        },
        {
            "type": "interactive",
            "title": "Ushtrim: Shenja të Sakta",
            "text": "Vendos shenjën e saktë: 'A po vjen ti në shkollë__' (Përgjigja: ?)"
        }
    ]
    
    # Update lessons
    print("Updating lessons with content...")
    
    # Lesson 1: Shkrimi
    result1 = await db.curriculum.update_one(
        {"id": "38896944-9e98-4260-a5d7-a6f5e54320dc"},
        {
            "$set": {
                "content": lesson_1_content,
                "total_questions": 1,
                "estimated_time": 12,
                "total_slides": len(lesson_1_content)
            }
        }
    )
    print(f"✓ Updated 'Shkrimi': {result1.modified_count} document(s)")
    
    # Lesson 2: Fjalia
    result2 = await db.curriculum.update_one(
        {"lesson_id": "albanian_g2_l01_fjalia"},
        {
            "$set": {
                "title": "Fjalia - Si Ndërtohet dhe Përse Është e Rëndësishme",
                "content": lesson_2_content,
                "total_questions": 1,
                "estimated_time": 10,
                "total_slides": len(lesson_2_content)
            }
        }
    )
    print(f"✓ Updated 'Fjalia': {result2.modified_count} document(s)")
    
    # Lesson 3: Fjala dhe Fjalia
    result3 = await db.curriculum.update_one(
        {"lesson_id": "albanian_g2_l02_fjala_fjali"},
        {
            "$set": {
                "title": "Nga Fjala te Fjalia - Si Bashkohen Fjalët",
                "content": lesson_3_content,
                "total_questions": 1,
                "estimated_time": 10,
                "total_slides": len(lesson_3_content)
            }
        }
    )
    print(f"✓ Updated 'Nga Fjala te Fjalia': {result3.modified_count} document(s)")
    
    # Lesson 4: Shkronja dhe Pikësimi
    result4 = await db.curriculum.update_one(
        {"lesson_id": "albanian_g2_l03_shkronja_pika"},
        {
            "$set": {
                "title": "Shkronja e Madhe dhe Shenjat e Pikësimit",
                "content": lesson_4_content,
                "total_questions": 1,
                "estimated_time": 12,
                "total_slides": len(lesson_4_content)
            }
        }
    )
    print(f"✓ Updated 'Shkronja dhe Pikësimi': {result4.modified_count} document(s)")
    
    print(f"\n✅ Successfully added content to 4 Albanian lessons!")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(add_lesson_content())
