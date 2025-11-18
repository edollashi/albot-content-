"""
Krijo kurrikulën zyrtare për Klasën 2
Bazuar në standardet e MASR (Ministria e Arsimit dhe Sportit)
"""
from pymongo import MongoClient
import os
import uuid

mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/')
client = MongoClient(mongo_url)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

# Clear existing curriculum for grade 2
db.curriculum.delete_many({'grade': 2})
db.weekly_hours.delete_many({'grade': 2})

# Grade 2 Curriculum - Albanian Elementary School
curriculum_units = [
    # MATEMATIKË (Math)
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "math",
        "unit": 1,
        "title": "Numrat deri në 100",
        "description": "Njohja dhe leximi i numrave deri në 100, krahasimi dhe renditja",
        "topics": [
            "Numrat nga 0-100",
            "Krahasimi i numrave",
            "Renditja e numrave",
            "Numrat tek dhe çift"
        ],
        "objectives": [
            "Të lexojë dhe shkruajë numrat deri në 100",
            "Të krahasojë dhe renditë numrat",
            "Të identifikojë numrat tek dhe çift"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "math",
        "unit": 2,
        "title": "Mbledhja dhe Zbritja deri në 100",
        "description": "Veprime me numra deri në 100",
        "topics": [
            "Mbledhja pa mbartje",
            "Mbledhja me mbartje",
            "Zbritja pa huamarrje",
            "Zbritja me huamarrje",
            "Problemet me një veprim"
        ],
        "objectives": [
            "Të kryejë mbledhje dhe zbritje deri në 100",
            "Të zgjidhë probleme të thjeshta matematikore"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "math",
        "unit": 3,
        "title": "Shumëzimi dhe Pjesëtimi",
        "description": "Hyrje në shumëzim dhe pjesëtim",
        "topics": [
            "Shumëzimi si mbledhje e përsëritur",
            "Tabela e shumëzimit 2, 3, 5, 10",
            "Pjesëtimi si zbritje e përsëritur",
            "Lidhja midis shumëzimit dhe pjesëtimit"
        ],
        "objectives": [
            "Të kuptojë konceptin e shumëzimit",
            "Të mësojë tabelat themelore të shumëzimit",
            "Të kuptojë konceptin e pjesëtimit"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "math",
        "unit": 4,
        "title": "Matja dhe Njësitë",
        "description": "Matja e gjatësisë, peshës, kohës",
        "topics": [
            "Matja e gjatësisë (cm, m)",
            "Matja e peshës (kg, g)",
            "Matja e kohës (ora, minuta)",
            "Paraja (lekë dhe qindarka)"
        ],
        "objectives": [
            "Të përdorë njësitë e matjes",
            "Të lexojë orën",
            "Të kryejë operacione me para"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "math",
        "unit": 5,
        "title": "Gjeometria",
        "description": "Forma dhe hapësira",
        "topics": [
            "Format themelore (rreth, katror, trekëndësh, drejtkëndësh)",
            "Vija e drejtë dhe lakore",
            "Pozicioni në hapësirë",
            "Simetria"
        ],
        "objectives": [
            "Të identifikojë format gjeometrike",
            "Të përshkruajë pozicionin e objekteve"
        ]
    },
    
    # GJUHË SHQIPE (Albanian Language)
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "albanian",
        "unit": 1,
        "title": "Alfabeti dhe Tingujt",
        "description": "Përsëritje dhe thellim i alfabetit shqip",
        "topics": [
            "36 shkronjat e alfabetit",
            "Zanore dhe bashkëtingëllore",
            "Tingujt e gjatë dhe të shkurtër",
            "Ndarjet në rrokje"
        ],
        "objectives": [
            "Të njohë të gjitha shkronjat",
            "Të dallojë zanoret nga bashkëtingëlloret",
            "Të ndajë fjalët në rrokje"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "albanian",
        "unit": 2,
        "title": "Leximi me Kuptim",
        "description": "Zhvillimi i aftësive të leximit",
        "topics": [
            "Leximi i teksteve të shkurtra",
            "Kuptimi i lexuarit",
            "Personazhet dhe ngjarjet",
            "Përmbledhja e tekstit"
        ],
        "objectives": [
            "Të lexojë me shpejtësi dhe saktësi",
            "Të kuptojë tekstin e lexuar",
            "Të identifikojë personazhet kryesore"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "albanian",
        "unit": 3,
        "title": "Shkrimi",
        "description": "Zhvillimi i aftësive të shkrimit",
        "topics": [
            "Shkronja e madhe dhe e vogël",
            "Shenjat e pikësimit",
            "Shkrimi i fjalisë së thjeshtë",
            "Përshkrimi i objekteve dhe personave"
        ],
        "objectives": [
            "Të shkruajë shkronja të qarta",
            "Të përdorë shenjat e pikësimit",
            "Të shkruajë fjali të thjeshta"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "albanian",
        "unit": 4,
        "title": "Gramatika Themelore",
        "description": "Njohja e pjesëve të ligjëratës",
        "topics": [
            "Emri (njëjës dhe shumës)",
            "Mbiemri (cilësor)",
            "Folja (e tashme)",
            "Fjalia pohore dhe mohore"
        ],
        "objectives": [
            "Të dallojë emrat, mbiemrat dhe foljet",
            "Të formojë shumësin e emrave",
            "Të ndërtojë fjali të thjeshta"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "albanian",
        "unit": 5,
        "title": "Letërsia për Fëmijë",
        "description": "Përralla, poezi dhe tregime",
        "topics": [
            "Përrallat popullore shqiptare",
            "Poezi për fëmijë",
            "Tregime të shkurtra",
            "Dramatizimi i teksteve"
        ],
        "objectives": [
            "Të lexojë dhe kuptojë tekstet letrare",
            "Të mësojë poezi përmendësh",
            "Të dramatizojë tregime"
        ]
    },
    
    # SHKENCA (Science)
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "science",
        "unit": 1,
        "title": "Trupi Ynë",
        "description": "Njohja e pjesëve të trupit dhe funksioneve",
        "topics": [
            "Pjesët e trupit",
            "Pesë shqisat",
            "Higjina personale",
            "Ushqimi i shëndetshëm"
        ],
        "objectives": [
            "Të identifikojë pjesët e trupit",
            "Të kuptojë rolin e pesë shqisave",
            "Të praktikojë higjienën personale"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "science",
        "unit": 2,
        "title": "Bota e Gjallë",
        "description": "Kafshët dhe bimët",
        "topics": [
            "Kafshët dhe habitatet e tyre",
            "Bimët dhe pjesët e tyre",
            "Zinxhiri ushqimor",
            "Kujdesi për natyrën"
        ],
        "objectives": [
            "Të klasifikojë kafshët dhe bimët",
            "Të kuptojë konceptin e habitatit",
            "Të respektojë natyrën"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "science",
        "unit": 3,
        "title": "Materia dhe Energjia",
        "description": "Vetitë themelore të materieve",
        "topics": [
            "Gjendjet e materies (ngurtë, lëng, gaz)",
            "Nxehtësia dhe ftohja",
            "Drita dhe hijet",
            "Tingujt"
        ],
        "objectives": [
            "Të identifikojë gjendjet e materies",
            "Të vërejë ndryshimet në material",
            "Të eksperimentojë me dritë dhe tinguj"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "science",
        "unit": 4,
        "title": "Toka dhe Qielli",
        "description": "Planeti ynë dhe hapësira",
        "topics": [
            "Dita dhe nata",
            "Stinët e vitit",
            "Moti dhe klima",
            "Dielli, Hëna dhe yjet"
        ],
        "objectives": [
            "Të kuptojë ciklet natyrore",
            "Të vërejë ndryshimet në mot",
            "Të identifikojë objektet qiellore"
        ]
    },
    
    # TEKNOLOGJI & KODIM (Technology & Coding)
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "tech",
        "unit": 1,
        "title": "Njohja me Kompjuterin",
        "description": "Bazat e teknologjisë",
        "topics": [
            "Pjesët e kompjuterit",
            "Si të përdorim miun dhe tastierën",
            "Ndezja dhe fikja e kompjuterit",
            "Kujdesi për pajisjet"
        ],
        "objectives": [
            "Të identifikojë pjesët e kompjuterit",
            "Të përdorë tastierën dhe miun",
            "Të kujdeset për pajisjet"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "tech",
        "unit": 2,
        "title": "Siguria në Internet",
        "description": "Përdorimi i sigurt i internetit",
        "topics": [
            "Çfarë është interneti",
            "Rregullat e sigurta online",
            "Passwordet e forta",
            "Të dhënat personale"
        ],
        "objectives": [
            "Të kuptojë rregullat e sigurisë online",
            "Të mbrojë të dhënat personale",
            "Të krijojë passworde të sigurta"
        ]
    },
    {
        "id": str(uuid.uuid4()),
        "grade": 2,
        "subject_id": "tech",
        "unit": 3,
        "title": "Kodimi për Fillestarë",
        "description": "Hyrje në mendimin kompjuterik",
        "topics": [
            "Algoritmet e thjeshta",
            "Sekuenca (rradhitja)",
            "Përsëritja (loops)",
            "Lojëra me kod (Scratch Jr, Code.org)"
        ],
        "objectives": [
            "Të kuptojë konceptin e algoritmit",
            "Të krijojë sekuenca të thjeshta",
            "Të përdorë mjete kodimi për fëmijë"
        ]
    }
]

# Insert curriculum
result = db.curriculum.insert_many(curriculum_units)
print(f"✅ U krijuan {len(result.inserted_ids)} njësi kurrikulare për Klasën 2!")

# Weekly Hours for Grade 2
weekly_hours = {
    "id": str(uuid.uuid4()),
    "grade": 2,
    "year": "2024-2025",
    "subjects": [
        {"subject_id": "math", "name_sq": "Matematikë", "hours_per_week": 5},
        {"subject_id": "albanian", "name_sq": "Gjuhë Shqipe", "hours_per_week": 6},
        {"subject_id": "science", "name_sq": "Shkencë", "hours_per_week": 3},
        {"subject_id": "english", "name_sq": "Anglisht", "hours_per_week": 2},
        {"subject_id": "tech", "name_sq": "Teknologji & Kodim", "hours_per_week": 2},
        {"subject_id": "art", "name_sq": "Art", "hours_per_week": 2},
        {"subject_id": "music", "name_sq": "Muzikë", "hours_per_week": 1},
        {"subject_id": "physical_education", "name_sq": "Edukim Fizik", "hours_per_week": 3}
    ],
    "total_hours": 24
}

db.weekly_hours.insert_one(weekly_hours)
print(f"✅ U krijuan orët javore për Klasën 2!")

print("\n📚 PËRMBLEDHJE:")
print(f"   • Matematikë: 5 njësi")
print(f"   • Gjuhë Shqipe: 5 njësi")
print(f"   • Shkencë: 4 njësi")
print(f"   • Teknologji: 3 njësi")
print(f"   • TOTALI: {len(curriculum_units)} njësi kurrikulare")
print(f"   • Orë javore: 24 orë/javë")
