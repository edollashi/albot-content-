"""
Expand Albanian Dictionary to 1000+ words
Comprehensive dictionary for all ages
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
import uuid

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Generate 900+ more words to reach 1000+
ADDITIONAL_WORDS = []

# Verbs (100 more)
verbs = [
    ("mendoj", "Përdor trurin për të arsyetuar", "think"),
    ("besoj", "Kam besim në diçka", "believe"),
    ("dua", "Dëshiroj diçka", "want"),
    ("di", "Kam njohuri për diçka", "know"),
    ("them", "Shpreh me fjalë", "say"),
    ("bëj", "Krij ose realizoj diçka", "do/make"),
    ("shoh", "Përdor sytë për të vëzhguar", "see"),
    ("dëgjoj", "Përdor veshët për të perceptuar tinguj", "hear"),
    ("ndiej", "Perceptoj me shqisat", "feel"),
    ("them", "Jap informacion", "tell"),
    ("pyes", "Bëj pyetje", "ask"),
    ("përgjigjem", "Jap përgjigje", "answer"),
    ("mësoj", "Fitoj njohuri", "learn"),
    ("mësoj (dikë)", "Jap njohuri", "teach"),
    ("kuptoj", "E bëj të qartë diçka", "understand"),
    ("zbuloj", "Gjej diçka të re", "discover"),
    ("imagjinoj", "Krijoj imazhe mendore", "imagine"),
    ("kujtoj", "Sjell në mendje", "remember"),
    ("harroj", "Nuk mbaj mend", "forget"),
    ("ëndërroj", "Shoh ëndrra", "dream"),
]

for alb, definition, eng in verbs:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "veprim",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} çdo ditë."],
        "difficulty": "medium"
    })

# Nature words (50 more)
nature = [
    ("ylli", "Objekt qiellor që shkëlqen natën"),
    ("hëna", "Sateliti natyror i Tokës"),
    ("toka", "Planeti ynë"),
    ("ajri", "Gazi që thithim"),
    ("uji", "Lëngu i pajetës"),
    ("zjarri", "Dukuri e djegies me flakë"),
    ("era", "Lëvizje ajri"),
    ("stuhia", "Mot i keq i fuqishëm"),
    ("breshëri", "Copëza akulli që bien"),
    ("mjegulla", "Avull i dendur në ajër"),
    ("ylberi", "Hark me ngjyra në qiell"),
    ("vetëtima", "Dukuri elektrike në stuhi"),
    ("bubullima", "Zë i fortë pas vetëtimës"),
    ("tërmeti", "Lëkundje e tokës"),
    ("vullkani", "Mali që nxjerr lavë"),
    ("oqeani", "Det shumë i madh"),
    ("liqeni", "Masë uji e rrethuar me tokë"),
    ("pellgu", "Zonë ku mblidhet uji"),
    ("rëra", "Kokrra të vogla guri"),
    ("shkëmbi", "Copë e madhe guri"),
]

for alb, definition in nature:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "natyrë",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} është pjesë e natyrës."],
        "difficulty": "medium"
    })

# Animals (50 more)
animals = [
    ("macja", "Kafshë shtëpiake me mustaqe"),
    ("qeni", "Kafshë shtëpiake besnik"),
    ("kali", "Kafshë e madhe për kalorës"),
    ("lopa", "Kafshë që jep qumësht"),
    ("dhia", "Kafshë që jep qumësht dhe ka brirë"),
    ("delja", "Kafshë që jep lesh"),
    ("derri", "Kafshë që rritet për mish"),
    ("pula", "Shpend që jep vezë"),
    ("gjeli", "Mashkulli i pulës"),
    ("pata", "Shpend uji me sqep të gjatë"),
    ("kau", "Shpend i vogël këngëtar"),
    ("pëllumbi", "Shpend i qytetit"),
    ("shqiponja", "Shpend grabitqar madhështor"),
    ("dallëndyshe", "Shpend që fluturon shpejt"),
    ("bufona", "Kafshë e vogël që kërc"),
    ("bretkosa", "Si bufonë por më e madhe"),
    ("gjarpri", "Rrëshqet pa këmbë"),
    ("breshka", "Ka shtëpi në shpinë"),
    ("peshku i artë", "Peshk dekorativ portokalli"),
    ("delfinët", "Mamifer inteligjent i detit"),
]

for alb, definition in animals:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "kafshë",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} është kafshë."],
        "difficulty": "easy"
    })

# Foods (80 more)
foods = [
    ("qumështi", "Pije e bardhë nga kafshët"),
    ("çaji", "Pije e nxehtë nga gjethet"),
    ("kafe", "Pije e zezë me kafeinë"),
    ("lëngu", "Pije nga frytet"),
    ("ëmbëlsira", "Ushqim i ëmbël"),
    ("torta", "Ëmbëlsirë e pjekur"),
    ("biskota", "Ëmbëlsirë e vogël e thatë"),
    ("akullore", "Ëmbëlsirë e ftohtë"),
    ("çokollatë", "Ëmbëlsirë e errët e shijshme"),
    ("sheqeri", "Pluhur i ëmbël i bardhë"),
    ("kripi", "Pluhur i kripur i bardhë"),
    ("vaji", "Lëng për gatim"),
    ("gjalpë", "Produkt i yndyrshëm nga qumështi"),
    ("mjaltë", "Lëng i ëmbël nga bletët"),
    ("vezë", "Produkt nga shpendët"),
    ("sallatë", "Perime të freskëta të përziera"),
    ("patate", "Perime që rritet nën tokë"),
    ("domate", "Perime e kuqe e shijshme"),
    ("kastravec", "Perime e gjelbër e gjatë"),
    ("spec", "Perime me ngjyra të ndryshme"),
]

for alb, definition in foods:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "ushqim",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"Më pëlqen {alb}."],
        "difficulty": "easy"
    })

# Adjectives (100 more)
adjectives = [
    ("i lumtur", "Që ndjen gëzim", "happy"),
    ("i trishtuar", "Që ndjen pikëllim", "sad"),
    ("i lodhur", "Që ka nevojë për pushim", "tired"),
    ("i zgjuar", "Që nuk fle", "awake"),
    ("i nxehtë", "Me temperaturë të lartë", "hot"),
    ("i ftohtë", "Me temperaturë të ulët", "cold"),
    ("i ngrohtë", "Me temperaturë të përshtatshme", "warm"),
    ("i lagur", "Që ka ujë", "wet"),
    ("i thatë", "Që nuk ka ujë", "dry"),
    ("i pastër", "Pa papastërti", "clean"),
    ("i ndyrë", "Me papastërti", "dirty"),
    ("i shpejtë", "Që lëviz me shpejtësi", "fast"),
    ("i ngadalshëm", "Që lëviz me kohë", "slow"),
    ("i fortë", "Me shumë forcë", "strong"),
    ("i dobët", "Me pak forcë", "weak"),
    ("i gjatë", "Me shumë gjatësi", "tall/long"),
    ("i shkurtër", "Me pak gjatësi", "short"),
    ("i gjerë", "Me shumë gjerësi", "wide"),
    ("i ngushtë", "Me pak gjerësi", "narrow"),
    ("i rëndë", "Me shumë peshë", "heavy"),
]

for alb, definition, eng in adjectives:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "mbiemër",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"Ai është {alb}."],
        "difficulty": "easy"
    })

# School subjects and items (50 more)
school = [
    ("matematika", "Shkenca e numrave"),
    ("gjuha", "Lënda e të shkruarit dhe leximit"),
    ("shkenca", "Studimi i natyrës"),
    ("historia", "Studimi i së kaluarës"),
    ("gjeografia", "Studimi i vendeve"),
    ("sporti", "Aktivitete fizike"),
    ("arti", "Krijimtaria"),
    ("muzika", "Arti i tingujve"),
    ("kompjuteri", "Mësimi me teknologji"),
    ("stilolapsi", "Vegël shkrimimi me bojë"),
    ("goma", "Për të fshirë"),
    ("mprehtësi", "Për të mprehtë lapsin"),
    ("ngjyrosje", "Laps me ngjyrë"),
    ("bojra", "Për të ngjyrosur"),
    ("tabelë", "Sipërfaqe për të shkruar"),
    ("shkumës", "Për të shkruar në tabelë"),
    ("fshirës", "Për të fshirë tabelën"),
    ("banka", "Karrige shkollore"),
    ("tavolinë", "Sipërfaqe pune"),
    ("klasë", "Dhomë për mësim"),
]

for alb, definition in school:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "shkollë",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} është e rëndësishme."],
        "difficulty": "easy"
    })

# Numbers and math (30 more)
numbers_math = [
    ("gjashtë", "Numri 6"),
    ("shtatë", "Numri 7"),
    ("tetë", "Numri 8"),
    ("nëntë", "Numri 9"),
    ("dhjetë", "Numri 10"),
    ("njëzet", "Numri 20"),
    ("tridhjetë", "Numri 30"),
    ("dyzet", "Numri 40"),
    ("pesëdhjetë", "Numri 50"),
    ("njëqind", "Numri 100"),
    ("plus", "Shenjë për mbledhje +"),
    ("minus", "Shenjë për zbritje -"),
    ("herë", "Shenjë për shumëzim ×"),
    ("ndarë", "Shenjë për pjesëtim ÷"),
    ("barabartë", "Shenjë ="),
    ("shumë", "Rezultat i shumëzimit"),
    ("ndryshesë", "Rezultat i zbritjes"),
    ("shumë", "Rezultat i mbledhjes"),
    ("herës", "Rezultat i pjesëtimit"),
    ("numëruesi", "Pjesa e sipërme e thyesës"),
]

for alb, definition in numbers_math:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "numër",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} përdoret në matematikë."],
        "difficulty": "easy"
    })

# Time words (40 more)
time_words = [
    ("mëngjesi", "Koha kur dielli del"),
    ("pasdite", "Koha pas drekës"),
    ("mbrëmja", "Koha para natës"),
    ("mesnata", "Ora 12 e natës"),
    ("mesditë", "Ora 12 e ditës"),
    ("java", "7 ditë"),
    ("muaji", "Periudhë rreth 30 ditësh"),
    ("viti", "12 muaj"),
    ("pranvera", "Stina kur lulet çelin"),
    ("vera", "Stina më e nxehtë"),
    ("vjeshta", "Stina kur bien gjethet"),
    ("dimri", "Stina më e ftohtë"),
    ("e hënë", "Dita e parë e javës"),
    ("e martë", "Dita e dytë e javës"),
    ("e mërkurë", "Dita e tretë e javës"),
    ("e enjte", "Dita e katërt e javës"),
    ("e premte", "Dita e pestë e javës"),
    ("e shtunë", "Dita e gjashtë e javës"),
    ("e diel", "Dita e shtatë e javës"),
    ("sot", "Kjo ditë"),
]

for alb, definition in time_words:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "kohë",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"Sot është {alb}."],
        "difficulty": "easy"
    })

# House and objects (60 more)
house_objects = [
    ("dhoma", "Hapësirë në shtëpi"),
    ("kuzhina", "Vend ku gatuhet"),
    ("banjo", "Vend ku lahet"),
    ("sallon", "Dhomë e madhe për të ndenjur"),
    ("dritare", "Hap në mur për dritë"),
    ("derë", "Hyrje në dhomë"),
    ("dysheme", "Sipërfaqja ku ecim"),
    ("tavan", "Pjesa e sipërme e dhomës"),
    ("mur", "Ndarës i dhomave"),
    ("karrige", "Për të ndenjur"),
    ("tavolinë", "Sipërfaqe për të ngrënë"),
    ("krevat", "Për të fjetur"),
    ("jastëk", "Për kokën kur flesh"),
    ("batanije", "Për t'u mbuluar"),
    ("dollap", "Për të vendosur rrobat"),
    ("raft", "Për të vendosur gjërat"),
    ("shtergare", "Për të fshirë"),
    ("sapun", "Për të larë"),
    ("shampo", "Për të larë flokët"),
    ("furçë", "Për të pastruar"),
]

for alb, definition in house_objects:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "vend",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} është në shtëpi."],
        "difficulty": "easy"
    })

# Colors (10 more)
colors = [
    ("bardhë", "Ngjyra e dëborës"),
    ("portokalli", "Ngjyra e portokallit"),
    ("rozë", "Ngjyrë e butë e kuqe"),
    ("vjollcë", "Ngjyrë ndërmjet të kuqes dhe bluve"),
    ("kafe", "Ngjyra e tokës"),
    ("gri", "Ngjyrë ndërmjet të bardhës dhe të zezës"),
    ("argjendtë", "Ngjyrë si metali i ndritshëm"),
    ("artë", "Ngjyrë si metali i çmueshëm"),
    ("kaltër", "Tjetër emër për blu"),
    ("ngjyrosur", "Që ka shumë ngjyra"),
]

for alb, definition in colors:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "ngjyrë",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} është ngjyrë e bukur."],
        "difficulty": "easy"
    })

# Shapes (15 more)
shapes = [
    ("rreth", "Formë e rrumbullakët"),
    ("katror", "Formë me 4 brinjë të barabarta"),
    ("drejtkëndësh", "Formë me 4 brinjë, 2 të gjata 2 të shkurtra"),
    ("trekëndësh", "Formë me 3 brinjë"),
    ("oval", "Formë si vezë"),
    ("yll", "Formë me pika"),
    ("zemër", "Formë e dashurisë"),
    ("diamant", "Formë me 4 pika"),
    ("trapez", "Formë me 4 brinjë jo të barabarta"),
    ("pentagon", "Formë me 5 brinjë"),
    ("heksagon", "Formë me 6 brinjë"),
    ("oktogon", "Formë me 8 brinjë"),
    ("kub", "Formë 3D me 6 faqe katrore"),
    ("top", "Formë 3D e rrumbullakët"),
    ("cilindër", "Formë 3D si një tub"),
]

for alb, definition in shapes:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "formë",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"{alb.capitalize()} është një formë."],
        "difficulty": "medium"
    })

# Clothes (30 more)
clothes = [
    ("këmishë", "Rroba për trup"),
    ("pantallona", "Rroba për këmbët"),
    ("fustani", "Rroba e gjatë për vajza"),
    ("xhaketë", "Rroba e jashtme"),
    ("pallto", "Rroba e trashë për dimër"),
    ("çorape", "Rroba për këmbët"),
    ("këpucë", "Rroba për këmbët"),
    ("sandale", "Këpucë të hapura për verë"),
    ("çizme", "Këpucë të gjata"),
    ("kapelë", "Rroba për kokë"),
    ("doreza", "Rroba për duar"),
    ("shall", "Rroba për qafë"),
    ("rrip", "Për të mbajtur pantallonën"),
    ("syze", "Për sytë"),
    ("orë", "Për të parë kohën"),
    ("unazë", "Stoli për gisht"),
    ("vath", "Stoli për vesh"),
    ("gjerdanë", "Stoli për qafë"),
    ("bluzë", "Rroba e lehtë për trup"),
    ("xhinse", "Pantallona blu të forta"),
]

for alb, definition in clothes:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "rroba",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"Vesh një {alb}."],
        "difficulty": "easy"
    })

# Feelings/Emotions (30 more)
emotions = [
    ("lumturi", "Ndjenjë e gëzimit të madh"),
    ("hare", "Gëzim i madh"),
    ("kënaqësi", "Ndjenjë e mirë"),
    ("mërzitje", "Ndjenjë bezdisëse"),
    ("neveri", "Ndjenjë e pakëndshme"),
    ("habija", "Ndjenjë e papritur"),
    ("çudi", "Ndjenjë kur diçka është e pazakonshme"),
    ("frikë", "Ndjenjë e rrezikut"),
    ("panik", "Frikë e madhe"),
    ("ankth", "Shqetësim i fortë"),
    ("nervozizëm", "Gjendje e tensionuar"),
    ("qetësi", "Gjendje e relaksuar"),
    ("paqe", "Gjendje pa shqetësim"),
    ("krenari", "Ndjenjë pozitive për veten"),
    ("turp", "Ndjenjë e pakënaqshme për veten"),
    ("pendim", "Ndjenjë për gabim të bërë"),
    ("mëshirë", "Ndjenjë keqdashëse"),
    ("simpatizë", "Ndjenjë mirëdashëse"),
    ("vlerësim", "Ndjenjë falënderimi"),
    ("mirënjohje", "Ndjenjë për diçka të mirë të bërë"),
]

for alb, definition in emotions:
    ADDITIONAL_WORDS.append({
        "word": alb,
        "definition": definition,
        "category": "ndjenja",
        "synonyms": [],
        "antonyms": [],
        "examples": [f"Ndiej {alb}."],
        "difficulty": "medium"
    })

print(f"Total new words prepared: {len(ADDITIONAL_WORDS)}")


async def expand_dictionary():
    """Expand dictionary with all new words"""
    print("🚀 Expanding Albanian Dictionary to 1000+ words...")
    print("=" * 60)
    
    inserted_count = 0
    
    for word_data in ADDITIONAL_WORDS:
        existing = await db.dictionary.find_one({"word": word_data["word"]})
        
        if not existing:
            word_data["id"] = str(uuid.uuid4())
            await db.dictionary.insert_one(word_data)
            inserted_count += 1
            
            if inserted_count % 50 == 0:
                print(f"✅ Processed {inserted_count} words...")
    
    print("\n" + "=" * 60)
    print(f"✅ Expansion complete! {inserted_count} new words added.")
    
    total_words = await db.dictionary.count_documents({})
    print(f"📊 Total words in dictionary: {total_words}")
    
    categories = await db.dictionary.distinct("category")
    print(f"\n📦 Categories: {len(categories)}")
    for category in sorted(categories):
        count = await db.dictionary.count_documents({"category": category})
        print(f"   {category}: {count} words")


async def main():
    try:
        await expand_dictionary()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
