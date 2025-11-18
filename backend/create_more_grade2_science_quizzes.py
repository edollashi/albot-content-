"""
Krijoj 8 kuize të reja SHKENCË për Klasën 2
Kuize që ndihmojnë fëmijët të kuptojnë botën rreth tyre
"""
from pymongo import MongoClient
import os
import uuid

mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/')
client = MongoClient(mongo_url)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]

new_quizzes = [
    # KUIZ 1: Trupi Ynë dhe Organet
    {
        "quiz_id": "science_grade2_body_organs",
        "title_sq": "Trupi Ynë dhe Organet",
        "title_en": "Our Body and Organs",
        "subject_id": "science",
        "description_sq": "Njohja e pjesëve kryesore të trupit tonë",
        "description_en": "Learning about main parts of our body",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili organ na ndihmon të mendojmë?",
                "question_en": "Which organ helps us think?",
                "options": ["Truri", "Zemra", "Stomaku", "Mushkëritë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili organ na ndihmon të thithim ajrin?",
                "question_en": "Which organ helps us breathe?",
                "options": ["Mushkëritë", "Zemra", "Stomaku", "Truri"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili organ pompëzon gjakun në trup?",
                "question_en": "Which organ pumps blood in the body?",
                "options": ["Zemra", "Truri", "Mushkëritë", "Mëlçia"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa duar kemi?",
                "question_en": "How many hands do we have?",
                "options": ["2", "4", "1", "3"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili organ na ndihmon të shohim?",
                "question_en": "Which organ helps us see?",
                "options": ["Sytë", "Veshët", "Hunda", "Gjuha"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa këmbë kemi?",
                "question_en": "How many legs do we have?",
                "options": ["2", "4", "1", "3"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cfarë na mbron trurinfond?",
                "question_en": "What protects our brain?",
                "options": ["Kafka", "Lëkura", "Flokët", "Syri"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili organ na ndihmon të dëgjojmë?",
                "question_en": "Which organ helps us hear?",
                "options": ["Veshët", "Sytë", "Hunda", "Goja"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë na mbron lëkura?",
                "question_en": "What does skin protect us from?",
                "options": ["Bakteret dhe dëmtimet", "Vetëm uji", "Vetëm dielli", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa gishta kemi në një dorë?",
                "question_en": "How many fingers on one hand?",
                "options": ["5", "10", "4", "6"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 2: Pesë Shqisat
    {
        "quiz_id": "science_grade2_five_senses",
        "title_sq": "Pesë Shqisat Tona",
        "title_en": "Our Five Senses",
        "subject_id": "science",
        "description_sq": "Si ndjejmë botën rreth nesh",
        "description_en": "How we sense the world around us",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë shohim?",
                "question_en": "What do we see with?",
                "options": ["Me sy", "Me veshë", "Me hundë", "Me gjuhë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë dëgjojmë zërat?",
                "question_en": "What do we hear sounds with?",
                "options": ["Me veshë", "Me sy", "Me hundë", "Me duar"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë nuhasim erinat?",
                "question_en": "What do we smell with?",
                "options": ["Me hundë", "Me sy", "Me veshë", "Me gojë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë shijojmë ushqimin?",
                "question_en": "What do we taste food with?",
                "options": ["Me gjuhë", "Me sy", "Me hundë", "Me duar"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Me çfarë prekëm gjërat?",
                "question_en": "What do we touch things with?",
                "options": ["Me duar dhe lëkurë", "Me sy", "Me veshë", "Me hundë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa shqisa kryesore ka njeriu?",
                "question_en": "How many main senses does a human have?",
                "options": ["5", "3", "7", "10"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cilën shqisë përdor nëse dëshiron të dish nëse një lule ka erë të mirë?",
                "question_en": "Which sense do you use to know if a flower smells good?",
                "options": ["Nuhatja", "Shikimi", "Dëgjimi", "Shijimi"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cilën shqisë përdor nëse dëshiron të dish nëse ujë është i nxehtë ose i ftohtë?",
                "question_en": "Which sense tells if water is hot or cold?",
                "options": ["Prekja", "Shikimi", "Dëgjimi", "Shijimi"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cilën shqisë përdor për të lexuar një libër?",
                "question_en": "Which sense do you use to read a book?",
                "options": ["Shikimi", "Dëgjimi", "Nuhatja", "Shijimi"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cilën shqisë përdor për të dëgjuar muzikën?",
                "question_en": "Which sense do you use to hear music?",
                "options": ["Dëgjimi", "Shikimi", "Prekja", "Nuhatja"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 3: Ushqimi i Shëndetshëm
    {
        "quiz_id": "science_grade2_healthy_food",
        "title_sq": "Ushqimi i Shëndetshëm",
        "title_en": "Healthy Food",
        "subject_id": "science",
        "description_sq": "Pse duhet të hamë ushqim të shëndetshëm",
        "description_en": "Why we should eat healthy food",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili ushqim është më i shëndetshëm?",
                "question_en": "Which food is healthier?",
                "options": ["Mollë", "Ëmbëlsira", "Çipsa", "Pije gazuese"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë duhet të pimë më shumë çdo ditë?",
                "question_en": "What should we drink most every day?",
                "options": ["Ujë", "Pije gazuese", "Kafe", "Lëng artificial"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili ushqim na jep energji për të luajtur?",
                "question_en": "Which food gives us energy to play?",
                "options": ["Frutat dhe perimet", "Vetëm ëmbëlsira", "Vetëm çipsa", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa herë duhet të hamë në ditë?",
                "question_en": "How many times should we eat per day?",
                "options": ["3 herë (mëngjes, drekë, darkë)", "1 herë", "10 herë", "Kurrë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili ushqim është i mirë për dhëmbët?",
                "question_en": "Which food is good for teeth?",
                "options": ["Qumësht dhe djathë", "Ëmbëlsira", "Pije gazuese", "Çokollatë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Pse duhet të hamë perime?",
                "question_en": "Why should we eat vegetables?",
                "options": ["Na bëjnë të fortë dhe të shëndetshëm", "Vetëm për shije", "Nuk ka arsye", "Janë të këqija"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa gota ujë duhet të pimë në ditë?",
                "question_en": "How many glasses of water per day?",
                "options": ["6-8 gota", "1 gotë", "20 gota", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cili vakt është më i rëndësishëm i ditës?",
                "question_en": "Which meal is most important of the day?",
                "options": ["Mëngjesi", "Darka", "Snacks", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë duhet të hamë para se të shkojmë në shkollë?",
                "question_en": "What should we eat before going to school?",
                "options": ["Mëngjes të shëndetshëm", "Vetëm ëmbëlsira", "Asgjë", "Çipsa"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Pse nuk duhet të hamë shumë ëmbëlsira?",
                "question_en": "Why shouldn't we eat too many sweets?",
                "options": ["Dëmtojnë dhëmbët dhe shëndetin", "Janë të shijshme", "Na bëjnë të lumtur", "Nuk ka problem"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 4: Kafshët dhe Habitatet
    {
        "quiz_id": "science_grade2_animals_habitats",
        "title_sq": "Kafshët dhe Habitatet e Tyre",
        "title_en": "Animals and Their Habitats",
        "subject_id": "science",
        "description_sq": "Ku jetojnë kafshë të ndryshme",
        "description_en": "Where different animals live",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Ku jeton peshku?",
                "question_en": "Where does a fish live?",
                "options": ["Në ujë", "Në pemë", "Nën tokë", "Në shpellë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Ku jeton zogut?",
                "question_en": "Where does a bird live?",
                "options": ["Në pemë/fole", "Në ujë", "Nën tokë", "Në shkretëtirë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila kafshë jeton në det?",
                "question_en": "Which animal lives in the sea?",
                "options": ["Balena", "Elefanti", "Lepuri", "Macja"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Ku jeton ariu?",
                "question_en": "Where does a bear live?",
                "options": ["Në pyll", "Në det", "Në shkretëtirë", "Në liqen"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila kafshë jeton në shkretëtirë?",
                "question_en": "Which animal lives in the desert?",
                "options": ["Deveja", "Pingu", "Balena", "Bretkosa"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Ku jetojnë pingët?",
                "question_en": "Where do penguins live?",
                "options": ["Në Antarktik (vende të ftohta)", "Në shkretëtirë", "Në xhungël", "Në liqene të nxehta"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila kafshë jeton në xhungël?",
                "question_en": "Which animal lives in the jungle?",
                "options": ["Majmuni", "Ariu polar", "Deveja", "Pingu"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Ku ndërtojnë folenë zogjtë?",
                "question_en": "Where do birds build their nests?",
                "options": ["Në pemë", "Nën ujë", "Nën tokë", "Në shkretëtirë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila kafshë jeton nën tokë?",
                "question_en": "Which animal lives underground?",
                "options": ["Minjtë e tokës", "Zogjtë", "Peshqit", "Majmunët"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila kafshë mund të jetojë edhe në ujë edhe në tokë?",
                "question_en": "Which animal can live in water and on land?",
                "options": ["Bretkosa", "Peshku", "Zogu", "Macja"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 5: Bimët dhe Pjesët e Tyre
    {
        "quiz_id": "science_grade2_plants_parts",
        "title_sq": "Bimët dhe Pjesët e Tyre",
        "title_en": "Plants and Their Parts",
        "subject_id": "science",
        "description_sq": "Si rriten bimët dhe çfarë kanë nevojë",
        "description_en": "How plants grow and what they need",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila pjesë e bimës është nën tokë?",
                "question_en": "Which part of plant is underground?",
                "options": ["Rrënjët", "Lulet", "Gjethet", "Frytet"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë prodhon oksigjen që thithim?",
                "question_en": "What produces oxygen we breathe?",
                "options": ["Bimët dhe pemët", "Gurët", "Uji", "Toka"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë kanë nevojë bimët për të rritur?",
                "question_en": "What do plants need to grow?",
                "options": ["Ujë, dritë dielli, ajër", "Vetëm ujë", "Vetëm tokë", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila pjesë e bimës bën fotosintezën?",
                "question_en": "Which part of plant makes photosynthesis?",
                "options": ["Gjethet", "Rrënjët", "Lulet", "Trungu"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë nxjerr bimja përmes gjethevenë ditën?",
                "question_en": "What does plant release through leaves in daytime?",
                "options": ["Oksigjen", "Tym", "Ujë i zi", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Ku mban bimja ujin?",
                "question_en": "Where does plant store water?",
                "options": ["Në rrënjë, trup dhe gjethe", "Vetëm në lule", "Vetëm në fryte", "Asgjëkund"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë bëjnë lulet në bimë?",
                "question_en": "What do flowers do in a plant?",
                "options": ["Bëjnë fara për bimë të reja", "Thithin ujin", "Bëjnë hije", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Pse janë gjethet e shumicës së bimëve jeshile?",
                "question_en": "Why are most plant leaves green?",
                "options": ["Për shkak të klorofilit", "Për bukuri", "S'ka arsye", "Për të fshehur"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë ndodh nëse një bimë nuk merr ujë?",
                "question_en": "What happens if plant doesn't get water?",
                "options": ["Thahet dhe vdes", "Rritet më shpejt", "Asgjë", "Bëhet më e fortë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cila pjesë e pemës mban trungunjë lart?",
                "question_en": "Which part holds tree trunk up?",
                "options": ["Trungu", "Gjethet", "Lulet", "Frytet"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 6: Uji dhe Cikli i Ujit
    {
        "quiz_id": "science_grade2_water_cycle",
        "title_sq": "Uji dhe Cikli i Ujit",
        "title_en": "Water and Water Cycle",
        "subject_id": "science",
        "description_sq": "Si lëviz uji në natyrë",
        "description_en": "How water moves in nature",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "medium",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në sa gjendje mund të jetë uji?",
                "question_en": "How many states can water be in?",
                "options": ["3 (ngurtë, lëng, gaz)", "1", "2", "5"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë quhet uji i ngurtë?",
                "question_en": "What is solid water called?",
                "options": ["Akull", "Avull", "Shi", "Liqeni"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë ndodh me ujin kur nxehet shumë?",
                "question_en": "What happens to water when heated a lot?",
                "options": ["Bëhet avull", "Bëhet akull", "Bëhet më i ëmbël", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë ndodh me ujin kur ftohet shumë?",
                "question_en": "What happens to water when very cold?",
                "options": ["Bëhet akull", "Bëhet avull", "Zhduket", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Nga vjen shiu?",
                "question_en": "Where does rain come from?",
                "options": ["Nga retë në qiell", "Nga toka", "Nga hëna", "Nga yjet"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Pse është i rëndësishëm uji për jetën?",
                "question_en": "Why is water important for life?",
                "options": ["Të gjithë gjallesat kanë nevojë për ujë", "Vetëm për pije", "Vetëm për larje", "Nuk është i rëndësishëm"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë ndodh me ujin e detit kur dielli e nxeh?",
                "question_en": "What happens to sea water when sun heats it?",
                "options": ["Avullon dhe bëhet re", "Bëhet akull", "Zhduket përgjithmonë", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Si quhet uji që bie nga qielli?",
                "question_en": "What is water falling from sky called?",
                "options": ["Shi", "Lum", "Liqen", "Det"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Ku grumbullohet uji i shiut?",
                "question_en": "Where does rain water collect?",
                "options": ["Në lumenj, liqene, det", "Vetëm në male", "Vetëm në tokë", "Asgjëkund"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Pse duhet të kursejmë ujin?",
                "question_en": "Why should we save water?",
                "options": ["Sepse është i vlefshëm dhe i kufizuar", "Nuk duhet", "Vetëm për para", "Ka shumë ujë"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 7: Dielli, Hëna dhe Yjet
    {
        "quiz_id": "science_grade2_sun_moon_stars",
        "title_sq": "Dielli, Hëna dhe Yjet",
        "title_en": "Sun, Moon and Stars",
        "subject_id": "science",
        "description_sq": "Objektet në qiellin tonë",
        "description_en": "Objects in our sky",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Kur shfaqet dielli?",
                "question_en": "When does the sun appear?",
                "options": ["Ditën", "Natën", "Kurrë", "Vetëm dimër"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Kur shfaqet hëna?",
                "question_en": "When does the moon appear?",
                "options": ["Natën", "Ditën", "Kurrë", "Vetëm verën"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë na jep dielli?",
                "question_en": "What does the sun give us?",
                "options": ["Dritë dhe nxehtësi", "Vetëm ujë", "Vetëm erë", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Pse kemi ditë dhe natë?",
                "question_en": "Why do we have day and night?",
                "options": ["Toka rrotullohet rreth vetes", "Dielli fle", "Hëna na mbulon", "S'dihet"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa kohë zgjat një ditë e plotë?",
                "question_en": "How long is one full day?",
                "options": ["24 orë", "12 orë", "48 orë", "10 orë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë janë yjet?",
                "question_en": "What are stars?",
                "options": ["Topa të mëdha zjarri shumë larg", "Drita në qiell", "Kafshë", "Gurë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Kur i shohim yjet më mirë?",
                "question_en": "When do we see stars best?",
                "options": ["Natën e kthjellët", "Ditën", "Kur bie shi", "Kurrë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë është dielli për ne?",
                "question_en": "What is the sun to us?",
                "options": ["Ylli më i afërt", "Planeti", "Hëna", "Rrufeja"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Pse ndryshon forma e hënës?",
                "question_en": "Why does moon's shape change?",
                "options": ["Për shkak të pozicionit të saj", "Hëna rritet", "Hëna zvogëlohet", "Nuk ndryshon"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "A prodhon hëna dritë vetë?",
                "question_en": "Does moon produce its own light?",
                "options": ["Jo, pasqyron dritën e diellit", "Po", "Ndonjëherë", "S'dihet"],
                "correct_answer": 0
            }
        ]
    },
    
    # KUIZ 8: Stinët e Vitit
    {
        "quiz_id": "science_grade2_seasons",
        "title_sq": "Stinët e Vitit",
        "title_en": "Seasons of the Year",
        "subject_id": "science",
        "description_sq": "Pranvera, vera, vjeshtarë dhe dimri",
        "description_en": "Spring, summer, autumn and winter",
        "age_group": "6-10",
        "grade_level": 2,
        "difficulty": "easy",
        "questions": [
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Sa stinë ka në vit?",
                "question_en": "How many seasons in a year?",
                "options": ["4", "2", "6", "12"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në cilën stinë bie bore?",
                "question_en": "In which season does snow fall?",
                "options": ["Dimër", "Verë", "Pranverë", "Vjeshtë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në cilën stinë është më nxehtë?",
                "question_en": "Which season is hottest?",
                "options": ["Verë", "Dimër", "Vjeshtë", "Pranverë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në cilën stinë lulëzojnë lulet?",
                "question_en": "In which season do flowers bloom?",
                "options": ["Pranverë", "Dimër", "Vjeshtë", "Kurrë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në cilën stinë bien gjethet nga pemët?",
                "question_en": "In which season do leaves fall from trees?",
                "options": ["Vjeshtë", "Pranverë", "Verë", "Dimër"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Cilat janë 4 stinët?",
                "question_en": "What are the 4 seasons?",
                "options": ["Pranverë, Verë, Vjeshtë, Dimër", "Vetëm verë dhe dimër", "Vetëm pranverë dhe vjeshtë", "Asnjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë veshim në dimër?",
                "question_en": "What do we wear in winter?",
                "options": ["Rroba të trasha dhe xhaketa", "Rroba të lehta", "Kostume banje", "Asgjë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë bëjnë disa kafshë në dimër?",
                "question_en": "What do some animals do in winter?",
                "options": ["Hibernojnë (flenë)", "Lozin më shumë", "Notojnë", "Fluturojnë larg"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Në cilën stinë shkoјmë në plazh?",
                "question_en": "In which season do we go to beach?",
                "options": ["Verë", "Dimër", "Kurrë", "Pranverë"],
                "correct_answer": 0
            },
            {
                "id": str(uuid.uuid4()),
                "question_sq": "Çfarë ngjyre janë gjethet në vjeshtë?",
                "question_en": "What color are leaves in autumn?",
                "options": ["Portokalli, të verdha, kafe", "Vetëm jeshile", "Blu", "Rozë"],
                "correct_answer": 0
            }
        ]
    }
]

# Fshi kuizet e vjetra (nëse ekzistojnë)
quiz_ids = [q["quiz_id"] for q in new_quizzes]
db.quizzes.delete_many({"quiz_id": {"$in": quiz_ids}})

# Fut kuizet e reja
result = db.quizzes.insert_many(new_quizzes)

print(f"✅ U krijuan {len(result.inserted_ids)} kuize të reja SHKENCË për Klasën 2!")
print("\n🔬 Kuizet e reja:")
for quiz in new_quizzes:
    print(f"  • {quiz['title_sq']} ({len(quiz['questions'])} pyetje)")

print(f"\n📊 TOTAL: {sum(len(q['questions']) for q in new_quizzes)} pyetje të reja!")
print("\n💡 Këto kuize ndihmojnë fëmijët të kuptojnë:")
print("   - Trupin e tyre dhe shëndetin")
print("   - Botën e gjallë (kafshë, bimë)")
print("   - Dukuritë natyrore (uji, qielli, stinët)")
