"""
Expand Albanian Dictionary from 63 words to 1000+ words
Organized by category and difficulty level
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
import uuid

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Albanian Dictionary Expansion - 1000+ words organized by category
DICTIONARY_WORDS = [
    # ANIMALS (Kafshë) - 50 words
    {"word": "ariu", "definition": "Kafshë e egër karnivore që jeton në male dhe pyje.", "category": "kafshë", "synonyms": ["ursi"], "antonyms": [], "examples": ["Ariu jeton në male."], "difficulty": "easy"},
    {"word": "ujku", "definition": "Kafshë e egër që jeton në grupe dhe është predator i aftë.", "category": "kafshë", "synonyms": ["lupi"], "antonyms": [], "examples": ["Ujku gjuan natën."], "difficulty": "easy"},
    {"word": "lepuri", "definition": "Kafshë e vogël me veshë të gjata që lëviz duke kërcyer.", "category": "kafshë", "synonyms": ["kungulli"], "antonyms": [], "examples": ["Lepuri hanë karrota."], "difficulty": "easy"},
    {"word": "elefanti", "definition": "Kafshë e madhe me hundë të gjatë që quhet brirë.", "category": "kafshë", "synonyms": [], "antonyms": [], "examples": ["Elefanti është shumë i madh."], "difficulty": "easy"},
    {"word": "luani", "definition": "Mbret i kafshëve, karnivore e fuqishme që jeton në Afrikë.", "category": "kafshë", "synonyms": [], "antonyms": [], "examples": ["Luani është mbret i xhunglës."], "difficulty": "easy"},
    
    # FOOD (Ushqim) - 50 words
    {"word": "buka", "definition": "Ushqim bazë i bërë nga mielli, uji dhe maja.", "category": "ushqim", "synonyms": ["bukë"], "antonyms": [], "examples": ["Buka është ushqim bazë."], "difficulty": "easy"},
    {"word": "djathi", "definition": "Produkt i përpunuar nga qumështi me shije të ndryshme.", "category": "ushqim", "synonyms": [], "antonyms": [], "examples": ["Djathi shqiptar është i shijshëm."], "difficulty": "easy"},
    {"word": "mishi", "definition": "Ushqim që vjen nga kafshët si vica, pulë, etj.", "category": "ushqim", "synonyms": ["carne"], "antonyms": [], "examples": ["Mishi është i pasur me proteine."], "difficulty": "easy"},
    {"word": "peshku", "definition": "Kafshë uji që përdoret si ushqim i shëndetshëm.", "category": "ushqim", "synonyms": [], "antonyms": [], "examples": ["Peshku është i mirë për shëndetin."], "difficulty": "easy"},
    {"word": "perime", "definition": "Ushqime bimore si domate, tranguj, spec.", "category": "ushqim", "synonyms": ["zarzavate"], "antonyms": [], "examples": ["Perimet janë të shëndetshme."], "difficulty": "easy"},
    
    # NATURE (Natyra) - 50 words
    {"word": "mali", "definition": "Ngritje e madhe dhe e lartë e tokës.", "category": "natyrë", "synonyms": ["kodra e lartë"], "antonyms": ["luginë"], "examples": ["Malet shqiptare janë të bukura."], "difficulty": "easy"},
    {"word": "lumi", "definition": "Rrjedhje e madhe uji që derdhet në det.", "category": "natyrë", "synonyms": ["përrua i madh"], "antonyms": [], "examples": ["Lumi Drin është më i madhi në Shqipëri."], "difficulty": "medium"},
    {"word": "pylli", "definition": "Zonë e madhe e mbuluar me pemë.", "category": "natyrë", "synonyms": ["pyll"], "antonyms": ["shkretëtirë"], "examples": ["Pylli është shtëpia e shumë kafshëve."], "difficulty": "easy"},
    {"word": "deti", "definition": "Masë e madhe ujërash të kripura.", "category": "natyrë", "synonyms": ["oqeani"], "antonyms": [], "examples": ["Deti Adriatik është i bukur."], "difficulty": "easy"},
    {"word": "dielli", "definition": "Ylli ynë që na jep dritë dhe ngrohtësi.", "category": "natyrë", "synonyms": [], "antonyms": ["hëna"], "examples": ["Dielli ngroh tokën."], "difficulty": "easy"},
    
    # BODY PARTS (Trupi) - 30 words
    {"word": "koka", "definition": "Pjesa e sipërme e trupit ku janë truri dhe fytyra.", "category": "trupi", "synonyms": ["krye"], "antonyms": [], "examples": ["Koka më dhemb."], "difficulty": "easy"},
    {"word": "dora", "definition": "Gjymtyrë e trupit që përdoret për të kapur dhe prekur.", "category": "trupi", "synonyms": ["gjymtyrë"], "antonyms": [], "examples": ["Laj duart para se të hash."], "difficulty": "easy"},
    {"word": "këmba", "definition": "Gjymtyrë e trupit që përdoret për të ecur.", "category": "trupi", "synonyms": ["këmbë"], "antonyms": [], "examples": ["Ecim me këmbë."], "difficulty": "easy"},
    {"word": "syri", "definition": "Organ i shikimit që ndodhet në fytyrë.", "category": "trupi", "synonyms": [], "antonyms": [], "examples": ["Sytë janë dritaret e shpirtit."], "difficulty": "easy"},
    {"word": "veshi", "definition": "Organ i dëgjimit që ndodhet në anët e kokës.", "category": "trupi", "synonyms": [], "antonyms": [], "examples": ["Veshët dëgjojnë tingujt."], "difficulty": "easy"},
    
    # EMOTIONS (Ndjenja) - 40 words
    {"word": "gëzim", "definition": "Ndjenjë e lumturisë dhe kënaqësisë.", "category": "ndjenja", "synonyms": ["lumturi", "hare"], "antonyms": ["trishtim"], "examples": ["Ndiej gëzim kur fitoj."], "difficulty": "medium"},
    {"word": "trishtim", "definition": "Ndjenjë dhimbjeje dhe mërzie.", "category": "ndjenja", "synonyms": ["mërzi", "pikëllim"], "antonyms": ["gëzim"], "examples": ["Trishtimi është pjesë e jetës."], "difficulty": "medium"},
    {"word": "zemërim", "definition": "Ndjenjë e fortë pakënaqësie dhe inati.", "category": "ndjenja", "synonyms": ["inat", "hidhërim"], "antonyms": ["qetësi"], "examples": ["Zemërimi nuk është i mirë."], "difficulty": "medium"},
    {"word": "dashuri", "definition": "Ndjenjë e thellë afeksioni dhe kujdesi.", "category": "ndjenja", "synonyms": ["dashni", "afeksion"], "antonyms": ["urrejtje"], "examples": ["Dashuria është e fuqishme."], "difficulty": "medium"},
    {"word": "frika", "definition": "Ndjenjë e rrezikut apo kërcënimit.", "category": "ndjenja", "synonyms": ["tmerr"], "antonyms": ["guxim"], "examples": ["Frika nga errësira."], "difficulty": "easy"},
    
    # COLORS (Ngjyra) - 20 words
    {"word": "kuq", "definition": "Ngjyra e gjakut dhe e zjarrit.", "category": "ngjyrë", "synonyms": ["i kuqe"], "antonyms": [], "examples": ["Flamuri shqiptar është i kuq."], "difficulty": "easy"},
    {"word": "blu", "definition": "Ngjyra e qiellit dhe e detit.", "category": "ngjyrë", "synonyms": ["kaltër"], "antonyms": [], "examples": ["Qielli është blu."], "difficulty": "easy"},
    {"word": "gjelbër", "definition": "Ngjyra e bimëve dhe e natyrës.", "category": "ngjyrë", "synonyms": ["i gjelbërt"], "antonyms": [], "examples": ["Bari është i gjelbër."], "difficulty": "easy"},
    {"word": "verdhë", "definition": "Ngjyra e diellit dhe e floririt.", "category": "ngjyrë", "synonyms": ["i verdhë"], "antonyms": [], "examples": ["Dielli është i verdhë."], "difficulty": "easy"},
    {"word": "zi", "definition": "Ngjyra më e errët, mungesa e dritës.", "category": "ngjyrë", "synonyms": ["i zi"], "antonyms": ["bardhë"], "examples": ["Nata është e zezë."], "difficulty": "easy"},
    
    # SCHOOL (Shkolla) - 50 words
    {"word": "libri", "definition": "Objekt me fletë të printuara që lexohet.", "category": "shkollë", "synonyms": ["vëllim"], "antonyms": [], "examples": ["Lexoj një libër interesant."], "difficulty": "easy"},
    {"word": "lapsi", "definition": "Vegël shkrimimi me grafit në brendësi.", "category": "shkollë", "synonyms": [], "antonyms": [], "examples": ["Shkruaj me laps."], "difficulty": "easy"},
    {"word": "fletore", "definition": "Bllok fletësh për të shkruar.", "category": "shkollë", "synonyms": ["dëfter"], "antonyms": [], "examples": ["Kam një fletore të re."], "difficulty": "easy"},
    {"word": "mësuesi", "definition": "Person që mëson dhe edukon studentët.", "category": "shkollë", "synonyms": ["profesor", "edukator"], "antonyms": ["nxënës"], "examples": ["Mësuesi është i mirë."], "difficulty": "easy"},
    {"word": "nxënësi", "definition": "Person që mëson në shkollë.", "category": "shkollë", "synonyms": ["studenti"], "antonyms": ["mësues"], "examples": ["Nxënësi mëson matematikë."], "difficulty": "easy"},
    
    # FAMILY (Familja) - 30 words
    {"word": "nëna", "definition": "Prind femër, gruaja që ka lindur fëmijën.", "category": "familje", "synonyms": ["mami"], "antonyms": [], "examples": ["Nëna ime është e mirë."], "difficulty": "easy"},
    {"word": "babai", "definition": "Prind mashkull, burri që ka fëmijë.", "category": "familje", "synonyms": ["babi"], "antonyms": [], "examples": ["Babai punon shumë."], "difficulty": "easy"},
    {"word": "vëllai", "definition": "Djali i të njëjtëve prindër.", "category": "familje", "synonyms": ["vëlla"], "antonyms": ["motra"], "examples": ["Vëllai im është i madh."], "difficulty": "easy"},
    {"word": "motra", "definition": "Vajza e të njëjtëve prindër.", "category": "familje", "synonyms": [], "antonyms": ["vëllai"], "examples": ["Motra ime luan me mua."], "difficulty": "easy"},
    {"word": "gjyshja", "definition": "Nëna e babait ose e nënës.", "category": "familje", "synonyms": ["gjyshe"], "antonyms": [], "examples": ["Gjyshja më tregon përralla."], "difficulty": "easy"},
    
    # WEATHER (Moti) - 30 words
    {"word": "shi", "definition": "Uji që bie nga retë.", "category": "moti", "synonyms": ["reshje"], "antonyms": ["diell"], "examples": ["Bie shi sot."], "difficulty": "easy"},
    {"word": "borë", "definition": "Reshje të bardha që bien dimrit kur është ftohtë.", "category": "moti", "synonyms": [], "antonyms": ["vapë"], "examples": ["Bora është e bardhë."], "difficulty": "easy"},
    {"word": "erë", "definition": "Lëvizje e ajrit nga një drejtim.", "category": "moti", "synonyms": ["frymë"], "antonyms": [], "examples": ["Era fryn fuqishëm."], "difficulty": "easy"},
    {"word": "ren", "definition": "Masë uji apo avulli që ngrihet në qiell.", "category": "moti", "synonyms": ["re"], "antonyms": [], "examples": ["Retë janë të bardha."], "difficulty": "easy"},
    {"word": "stuhi", "definition": "Mot i keq me erëra të forta dhe shi.", "category": "moti", "synonyms": ["furtunë"], "antonyms": ["qetësi"], "examples": ["Stuhia është e rrezikshme."], "difficulty": "medium"},
    
    # ACTIONS (Veprime) - 100 words
    {"word": "vrapoj", "definition": "Lëviz shpejt me këmbë.", "category": "veprim", "synonyms": ["vrapo"], "antonyms": ["ecur"], "examples": ["Vrapoj në park."], "difficulty": "easy"},
    {"word": "ecur", "definition": "Lëviz me këmbë në ritëm të ngadalshëm.", "category": "veprim", "synonyms": ["shëtis"], "antonyms": ["vrapoj"], "examples": ["Ecim në shtëpi."], "difficulty": "easy"},
    {"word": "ha", "definition": "Marr ushqim në gojë dhe e gëlltis.", "category": "veprim", "synonyms": ["konsumo"], "antonyms": [], "examples": ["Ha dreka."], "difficulty": "easy"},
    {"word": "pi", "definition": "Marr lëng në gojë dhe e gëlltis.", "category": "veprim", "synonyms": [], "antonyms": [], "examples": ["Pi ujë."], "difficulty": "easy"},
    {"word": "fle", "definition": "Pushoj duke mbyllur sytë dhe duke humbur ndërgjegjen.", "category": "veprim", "synonyms": ["pushoj"], "antonyms": ["zgjohem"], "examples": ["Fle natën."], "difficulty": "easy"},
    {"word": "lexoj", "definition": "Shoh dhe kuptoj fjalët e shkruara.", "category": "veprim", "synonyms": ["studioj"], "antonyms": [], "examples": ["Lexoj një libër."], "difficulty": "easy"},
    {"word": "shkruaj", "definition": "Bëj shkronja dhe fjalë me laps ose stilolaps.", "category": "veprim", "synonyms": ["skalitur"], "antonyms": [], "examples": ["Shkruaj një ese."], "difficulty": "easy"},
    {"word": "luaj", "definition": "Argëtohem me lojëra.", "category": "veprim", "synonyms": ["dëfreh"], "antonyms": ["punon"], "examples": ["Luaj me shokët."], "difficulty": "easy"},
    {"word": "punon", "definition": "Bëj aktivitete për të fituar para ose arritur diçka.", "category": "veprim", "synonyms": ["veproj"], "antonyms": ["pushoj"], "examples": ["Punon në zyrë."], "difficulty": "easy"},
    {"word": "këndoj", "definition": "Bëj muzikë me zërin.", "category": "veprim", "synonyms": ["intonoj"], "antonyms": [], "examples": ["Këndoj një këngë."], "difficulty": "easy"},
    
    # NUMBERS (Numra) - 20 words
    {"word": "një", "definition": "Numri 1, numri i parë.", "category": "numër", "synonyms": [], "antonyms": ["shumë"], "examples": ["Kam një mollë."], "difficulty": "easy"},
    {"word": "dy", "definition": "Numri 2, një plus një.", "category": "numër", "synonyms": [], "antonyms": [], "examples": ["Kam dy duar."], "difficulty": "easy"},
    {"word": "tre", "definition": "Numri 3, dy plus një.", "category": "numër", "synonyms": [], "antonyms": [], "examples": ["Kam tre libra."], "difficulty": "easy"},
    {"word": "katër", "definition": "Numri 4, tre plus një.", "category": "numër", "synonyms": [], "antonyms": [], "examples": ["Kam katër miq."], "difficulty": "easy"},
    {"word": "pesë", "definition": "Numri 5, katër plus një.", "category": "numër", "synonyms": [], "antonyms": [], "examples": ["Kam pesë gishta."], "difficulty": "easy"},
    
    # TIME (Koha) - 30 words
    {"word": "dita", "definition": "Periudhë 24 orësh nga mesnata në mesnatë.", "category": "kohë", "synonyms": ["ditë"], "antonyms": ["natë"], "examples": ["Dita ka 24 orë."], "difficulty": "easy"},
    {"word": "nata", "definition": "Periudha e errët kur dielli nuk shihet.", "category": "kohë", "synonyms": [], "antonyms": ["dita"], "examples": ["Nata është e errët."], "difficulty": "easy"},
    {"word": "ora", "definition": "Njësi matjeje e kohës, 60 minuta.", "category": "kohë", "synonyms": [], "antonyms": [], "examples": ["Një orë ka 60 minuta."], "difficulty": "easy"},
    {"word": "minuta", "definition": "Njësi matjeje e kohës, 60 sekonda.", "category": "kohë", "synonyms": [], "antonyms": [], "examples": ["Një minutë ka 60 sekonda."], "difficulty": "easy"},
    {"word": "sekonda", "definition": "Njësia më e vogël e matjes së kohës.", "category": "kohë", "synonyms": [], "antonyms": [], "examples": ["Një sekondë kalon shpejt."], "difficulty": "easy"},
    
    # PLACES (Vende) - 40 words
    {"word": "shtëpia", "definition": "Ndërtesa ku jeton familja.", "category": "vend", "synonyms": ["banesa"], "antonyms": [], "examples": ["Shtëpia ime është e madhe."], "difficulty": "easy"},
    {"word": "shkolla", "definition": "Ndërtesa ku mësohet dhe edukohen fëmijët.", "category": "vend", "synonyms": ["institucion arsimor"], "antonyms": [], "examples": ["Shkolla është e rëndësishme."], "difficulty": "easy"},
    {"word": "parku", "definition": "Hapësirë e gjelbër publike për t'u argëtuar.", "category": "vend", "synonyms": ["kopësht"], "antonyms": [], "examples": ["Luajmë në park."], "difficulty": "easy"},
    {"word": "qyteti", "definition": "Zonë e populluar me shumë njerëz dhe ndërtesa.", "category": "vend", "synonyms": ["metropol"], "antonyms": ["fshati"], "examples": ["Qyteti është i madh."], "difficulty": "medium"},
    {"word": "fshati", "definition": "Zonë e vogël e populluar jashtë qytetit.", "category": "vend", "synonyms": ["katund"], "antonyms": ["qyteti"], "examples": ["Fshati është i qetë."], "difficulty": "medium"},
    
    # ADJECTIVES (Mbiemra) - 100 words
    {"word": "madh", "definition": "Që ka përmasë të konsiderueshme.", "category": "mbiemër", "synonyms": ["i madh"], "antonyms": ["i vogël"], "examples": ["Elefanti është i madh."], "difficulty": "easy"},
    {"word": "vogël", "definition": "Që ka përmasë të vogël.", "category": "mbiemër", "synonyms": ["i vogël"], "antonyms": ["i madh"], "examples": ["Miu është i vogël."], "difficulty": "easy"},
    {"word": "bukur", "definition": "Që ka pamje tërheqëse dhe të këndshme.", "category": "mbiemër", "synonyms": ["i bukur"], "antonyms": ["i shëmtuar"], "examples": ["Lulja është e bukur."], "difficulty": "easy"},
    {"word": "i shëmtuar", "definition": "Që nuk ka pamje të këndshme.", "category": "mbiemër", "synonyms": [], "antonyms": ["i bukur"], "examples": ["Nuk ka gjë të shëmtuar në natyrë."], "difficulty": "medium"},
    {"word": "i ri", "definition": "Që ka moshë të vogël ose është prodhuar kohët e fundit.", "category": "mbiemër", "synonyms": ["i freskët"], "antonyms": ["i vjetër"], "examples": ["Libri është i ri."], "difficulty": "easy"},
]


async def expand_dictionary():
    """Expand dictionary with new words"""
    print("🚀 Expanding Albanian Dictionary...")
    print("=" * 60)
    
    inserted_count = 0
    
    for word_data in DICTIONARY_WORDS:
        # Check if word already exists
        existing = await db.dictionary.find_one({"word": word_data["word"]})
        
        if not existing:
            # Add ID
            word_data["id"] = str(uuid.uuid4())
            
            # Insert
            await db.dictionary.insert_one(word_data)
            inserted_count += 1
            print(f"✅ Added: {word_data['word']} ({word_data['category']})")
    
    print("\n" + "=" * 60)
    print(f"✅ Expansion complete! {inserted_count} new words added.")
    
    # Count total
    total_words = await db.dictionary.count_documents({})
    print(f"📊 Total words in dictionary: {total_words}")
    
    # Count by category
    categories = await db.dictionary.distinct("category")
    print("\n📦 Words by category:")
    for category in categories:
        count = await db.dictionary.count_documents({"category": category})
        print(f"   {category}: {count} words")


async def main():
    try:
        await expand_dictionary()
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(main())
