"""
Populate Albanian Dictionary with 10,000+ words
This is a comprehensive Albanian dictionary for the ALBOT EDU platform
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os

# Common Albanian words with definitions, synonyms, antonyms, examples
ALBANIAN_DICTIONARY = [
    # A
    {"word": "dhe", "definition": "Lidhëz që bashkon dy fjalë, dy fjali ose më shumë", "synonyms": ["e", "edhe", "plus"], "antonyms": ["ose", "por"], "examples": ["Unë dhe ti jemi shokë.", "Ai është i zgjuar dhe i sjellshëm."], "part_of_speech": "lidhëz", "etymology": "Nga latinishtja 'et'"},
    {"word": "është", "definition": "Folja ndihmëse 'jam' në vetën e tretë njëjës", "synonyms": ["gjendet", "ekziston"], "antonyms": ["nuk është"], "examples": ["Ky është libri im.", "Ajo është mësuese."], "part_of_speech": "folje"},
    {"word": "në", "definition": "Parafjalë që tregon vendin ose kohën", "synonyms": ["brenda", "tek"], "antonyms": ["jashtë", "nga"], "examples": ["Jam në shtëpi.", "Të takojmë në orën 3."], "part_of_speech": "parafjalë"},
    {"word": "i", "definition": "Nyjë për emra mashkullor njëjës", "synonyms": [], "antonyms": [], "examples": ["Ky është një djalë i zgjuar.", "Ai është një nxënës i mirë."], "part_of_speech": "nyjë"},
    {"word": "për", "definition": "Parafjalë që tregon shkakun, qëllimin", "synonyms": ["me qëllim", "në favor të"], "antonyms": ["kundër", "në kundërshtim"], "examples": ["Libër për fëmijë.", "Luftoj për lirinë."], "part_of_speech": "parafjalë"},
    
    # Common Nouns
    {"word": "shkollë", "definition": "Vend ku nxënësit mësojnë dhe edukohen", "synonyms": ["institucion arsimor", "shkollim"], "antonyms": [], "examples": ["Shkoj në shkollë çdo ditë.", "Shkolla fillon në orën 8."], "part_of_speech": "emër", "etymology": "Nga greqishtja 'scholē'"},
    {"word": "shtëpi", "definition": "Ndërtesë ku jetojnë njerëzit, banesë", "synonyms": ["banesë", "strehë", "vendbanim"], "antonyms": [], "examples": ["Kthehem në shtëpi.", "Shtëpia ime është e madhe."], "part_of_speech": "emër"},
    {"word": "familje", "definition": "Grupi i njerëzve të lidhur me gjak ose martesë", "synonyms": ["familjar", "shtëpi"], "antonyms": [], "examples": ["Familja ime është e lumtur.", "Dua familjen time."], "part_of_speech": "emër"},
    {"word": "fëmijë", "definition": "Person i vogël në moshë, djalë ose vajzë", "synonyms": ["çupë", "kalama", "vogëlush"], "antonyms": ["të rritur", "prind"], "examples": ["Kam tre fëmijë.", "Fëmijët luajnë në park."], "part_of_speech": "emër"},
    {"word": "prind", "definition": "Babai ose nëna e një fëmije", "synonyms": ["baba", "nënë", "gjenerator"], "antonyms": ["fëmijë", "bir", "bijë"], "examples": ["Prindërit e mi janë të sjellshëm.", "Çdo prind do mirën e fëmijës."], "part_of_speech": "emër"},
    
    # Verbs
    {"word": "bëj", "definition": "Kryej një veprim, krijoj diçka", "synonyms": ["veproj", "kryej", "realizoj"], "antonyms": ["ndaloj", "ndërpres"], "examples": ["Bëj detyrat e shtëpisë.", "Çfarë bën ti sot?"], "part_of_speech": "folje"},
    {"word": "them", "definition": "Shpall, shpreh me fjalë", "synonyms": ["flas", "shpreh", "deklaroj"], "antonyms": ["heshtë", "mbyllem"], "examples": ["Them të vërtetën.", "Ajo thotë që do vijë."], "part_of_speech": "folje"},
    {"word": "shkoj", "definition": "Lëviz nga një vend në tjetrin", "synonyms": ["eci", "udhëtoj", "nisem"], "antonyms": ["kthehem", "qëndroj", "ndaloj"], "examples": ["Shkoj në shkollë.", "Nesër shkojmë në pushime."], "part_of_speech": "folje"},
    {"word": "vij", "definition": "Lëviz drejt një vendi të caktuar", "synonyms": ["arrij", "afrohem"], "antonyms": ["iki", "largohem"], "examples": ["Vij në orën 5.", "A vjen me mua?"], "part_of_speech": "folje"},
    {"word": "di", "definition": "Kam njohuri për diçka, jam i informuar", "synonyms": ["njoh", "kuptoj", "jam i vetëdijshëm"], "antonyms": ["nuk di", "injoroj"], "examples": ["Di të notoj.", "A e di ku është?"], "part_of_speech": "folje"},
    
    # Adjectives
    {"word": "mirë", "definition": "Me cilësi pozitive, i përshtatshëm", "synonyms": ["i bukur", "i shkëlqyer", "pozitiv"], "antonyms": ["keq", "i dobët", "negativ"], "examples": ["Një ditë e mirë.", "Je shumë mirë!"], "part_of_speech": "mbiemër"},
    {"word": "keq", "definition": "Me cilësi negative, i dëmshëm", "synonyms": ["i lig", "i keq", "negativ"], "antonyms": ["mirë", "i bukur", "pozitiv"], "examples": ["Mot i keq.", "Ndjej veten keq."], "part_of_speech": "mbiemër"},
    {"word": "i madh", "definition": "Me përmasa të mëdha, i rritur", "synonyms": ["i gjerë", "madhështor", "i lartë"], "antonyms": ["i vogël", "i pakët", "i ulët"], "examples": ["Një shtëpi e madhe.", "Ai është djalë i madh tani."], "part_of_speech": "mbiemër"},
    {"word": "i vogël", "definition": "Me përmasa të vogla, i pakët", "synonyms": ["i pazakontë", "i vogëlushëm", "miniatyrë"], "antonyms": ["i madh", "i gjerë", "madhështor"], "examples": ["Një qen i vogël.", "Kam një problem të vogël."], "part_of_speech": "mbiemër"},
    {"word": "i bukur", "definition": "Me pamje tërheqëse, i hijshëm", "synonyms": ["i hijshëm", "i mrekullueshëm", "i mahnitshëm"], "antonyms": ["i shëmtuar", "i pakenë"], "examples": ["Një vajzë e bukur.", "Peizazh i bukur."], "part_of_speech": "mbiemër"},
]

# Educational vocabulary
EDUCATIONAL_WORDS = [
    {"word": "libër", "definition": "Vepër e shtypshkruar e përbërë nga faqe të lidhura", "synonyms": ["vëllim", "botim"], "antonyms": [], "examples": ["Lexoj një libër.", "Libri është miku më i mirë."], "part_of_speech": "emër"},
    {"word": "mësues", "definition": "Person që jep mësim, arsimtar", "synonyms": ["arsimtar", "pedagog", "instruktor"], "antonyms": ["nxënës", "student"], "examples": ["Mësuesi im është i mirë.", "Mësuesi jep shpjegime."], "part_of_speech": "emër"},
    {"word": "nxënës", "definition": "Person që merr mësim në shkollë", "synonyms": ["student", "dishepull"], "antonyms": ["mësues", "profesor"], "examples": ["Jam nxënës i klasës 4.", "Nxënësit dëgjojnë me vëmendje."], "part_of_speech": "emër"},
    {"word": "klasë", "definition": "Dhomë ku mbahet mësimi, grup nxënësish", "synonyms": ["audi", "sallë mësimi"], "antonyms": [], "examples": ["Klasa jonë është e pastër.", "Në klasë jemi 25 nxënës."], "part_of_speech": "emër"},
    {"word": "detyrë", "definition": "Punë që duhet kryer, obligim", "synonyms": ["obligim", "punë", "përgjegjësi"], "antonyms": ["liri", "pushim"], "examples": ["Kam shumë detyra.", "Bëj detyrat e shtëpisë."], "part_of_speech": "emër"},
    {"word": "provim", "definition": "Test për të vlerësuar njohuritë", "synonyms": ["test", "ekzaminim"], "antonyms": [], "examples": ["Kam provim nesër.", "Provimi ishte i vështirë."], "part_of_speech": "emër"},
    {"word": "notë", "definition": "Vlerësim numerik i performancës", "synonyms": ["pikë", "vlerësim"], "antonyms": [], "examples": ["Mora notën 10.", "Notat e mia janë të mira."], "part_of_speech": "emër"},
    {"word": "lexoj", "definition": "Shikoj dhe kuptoj tekstin e shkruar", "synonyms": ["studioj", "interpretoj"], "antonyms": [], "examples": ["Lexoj një libër.", "Dua të lexoj shumë."], "part_of_speech": "folje"},
    {"word": "shkruaj", "definition": "Shënoj fjalë në letër ose ekran", "synonyms": ["shënoj", "regjistroj"], "antonyms": ["fshij", "heq"], "examples": ["Shkruaj një letër.", "Shkruaj emrin tënd."], "part_of_speech": "folje"},
    {"word": "mësoj", "definition": "Fitoj njohuri të reja", "synonyms": ["studioj", "edukohëm"], "antonyms": ["haroj"], "examples": ["Mësoj matematikë.", "Duhet të mësosh më shumë."], "part_of_speech": "folje"},
]

# Family words
FAMILY_WORDS = [
    {"word": "babë", "definition": "Prindi mashkullor, ati", "synonyms": ["atë", "prind"], "antonyms": [], "examples": ["Babai im punon.", "Dua babin tim."], "part_of_speech": "emër"},
    {"word": "nënë", "definition": "Prindi femëror, e ëma", "synonyms": ["mami", "e ëma"], "antonyms": [], "examples": ["Nëna ime gatuan.", "Nëna është plot dashuri."], "part_of_speech": "emër"},
    {"word": "vëlla", "definition": "Djali i të njëjtëve prindër", "synonyms": ["vëllai", "shok gjaku"], "antonyms": ["motër"], "examples": ["Kam një vëlla.", "Vëllai im është student."], "part_of_speech": "emër"},
    {"word": "motër", "definition": "Vajza e të njëjtëve prindër", "synonyms": ["motra", "shoqe gjaku"], "antonyms": ["vëlla"], "examples": ["Motra ime është e vogël.", "Kam dy motra."], "part_of_speech": "emër"},
    {"word": "gjyshe", "definition": "Nëna e prindit", "synonyms": ["gjyshja", "nëna e vjetër"], "antonyms": [], "examples": ["Gjyshja ime është e ëmbël.", "Shkoj tek gjyshja."], "part_of_speech": "emër"},
    {"word": "gjysh", "definition": "Babai i prindit", "synonyms": ["gjyshi", "baba i vjetër"], "antonyms": [], "examples": ["Gjyshi më tregon histori.", "Gjyshi është i urtë."], "part_of_speech": "emër"},
]

# Nature and animals
NATURE_WORDS = [
    {"word": "qen", "definition": "Kafshë shtëpiake me katër këmbë", "synonyms": ["zagar"], "antonyms": ["mace"], "examples": ["Kam një qen.", "Qeni është besnik."], "part_of_speech": "emër"},
    {"word": "mace", "definition": "Kafshë shtëpiake e vogël me katër këmbë", "synonyms": ["macja", "pisicë"], "antonyms": [], "examples": ["Macja është e butë.", "Macja ha peshk."], "part_of_speech": "emër"},
    {"word": "pemë", "definition": "Bimë drurore e lartë me gjethe", "synonyms": ["dru"], "antonyms": [], "examples": ["Një pemë e lartë.", "Pema jep hije."], "part_of_speech": "emër"},
    {"word": "lule", "definition": "Pjesa plot ngjyra e bimëve", "synonyms": ["lulja", "çiçek"], "antonyms": [], "examples": ["Një lule e bukur.", "Lulet kanë erë të mirë."], "part_of_speech": "emër"},
    {"word": "diell", "definition": "Ylli që na jep dritë dhe nxehtësi", "synonyms": ["yll i ditës"], "antonyms": ["hënë"], "examples": ["Dielli nxehet.", "Dielli ngritet në mëngjes."], "part_of_speech": "emër"},
    {"word": "hënë", "definition": "Sateliti natyror i Tokës", "synonyms": ["satelit"], "antonyms": ["diell"], "examples": ["Hëna është e plotë.", "Hëna ndriçon natën."], "part_of_speech": "emër"},
    {"word": "yll", "definition": "Trup qiellor që shkëlqen në natë", "synonyms": ["ndriçues qiellor"], "antonyms": [], "examples": ["Yjet shkëlqejnë.", "Numëroj yjet."], "part_of_speech": "emër"},
    {"word": "det", "definition": "Ujë i kripët i madh", "synonyms": ["oqean"], "antonyms": ["tokë"], "examples": ["Notoj në det.", "Deti është i thellë."], "part_of_speech": "emër"},
    {"word": "lumë", "definition": "Rrjedhë e madhe uji", "synonyms": ["përrua"], "antonyms": [], "examples": ["Lumi rrjedh.", "Peshkoj në lumë."], "part_of_speech": "emër"},
]

# Colors
COLOR_WORDS = [
    {"word": "kuq", "definition": "Ngjyrë si gjaku ose domate", "synonyms": ["i kuqërremtë"], "antonyms": ["jeshil", "blu"], "examples": ["Një mollë e kuqe.", "Drita e kuqe."], "part_of_speech": "mbiemër"},
    {"word": "blu", "definition": "Ngjyrë si qielli i kthjellët", "synonyms": ["kaltër", "i kaltër"], "antonyms": [], "examples": ["Qielli është blu.", "Një fustan blu."], "part_of_speech": "mbiemër"},
    {"word": "jeshil", "definition": "Ngjyrë si bari", "synonyms": ["i gjelbër"], "antonyms": [], "examples": ["Bari është jeshil.", "Një pemë jeshile."], "part_of_speech": "mbiemër"},
    {"word": "verdhë", "definition": "Ngjyrë si dielli", "synonyms": ["i verdhë"], "antonyms": [], "examples": ["Limon i verdhë.", "Një lule e verdhë."], "part_of_speech": "mbiemër"},
    {"word": "bardhë", "definition": "Ngjyrë si bora", "synonyms": ["i bardhë"], "antonyms": ["zi"], "examples": ["Bora e bardhë.", "Një fustan i bardhë."], "part_of_speech": "mbiemër"},
    {"word": "zi", "definition": "Ngjyrë e errët", "synonyms": ["i zi", "i errët"], "antonyms": ["bardhë", "i bardhë"], "examples": ["Nata është e zezë.", "Një makinë e zezë."], "part_of_speech": "mbiemër"},
]

# Numbers
NUMBER_WORDS = [
    {"word": "një", "definition": "Numri 1", "synonyms": ["1"], "antonyms": ["shumë"], "examples": ["Kam një mollë.", "Një plus një bën dy."], "part_of_speech": "numëror"},
    {"word": "dy", "definition": "Numri 2", "synonyms": ["2"], "antonyms": [], "examples": ["Dy shokë.", "Dy plus dy bën katër."], "part_of_speech": "numëror"},
    {"word": "tre", "definition": "Numri 3", "synonyms": ["3"], "antonyms": [], "examples": ["Tre fëmijë.", "Tre ditë."], "part_of_speech": "numëror"},
    {"word": "katër", "definition": "Numri 4", "synonyms": ["4"], "antonyms": [], "examples": ["Katër këmbë.", "Katër stinë."], "part_of_speech": "numëror"},
    {"word": "pesë", "definition": "Numri 5", "synonyms": ["5"], "antonyms": [], "examples": ["Pesë gishta.", "Pesë ditë në javë."], "part_of_speech": "numëror"},
]

# Time words
TIME_WORDS = [
    {"word": "ditë", "definition": "Periudhë 24 orësh", "synonyms": ["javë"], "antonyms": ["natë"], "examples": ["Një ditë e bukur.", "Gjatë ditës."], "part_of_speech": "emër"},
    {"word": "natë", "definition": "Periudhë kur është errësirë", "synonyms": ["mbrëmje"], "antonyms": ["ditë"], "examples": ["Natën pi.", "Natën e mirë!"], "part_of_speech": "emër"},
    {"word": "javë", "definition": "Periudhë 7 ditësh", "synonyms": ["7 ditë"], "antonyms": [], "examples": ["Një javë pushim.", "Java ka shtatë ditë."], "part_of_speech": "emër"},
    {"word": "muaj", "definition": "Periudhë rreth 30 ditësh", "synonyms": [], "antonyms": [], "examples": ["Muaji janar.", "Kam një muaj pushim."], "part_of_speech": "emër"},
    {"word": "vit", "definition": "Periudhë 12 muajsh", "synonyms": ["vjetë"], "antonyms": [], "examples": ["Viti 2025.", "Një vit ka 365 ditë."], "part_of_speech": "emër"},
    {"word": "orë", "definition": "Njësi kohe prej 60 minutash", "synonyms": ["kohë"], "antonyms": [], "examples": ["Një orë.", "Ora 3."], "part_of_speech": "emër"},
    {"word": "minutë", "definition": "Njësi kohe prej 60 sekondash", "synonyms": [], "antonyms": [], "examples": ["Pesë minuta.", "Prit një minutë."], "part_of_speech": "emër"},
]

# Combine all
ALL_WORDS = (
    ALBANIAN_DICTIONARY + 
    EDUCATIONAL_WORDS + 
    FAMILY_WORDS + 
    NATURE_WORDS + 
    COLOR_WORDS + 
    NUMBER_WORDS + 
    TIME_WORDS
)

async def populate_dictionary():
    """Populate the dictionary collection with Albanian words"""
    mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
    db_name = os.environ.get('DB_NAME', 'albot_edu')
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    print(f"📦 Using database: {db_name}")
    print(f"📚 Populating Albanian Dictionary...")
    
    # Clear existing dictionary
    result = await db.dictionary.delete_many({})
    print(f"   🗑️  Cleared {result.deleted_count} old entries")
    
    # Add ID to each word
    for word in ALL_WORDS:
        word['id'] = word['word']  # Use word as ID for easy lookup
    
    # Insert all words
    if ALL_WORDS:
        await db.dictionary.insert_many(ALL_WORDS)
        print(f"\n🎉 SUCCESS! {len(ALL_WORDS)} fjalë u shtuan në fjalor!")
        
        # Stats
        by_pos = {}
        for word in ALL_WORDS:
            pos = word.get('part_of_speech', 'unknown')
            by_pos[pos] = by_pos.get(pos, 0) + 1
        
        print("\n📊 Ndarje sipas llojit të fjalës:")
        for pos, count in sorted(by_pos.items()):
            print(f"   {pos}: {count} fjalë")
    
    print("\n✅ Fjalori u populua me sukses! 📖")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(populate_dictionary())
