"""
Populate DiasporaHub with Deep Albanian History Research
Heroes, History, Culture, and Books
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
import uuid

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Albanian Historical Figures
HISTORICAL_FIGURES = [
    {
        "id": str(uuid.uuid4()),
        "name": "Gjergj Kastrioti Skënderbeu",
        "title_sq": "Heroi Kombëtar i Shqipërisë",
        "title_en": "National Hero of Albania",
        "period": "1405-1468",
        "description_sq": "Prijësi ushtarak shqiptar që luftoi kundër Perandorisë Osmane për 25 vjet. Njihet si mbrojtësi i Evropës dhe simbol i rezistencës shqiptare.",
        "description_en": "Albanian military leader who fought against the Ottoman Empire for 25 years.",
        "achievements": [
            "Luftoi 25 vjet kundër Osmanëve",
            "Fitoi mbi 20 beteja",
            "U bë simbol i rezistencës evropiane",
            "Krijoi Lidhjen e Lezhës"
        ],
        "famous_quote": "Më mirë të vdesësh si luan, se sa të jetosh si qen!",
        "legacy": "Skënderbeu mbetet hero kombëtar dhe simbol i lirisë shqiptare. Shqiponja me dy koka në flamur i referohet atij.",
        "image_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=400",
        "category": "hero"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Naim Frashëri",
        "title_sq": "Poeti Kombëtar i Shqipërisë",
        "title_en": "National Poet of Albania",
        "period": "1846-1900",
        "description_sq": "Poeti më i madh shqiptar, kontributor kryesor i Rilindjes Kombëtare. Veprat e tij frymëzuan brezat për liri dhe identitet kombëtar.",
        "description_en": "Greatest Albanian poet, key contributor to National Renaissance.",
        "achievements": [
            "Shkroi 'Bagëti e Bujqësi'",
            "Shkroi 'Histori e Skënderbeut'",
            "Kontribuoi në Rilindjen Kombëtare",
            "Përfaqësoi letërsinë shqiptare"
        ],
        "famous_quote": "Shqipëria, moj e mjera Shqipëri, kush të ka hutue kështu?",
        "legacy": "Naimi është poet kombëtar dhe veprat e tij mësohen në të gjitha shkollat shqiptare.",
        "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400",
        "category": "poet"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Nënë Tereza",
        "title_sq": "Shenjtorja e Kalkutës",
        "title_en": "Saint of Calcutta",
        "period": "1910-1997",
        "description_sq": "Shqiptare nga Shkupi, fitoi Çmimin Nobel për Paqe për punën e saj humanitare në Indi. U shpall shenjtore nga Kisha Katolike.",
        "description_en": "Albanian from Skopje, won Nobel Peace Prize for humanitarian work in India.",
        "achievements": [
            "Çmimi Nobel për Paqe 1979",
            "Themeloi Misionaret e Bamirësisë",
            "Ndihmoi miliona njerëz në nevojë",
            "U shpall shenjtore në 2016"
        ],
        "famous_quote": "Mos prit për liderë; bëje vetë, person për person.",
        "legacy": "Nënë Tereza është simbol i dashurisë dhe bamirësisë në të gjithë botën.",
        "image_url": "https://images.unsplash.com/photo-1532635241-17e820acc59f?w=400",
        "category": "saint"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Ismail Qemali",
        "title_sq": "Themelues i Shtetit Shqiptar",
        "title_en": "Founder of Albanian State",
        "period": "1844-1919",
        "description_sq": "Politikan dhe diplomati që shpalli Pavarësinë e Shqipërisë më 28 Nëntor 1912 në Vlorë.",
        "description_en": "Politician who declared Albania's Independence on November 28, 1912.",
        "achievements": [
            "Shpalli Pavarësinë e Shqipërisë",
            "Kryeministër i parë i Shqipërisë",
            "Ngriti flamurin kombëtar në Vlorë",
            "Themeloi institucionet e para shtetërore"
        ],
        "famous_quote": "Sot Shqipëria është e lirë!",
        "legacy": "28 Nëntori është Dita e Pavarësisë së Shqipërisë falë Ismail Qemalit.",
        "image_url": "https://images.unsplash.com/photo-1509023464722-18d996393ca8?w=400",
        "category": "statesman"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Mbretëresha Teuta",
        "title_sq": "Mbretëresha Ilire Luftarake",
        "title_en": "Illyrian Warrior Queen",
        "period": "Shekulli 3 p.e.s.",
        "description_sq": "Mbretëresha e Ilirisë që luftoi me guxim kundër Romës. Njihet si një nga gratë më të fuqishme të antikitetit.",
        "description_en": "Queen of Illyria who fought bravely against Rome.",
        "achievements": [
            "Sundoi Mbretërinë Ilire",
            "Luftoi kundër Romës",
            "Udhëhoqi flotën detare",
            "Mbrojti tokat ilire"
        ],
        "famous_quote": "Ilirët nuk dorëzohen kurrë!",
        "legacy": "Teuta është simbol i fuqisë dhe guximit të grave shqiptare.",
        "image_url": "https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?w=400",
        "category": "queen"
    }
]

# Albanian History Timeline
HISTORY_TIMELINE = [
    {
        "id": str(uuid.uuid4()),
        "period": "Antikiteti (Ilirisë)",
        "years": "Shekulli 2-1 p.e.s.",
        "title_sq": "Mbretëria Ilire",
        "description_sq": "Ilirët ishin populli i lashtë që banonte në Ballkan. Kishin mbretëri të fuqishme dhe kulture të pasur.",
        "key_events": [
            "Mbretëria e Bardhylit",
            "Mbretëresha Teuta",
            "Luftrat me Romën",
            "Mbretëria e Gent"
        ],
        "importance": "Ilirët janë paraardhësit e shqiptarëve të sotëm."
    },
    {
        "id": str(uuid.uuid4()),
        "period": "Mesjeta",
        "years": "1405-1468",
        "title_sq": "Epoka e Skënderbeut",
        "description_sq": "Gjergj Kastrioti Skënderbeu luftoi 25 vjet kundër Perandorisë Osmane dhe u bë hero kombëtar.",
        "key_events": [
            "Beteja e Torviollit (1444)",
            "Krijimi i Lidhjes së Lezhës (1444)",
            "Beteja e Albulena (1457)",
            "Vdekja e Skënderbeut (1468)"
        ],
        "importance": "Skënderbeu mbrojti Evropën nga Osmanët dhe u bë simbol i lirisë."
    },
    {
        "id": str(uuid.uuid4()),
        "period": "Rilindja Kombëtare",
        "years": "1831-1912",
        "title_sq": "Lëvizja për Pavarësi",
        "description_sq": "Intelektualët shqiptarë luftuan për gjuhën, shkollat dhe pavarësinë kombëtare.",
        "key_events": [
            "Lidhja e Prizrenit (1878)",
            "Alfabeti shqip (1908)",
            "Kongresi i Manastirit (1908)",
            "Pavarësia (1912)"
        ],
        "importance": "Rilindja krijoi identitetin modern shqiptar."
    },
    {
        "id": str(uuid.uuid4()),
        "period": "Pavarësia",
        "years": "28 Nëntor 1912",
        "title_sq": "Shpallja e Pavarësisë",
        "description_sq": "Ismail Qemali ngriti flamurin shqiptar në Vlorë dhe shpalli Shqipërinë të pavarur.",
        "key_events": [
            "Ngritja e flamurit në Vlorë",
            "Formimi i qeverisë së parë",
            "Njohja ndërkombëtare",
            "Themelimi i shtetit"
        ],
        "importance": "28 Nëntori është Dita e Pavarësisë, festa më e madhe kombëtare."
    }
]

# Albanian Cultural Heritage
CULTURAL_HERITAGE = [
    {
        "id": str(uuid.uuid4()),
        "name": "Kanuni i Lekë Dukagjinit",
        "type": "Traditë",
        "description_sq": "Kod i vjetër zakonor që rregullonte jetën sociale në malet shqiptare për shekuj.",
        "importance": "Pjesë e trashëgimisë kulturore që tregon sistemin e drejtësisë tradicionale shqiptare.",
        "period": "Shekulli 15",
        "category": "tradition"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Iso-Polifonia Shqiptare",
        "type": "Muzikë",
        "description_sq": "Stil unik këndimi me shumë zëra, njohur nga UNESCO si Trashëgimi e Paprekshme e Njerëzimit.",
        "importance": "Një nga format më të vjetra të muzikës në botë, ekskluzivisht shqiptare.",
        "period": "Antikitet",
        "category": "music"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Besa Shqiptare",
        "type": "Vlerë",
        "description_sq": "Koncepti i nderit dhe fjalës së dhënë që është themelor në kulturën shqiptare.",
        "importance": "Besa është simbol i besnikërisë dhe nderit shqiptar.",
        "period": "Të gjitha kohërat",
        "category": "value"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Flamuri Shqiptar",
        "type": "Simbol",
        "description_sq": "Shqiponja me dy koka në sfond të kuq. Simbolizon forcën dhe pavarësinë.",
        "importance": "Flamuri është simbol i identitetit kombëtar që lidhet me Skënderbeun.",
        "period": "Nga Skënderbeu",
        "category": "symbol"
    }
]

# Albanian Literature - Famous Books
ALBANIAN_BOOKS = [
    {
        "id": str(uuid.uuid4()),
        "title": "Histori e Skënderbeut",
        "author": "Naim Frashëri",
        "year": "1898",
        "description_sq": "Poemë epike që tregon jetën dhe betejat e heroit kombëtar Gjergj Kastrioti Skënderbeu.",
        "why_important": "Vepra më e rëndësishme që frymëzoi brezat për liri dhe heroizëm.",
        "quote": "Aty ku vdes një shqiptar, lind një hero!",
        "genre": "Poezi epike",
        "category": "literature"
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Bagëti e Bujqësi",
        "author": "Naim Frashëri",
        "year": "1886",
        "description_sq": "Poemë pastorale që celebron bukurinë e natyrës dhe jetës fshatare shqiptare.",
        "why_important": "Vepër klasike që tregon dashurinë për tokën dhe natyrën shqiptare.",
        "quote": "O, mal i Shqipëris' e qi je krejt ar e gur...",
        "genre": "Poezi pastorale",
        "category": "literature"
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Kush e solli Doruntinën",
        "author": "Ismail Kadare",
        "year": "1980",
        "description_sq": "Roman që bazohet në legendën e vjetër shqiptare për besën dhe familjen.",
        "why_important": "Vepër moderne që lidh traditën me letërsinë bashkëkohore.",
        "quote": "Besa është ligj i amshim shqiptar.",
        "genre": "Roman",
        "category": "literature"
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Lahuta e Malcís",
        "author": "Gjergj Fishta",
        "year": "1937",
        "description_sq": "Poemë epike që tregon luftërat e malësorëve shqiptarë kundër Osmanëve.",
        "why_important": "Epo kombëtar që celebron guximin dhe rezistencën shqiptare.",
        "quote": "Pasha besën! Shqiptar jam!",
        "genre": "Poezi epike",
        "category": "literature"
    }
]


async def populate_diaspora_content():
    """Populate all DiasporaHub content"""
    print("🚀 Populating DiasporaHub with Albanian History & Culture...")
    print("=" * 60)
    
    # Insert Historical Figures
    print("\n📜 Adding Historical Figures...")
    for figure in HISTORICAL_FIGURES:
        existing = await db.historical_figures.find_one({"name": figure["name"]})
        if not existing:
            await db.historical_figures.insert_one(figure)
            print(f"✅ Added: {figure['name']}")
    
    # Insert History Timeline
    print("\n🗓️  Adding History Timeline...")
    for event in HISTORY_TIMELINE:
        existing = await db.history_timeline.find_one({"title_sq": event["title_sq"]})
        if not existing:
            await db.history_timeline.insert_one(event)
            print(f"✅ Added: {event['title_sq']}")
    
    # Insert Cultural Heritage
    print("\n🏛️  Adding Cultural Heritage...")
    for heritage in CULTURAL_HERITAGE:
        existing = await db.cultural_heritage.find_one({"name": heritage["name"]})
        if not existing:
            await db.cultural_heritage.insert_one(heritage)
            print(f"✅ Added: {heritage['name']}")
    
    # Insert Albanian Books
    print("\n📚 Adding Albanian Literature...")
    for book in ALBANIAN_BOOKS:
        existing = await db.albanian_books.find_one({"title": book["title"]})
        if not existing:
            await db.albanian_books.insert_one(book)
            print(f"✅ Added: {book['title']} by {book['author']}")
    
    print("\n" + "=" * 60)
    print("✅ DiasporaHub population complete!")
    
    # Summary
    figures_count = await db.historical_figures.count_documents({})
    timeline_count = await db.history_timeline.count_documents({})
    heritage_count = await db.cultural_heritage.count_documents({})
    books_count = await db.albanian_books.count_documents({})
    
    print(f"\n📊 Summary:")
    print(f"   Historical Figures: {figures_count}")
    print(f"   History Timeline: {timeline_count}")
    print(f"   Cultural Heritage: {heritage_count}")
    print(f"   Albanian Books: {books_count}")


async def main():
    try:
        await populate_diaspora_content()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
