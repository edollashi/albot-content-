#!/usr/bin/env python3
"""
History Quizzes Creator - Albanian and World History for Grade 2
Focus: Essential historical facts children must know
"""
import os
from pymongo import MongoClient

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL')
client = MongoClient(mongo_url)
db = client['albot_edu']

print("🏛️ CREATING HISTORY QUIZZES")
print("="*70)

history_quizzes = [
    # ALBANIAN HISTORY QUIZZES
    {
        "quiz_id": "history_grade2_albania_symbols",
        "subject_id": "history",
        "title_sq": "Simbolet Kombëtare të Shqipërisë",
        "title_en": "National Symbols of Albania",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "albanian_history",
        "theme_id": "national_identity",
        "questions": [
            {
                "question_sq": "Çfarë ngjyre ka flamuri i Shqipërisë?",
                "question_en": "What color is Albania's flag?",
                "options": ["I kuq me shqiponjë të zezë", "I gjelbër", "I bardhë", "I kaltër"],
                "correct_answer": "I kuq me shqiponjë të zezë",
                "explanation_sq": "Flamuri shqiptar është i kuq me një shqiponjë me dy koka të zezë në mes.",
                "explanation_en": "The Albanian flag is red with a black double-headed eagle in the center."
            },
            {
                "question_sq": "Çfarë përfaqëson shqiponja në flamur?",
                "question_en": "What does the eagle on the flag represent?",
                "options": ["Lirinë dhe forcën", "Detin", "Malin", "Qiellin"],
                "correct_answer": "Lirinë dhe forcën",
                "explanation_sq": "Shqiponja është simbol i lirisë, forcës dhe krenarisë së kombit shqiptar.",
                "explanation_en": "The eagle is a symbol of freedom, strength and pride of the Albanian nation."
            },
            {
                "question_sq": "Kur festohet Dita e Pavarësisë së Shqipërisë?",
                "question_en": "When is Albania's Independence Day celebrated?",
                "options": ["28 Nëntor", "1 Janar", "1 Maj", "10 Qershor"],
                "correct_answer": "28 Nëntor",
                "explanation_sq": "Më 28 Nëntor 1912, Shqipëria shpalli pavarësinë e saj.",
                "explanation_en": "On November 28, 1912, Albania declared its independence."
            },
            {
                "question_sq": "Cila është kryeqyteti i Shqipërisë?",
                "question_en": "What is the capital of Albania?",
                "options": ["Tirana", "Durrësi", "Vlora", "Shkodra"],
                "correct_answer": "Tirana",
                "explanation_sq": "Tirana është qyteti më i madh dhe kryeqyteti i Shqipërisë.",
                "explanation_en": "Tirana is the largest city and capital of Albania."
            },
            {
                "question_sq": "Çfarë gjuhe flasim ne në Shqipëri?",
                "question_en": "What language do we speak in Albania?",
                "options": ["Shqip", "Anglisht", "Italisht", "Greqisht"],
                "correct_answer": "Shqip",
                "explanation_sq": "Gjuha shqipe është gjuha zyrtare e Shqipërisë dhe ka alfabetin e saj të veçantë.",
                "explanation_en": "Albanian is the official language of Albania and has its own unique alphabet."
            },
            {
                "question_sq": "Çfarë është 'Himni i Flamurit'?",
                "question_en": "What is 'Hymn to the Flag'?",
                "options": ["Himni kombëtar i Shqipërisë", "Një këngë", "Një film", "Një libër"],
                "correct_answer": "Himni kombëtar i Shqipërisë",
                "explanation_sq": "'Hymni i Flamurit' është himni ynë kombëtar, shkruar nga Asdreni.",
                "explanation_en": "'Hymn to the Flag' is our national anthem, written by Asdreni."
            },
            {
                "question_sq": "Cilat janë ngjyrat e flamurit shqiptar?",
                "question_en": "What are the colors of the Albanian flag?",
                "options": ["E kuqe dhe e zezë", "E bardhë dhe e kaltër", "E gjelbër dhe e bardhë", "E verdhë dhe e kuqe"],
                "correct_answer": "E kuqe dhe e zezë",
                "explanation_sq": "Flamuri ka dy ngjyra kryesore: e kuqe (sfondi) dhe e zezë (shqiponja).",
                "explanation_en": "The flag has two main colors: red (background) and black (the eagle)."
            },
            {
                "question_sq": "Çfarë kuptimi ka shqiponja me dy koka?",
                "question_en": "What is the meaning of the two-headed eagle?",
                "options": ["Shikon në lindje dhe perëndim", "Ka dy ngjyra", "Ka dy krahë", "Ka dy këmbë"],
                "correct_answer": "Shikon në lindje dhe perëndim",
                "explanation_sq": "Shqiponja me dy koka simbolizon se Shqipëria shikon dhe ruan të gjitha territoret shqiptare.",
                "explanation_en": "The two-headed eagle symbolizes that Albania looks after and protects all Albanian territories."
            }
        ]
    },
    {
        "quiz_id": "history_grade2_albania_heroes",
        "subject_id": "history",
        "title_sq": "Heronjtë Shqiptarë",
        "title_en": "Albanian Heroes",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "albanian_history",
        "theme_id": "heroes",
        "questions": [
            {
                "question_sq": "Kush ishte Skënderbeu?",
                "question_en": "Who was Skanderbeg?",
                "options": ["Heroi kombëtar i Shqipërisë", "Një mësues", "Një piktor", "Një këngëtar"],
                "correct_answer": "Heroi kombëtar i Shqipërisë",
                "explanation_sq": "Gjergj Kastrioti Skënderbeu ishte një hero i madh që mbrojti Shqipërinë nga pushtuesit.",
                "explanation_en": "Gjergj Kastrioti Skanderbeg was a great hero who defended Albania from invaders."
            },
            {
                "question_sq": "Çfarë mbante Skënderbeu në kokë?",
                "question_en": "What did Skanderbeg wear on his head?",
                "options": ["Përmti me brirë dhi", "Kurorë", "Kapelë", "Asgjë"],
                "correct_answer": "Përmti me brirë dhi",
                "explanation_sq": "Skënderbeu mbante një përmti të famshme me brirë dhi, që është simbol i tij i njohur.",
                "explanation_en": "Skanderbeg wore a famous helmet with goat horns, which is his well-known symbol."
            },
            {
                "question_sq": "Në cilin shekull jetoi Skënderbeu?",
                "question_en": "In which century did Skanderbeg live?",
                "options": ["Shekulli 15 (1400)", "Shekulli 20", "Shekulli 10", "Shekulli 21"],
                "correct_answer": "Shekulli 15 (1400)",
                "explanation_sq": "Skënderbeu jetoi në shekullin e 15-të dhe luftoi kundër Perandorisë Osmane për 25 vjet.",
                "explanation_en": "Skanderbeg lived in the 15th century and fought against the Ottoman Empire for 25 years."
            },
            {
                "question_sq": "Kush ishte Ismail Qemali?",
                "question_en": "Who was Ismail Qemali?",
                "options": ["Atdhetari që shpalli pavarësinë", "Një piktor", "Një shkrimtar", "Një sportist"],
                "correct_answer": "Atdhetari që shpalli pavarësinë",
                "explanation_sq": "Ismail Qemali shpalli pavarësinë e Shqipërisë më 28 Nëntor 1912 në Vlorë.",
                "explanation_en": "Ismail Qemali declared Albania's independence on November 28, 1912 in Vlora."
            },
            {
                "question_sq": "Në cilin qytet u shpall pavarësia e Shqipërisë?",
                "question_en": "In which city was Albania's independence declared?",
                "options": ["Vlorë", "Tiranë", "Durrës", "Shkodër"],
                "correct_answer": "Vlorë",
                "explanation_sq": "Vlora është qyteti historik ku u ngrit flamuri shqiptar dhe u shpall pavarësia.",
                "explanation_en": "Vlora is the historic city where the Albanian flag was raised and independence was declared."
            },
            {
                "question_sq": "Çfarë luftoi Skënderbeu?",
                "question_en": "What did Skanderbeg fight for?",
                "options": ["Lirinë e Shqipërisë", "Para", "Tokë", "Ushqim"],
                "correct_answer": "Lirinë e Shqipërisë",
                "explanation_sq": "Skënderbeu luftoi me trimëri për të mbrojtur lirinë dhe pavarësinë e Shqipërisë.",
                "explanation_en": "Skanderbeg fought bravely to protect Albania's freedom and independence."
            },
            {
                "question_sq": "Çfarë simboli ka Skënderbeu?",
                "question_en": "What is Skanderbeg's symbol?",
                "options": ["Shqiponja", "Luani", "Ujku", "Ariu"],
                "correct_answer": "Shqiponja",
                "explanation_sq": "Shqiponja është simboli i Skënderbeut dhe i gjithë kombit shqiptar.",
                "explanation_en": "The eagle is Skanderbeg's symbol and the symbol of the entire Albanian nation."
            },
            {
                "question_sq": "Pse është i rëndësishëm 28 Nëntori?",
                "question_en": "Why is November 28 important?",
                "options": ["Dita e Pavarësisë", "Dita e Krishtlindjes", "Dita e Vitit të Ri", "Dita e Verës"],
                "correct_answer": "Dita e Pavarësisë",
                "explanation_sq": "28 Nëntori është Dita e Flamurit dhe Dita e Pavarësisë, festa më e madhe kombëtare.",
                "explanation_en": "November 28 is Flag Day and Independence Day, the biggest national celebration."
            }
        ]
    },
    {
        "quiz_id": "history_grade2_albania_ancient",
        "subject_id": "history",
        "title_sq": "Shqipëria e Lashtë - Ilirët",
        "title_en": "Ancient Albania - The Illyrians",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "albanian_history",
        "theme_id": "ancient",
        "questions": [
            {
                "question_sq": "Kush jetonin në Shqipëri para shumë kohësh?",
                "question_en": "Who lived in Albania long ago?",
                "options": ["Ilirët", "Vikingët", "Indianët", "Eskimezët"],
                "correct_answer": "Ilirët",
                "explanation_sq": "Ilirët ishin popujt e lashtë që jetonin në territorin e Shqipërisë së sotme.",
                "explanation_en": "The Illyrians were ancient people who lived in the territory of today's Albania."
            },
            {
                "question_sq": "A janë shqiptarët pasardhës të Ilirëve?",
                "question_en": "Are Albanians descendants of the Illyrians?",
                "options": ["Po, ne vijmë nga Ilirët", "Jo", "Nuk dihet", "Nga Marsi"],
                "correct_answer": "Po, ne vijmë nga Ilirët",
                "explanation_sq": "Shqiptarët konsiderohen pasardhës të drejtpërdrejtë të Ilirëve të lashtë.",
                "explanation_en": "Albanians are considered direct descendants of the ancient Illyrians."
            },
            {
                "question_sq": "Çfarë bënin Ilirët?",
                "question_en": "What did the Illyrians do?",
                "options": ["Bujqësi, blegtori, tregti", "Fluturuan", "Notuan gjithë ditën", "Luajtën video lojëra"],
                "correct_answer": "Bujqësi, blegtori, tregti",
                "explanation_sq": "Ilirët merreshin me bujqësi (bimë), blegtori (kafshë) dhe tregti me popujt fqinjë.",
                "explanation_en": "Illyrians practiced agriculture (plants), livestock (animals) and trade with neighboring peoples."
            },
            {
                "question_sq": "A ishin Ilirët luftarë të mirë?",
                "question_en": "Were the Illyrians good warriors?",
                "options": ["Po, ishin shumë të fortë", "Jo, ishin dobët", "Nuk luftonin", "Ishin fëmijë"],
                "correct_answer": "Po, ishin shumë të fortë",
                "explanation_sq": "Ilirët ishin të njohur si luftarë trima dhe të fortë që mbronin tokën e tyre.",
                "explanation_en": "Illyrians were known as brave and strong warriors who defended their land."
            },
            {
                "question_sq": "Ku jetonin Ilirët?",
                "question_en": "Where did the Illyrians live?",
                "options": ["Në Ballkan (Shqipëri, Kosovë, etj.)", "Në Afrikë", "Në Amerikë", "Në Australi"],
                "correct_answer": "Në Ballkan (Shqipëri, Kosovë, etj.)",
                "explanation_sq": "Ilirët jetonin në gadishullin e Ballkanit, ku është Shqipëria, Kosova dhe vendet përreth.",
                "explanation_en": "Illyrians lived in the Balkan Peninsula, where Albania, Kosovo and surrounding countries are."
            },
            {
                "question_sq": "Çfarë gjuhë flisnin Ilirët?",
                "question_en": "What language did the Illyrians speak?",
                "options": ["Gjuhën ilire (e vjetër shqipe)", "Anglisht", "Kinezisht", "Arabisht"],
                "correct_answer": "Gjuhën ilire (e vjetër shqipe)",
                "explanation_sq": "Ilirët flisnin gjuhën ilire, nga e cila buron gjuha shqipe e sotme.",
                "explanation_en": "Illyrians spoke the Illyrian language, from which today's Albanian language originated."
            },
            {
                "question_sq": "A ndërtuan Ilirët qytete?",
                "question_en": "Did the Illyrians build cities?",
                "options": ["Po, qytete dhe kështjella", "Jo, jetonin në shpella", "Jetonin në pemë", "Jetonin nën ujë"],
                "correct_answer": "Po, qytete dhe kështjella",
                "explanation_sq": "Ilirët ndërtuan shumë qytete dhe kështjella për të jetuar dhe për t'u mbrojtur.",
                "explanation_en": "Illyrians built many cities and fortresses to live in and for protection."
            },
            {
                "question_sq": "A ishin Ilirët popull i vjetër?",
                "question_en": "Were the Illyrians an ancient people?",
                "options": ["Po, shumë të vjetër (2000-3000 vjet)", "Jo, të rinj", "Jetuan 100 vjet më parë", "Jetojnë tani"],
                "correct_answer": "Po, shumë të vjetër (2000-3000 vjet)",
                "explanation_sq": "Ilirët jetuan para më shumë se 2000 vjetësh dhe ishin një nga popujt më të vjetër të Europës.",
                "explanation_en": "Illyrians lived more than 2000 years ago and were one of Europe's most ancient peoples."
            }
        ]
    },
    # WORLD HISTORY QUIZZES
    {
        "quiz_id": "history_grade2_world_ancient_civilizations",
        "subject_id": "history",
        "title_sq": "Civilizime të Lashta Botërore",
        "title_en": "Ancient World Civilizations",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "world_history",
        "theme_id": "ancient_civilizations",
        "questions": [
            {
                "question_sq": "Në cilin vend u ndërtuan piramidat e mëdha?",
                "question_en": "In which country were the great pyramids built?",
                "options": ["Egjipt", "Shqipëri", "Kinë", "Itali"],
                "correct_answer": "Egjipt",
                "explanation_sq": "Piramidat e Egjiptit janë ndërtuar para mijëra vjetësh nga faraonët e lashtë.",
                "explanation_en": "The pyramids of Egypt were built thousands of years ago by ancient pharaohs."
            },
            {
                "question_sq": "Kush ishin faraonët?",
                "question_en": "Who were the pharaohs?",
                "options": ["Mbretërit e Egjiptit të lashtë", "Kafshë", "Lojëra", "Ushqime"],
                "correct_answer": "Mbretërit e Egjiptit të lashtë",
                "explanation_sq": "Faraonët ishin mbretërit që sunduan Egjiptin e lashtë dhe ndërtuan piramida të mëdha.",
                "explanation_en": "Pharaohs were kings who ruled ancient Egypt and built great pyramids."
            },
            {
                "question_sq": "Çfarë ishin gladiatorët?",
                "question_en": "What were gladiators?",
                "options": ["Luftëtarë në Romën e lashtë", "Mësues", "Mjekë", "Artistë"],
                "correct_answer": "Luftëtarë në Romën e lashtë",
                "explanation_sq": "Gladiatorët ishin luftëtarë që luftonin në arena për argëtimin e popullit në Romën e lashtë.",
                "explanation_en": "Gladiators were warriors who fought in arenas for people's entertainment in ancient Rome."
            },
            {
                "question_sq": "Në cilin vend u ndërtua Murit i Madh?",
                "question_en": "In which country was the Great Wall built?",
                "options": ["Kinë", "Greqi", "Indi", "Japoni"],
                "correct_answer": "Kinë",
                "explanation_sq": "Muri i Madh i Kinës është një nga ndërtimet më të mëdha në botë, i ndërtuar për mbrojtje.",
                "explanation_en": "The Great Wall of China is one of the largest structures in the world, built for protection."
            },
            {
                "question_sq": "Kush ishin vikingët?",
                "question_en": "Who were the Vikings?",
                "options": ["Luftëtarë nga veriu i Europës", "Artistë", "Shkencëtarë", "Mësues"],
                "correct_answer": "Luftëtarë nga veriu i Europës",
                "explanation_sq": "Vikingët ishin luftëtarë dhe detarë të fortë nga vendet skandinave që udhëtuan me anije.",
                "explanation_en": "Vikings were strong warriors and sailors from Scandinavian countries who traveled by ship."
            },
            {
                "question_sq": "Çfarë janë hieroglifet?",
                "question_en": "What are hieroglyphs?",
                "options": ["Shkrim me simbole i egjiptianëve", "Lojëra", "Ushqime", "Kafshë"],
                "correct_answer": "Shkrim me simbole i egjiptianëve",
                "explanation_sq": "Hieroglifet ishin shkrim me simbole dhe fotografi që përdornin egjiptianët e lashtë.",
                "explanation_en": "Hieroglyphs were symbol and picture writing used by ancient Egyptians."
            },
            {
                "question_sq": "Ku u shpik abecedari i parë?",
                "question_en": "Where was the first alphabet invented?",
                "options": ["Në Lindjen e Mesme (Fenikia)", "Në Amerikë", "Në Australi", "Në Antarktikë"],
                "correct_answer": "Në Lindjen e Mesme (Fenikia)",
                "explanation_sq": "Fenikasit në Lindjen e Mesme shpikën një nga alfabetet e para që ndikim të mëdha.",
                "explanation_en": "The Phoenicians in the Middle East invented one of the first alphabets with great influence."
            },
            {
                "question_sq": "Çfarë ishte Koloseu?",
                "question_en": "What was the Colosseum?",
                "options": ["Arenë e madhe në Romë", "Një piramidë", "Një shkollë", "Një shtëpi"],
                "correct_answer": "Arenë e madhe në Romë",
                "explanation_sq": "Koloseu ishte një arenë e madhe në Romën e lashtë ku luftonin gladiatorët.",
                "explanation_en": "The Colosseum was a huge arena in ancient Rome where gladiators fought."
            }
        ]
    },
    {
        "quiz_id": "history_grade2_world_explorers",
        "subject_id": "history",
        "title_sq": "Zbuluesit e Mëdhenj",
        "title_en": "Great Explorers",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "world_history",
        "theme_id": "exploration",
        "questions": [
            {
                "question_sq": "Kush zbuloi Amerikën?",
                "question_en": "Who discovered America?",
                "options": ["Kristofor Kolombo", "Napoleon", "Einstein", "Mozart"],
                "correct_answer": "Kristofor Kolombo",
                "explanation_sq": "Kristofor Kolombo udhëtoi me anije në vitin 1492 dhe zbuloi Amerikën.",
                "explanation_en": "Christopher Columbus sailed by ship in 1492 and discovered America."
            },
            {
                "question_sq": "Me çfarë udhëtonte Kristofor Kolombo?",
                "question_en": "How did Christopher Columbus travel?",
                "options": ["Me anije", "Me avion", "Me makinë", "Me këmbë"],
                "correct_answer": "Me anije",
                "explanation_sq": "Kolombo kishte tre anije: Nina, Pinta dhe Santa Maria, dhe udhëtoi nëpër oqean.",
                "explanation_en": "Columbus had three ships: Nina, Pinta and Santa Maria, and traveled across the ocean."
            },
            {
                "question_sq": "Kush ishte Neil Armstrong?",
                "question_en": "Who was Neil Armstrong?",
                "options": ["Njeriu i parë në Hënë", "Një këngëtar", "Një piktor", "Një shkrimtar"],
                "correct_answer": "Njeriu i parë në Hënë",
                "explanation_sq": "Neil Armstrong ishte astronauti që shkeli i pari në Hënë më 1969.",
                "explanation_en": "Neil Armstrong was the astronaut who first stepped on the Moon in 1969."
            },
            {
                "question_sq": "Çfarë tha Neil Armstrong kur shkeli në Hënë?",
                "question_en": "What did Neil Armstrong say when he stepped on the Moon?",
                "options": ["'Një hap i vogël për njeriun...'", "'Përshëndetje!'", "'Jam i lodhur'", "'Ku jam?'"],
                "correct_answer": "'Një hap i vogël për njeriun...'",
                "explanation_sq": "Armstrong tha: 'Një hap i vogël për njeriun, një kërcim gjigant për njerëzimin.'",
                "explanation_en": "Armstrong said: 'One small step for man, one giant leap for mankind.'"
            },
            {
                "question_sq": "Kush shkoi i pari në hapësirë?",
                "question_en": "Who went to space first?",
                "options": ["Yuri Gagarin (rus)", "Neil Armstrong", "Albert Einstein", "Isaac Newton"],
                "correct_answer": "Yuri Gagarin (rus)",
                "explanation_sq": "Yuri Gagarin, astronaut rus, ishte njeriu i parë që shkoi në hapësirë në vitin 1961.",
                "explanation_en": "Yuri Gagarin, a Russian astronaut, was the first human to go to space in 1961."
            },
            {
                "question_sq": "Çfarë zbuloi Marco Polo?",
                "question_en": "What did Marco Polo discover?",
                "options": ["Rrugët drejt Kinës", "Amerikën", "Australinë", "Antarktikën"],
                "correct_answer": "Rrugët drejt Kinës",
                "explanation_sq": "Marco Polo ishte zbulues italian që udhëtoi në Kinë dhe solli histori të mrekullueshme.",
                "explanation_en": "Marco Polo was an Italian explorer who traveled to China and brought back amazing stories."
            },
            {
                "question_sq": "Kush shpiku aeroplanin?",
                "question_en": "Who invented the airplane?",
                "options": ["Vëllezërit Wright", "Edison", "Einstein", "Newton"],
                "correct_answer": "Vëllezërit Wright",
                "explanation_sq": "Vëllezërit Wright (Orville dhe Wilbur) ndërtuan dhe fluturuan aeroplanin e parë në 1903.",
                "explanation_en": "The Wright Brothers (Orville and Wilbur) built and flew the first airplane in 1903."
            },
            {
                "question_sq": "Pse janë të rëndësishëm zbuluesit?",
                "question_en": "Why are explorers important?",
                "options": ["Zbulojnë vende dhe gjëra të reja", "Hanë shumë", "Flenë gjatë", "Nuk bëjnë gjë"],
                "correct_answer": "Zbulojnë vende dhe gjëra të reja",
                "explanation_sq": "Zbuluesit na ndihmojnë të mësojmë për vende, kultura dhe njohuri të reja për botën.",
                "explanation_en": "Explorers help us learn about new places, cultures and knowledge about the world."
            }
        ]
    },
    {
        "quiz_id": "history_grade2_world_important_people",
        "subject_id": "history",
        "title_sq": "Personalitete të Rëndësishme Botërore",
        "title_en": "Important World Figures",
        "age_group": "6-10",
        "difficulty": "easy",
        "module_id": "world_history",
        "theme_id": "notable_figures",
        "questions": [
            {
                "question_sq": "Kush ishte Albert Einstein?",
                "question_en": "Who was Albert Einstein?",
                "options": ["Shkencëtar i madh", "Piktor", "Këngëtar", "Sportist"],
                "correct_answer": "Shkencëtar i madh",
                "explanation_sq": "Albert Einstein ishte një shkencëtar gjerman që bëri zbulime të mëdha për fizikën.",
                "explanation_en": "Albert Einstein was a German scientist who made great discoveries in physics."
            },
            {
                "question_sq": "Kush ishte Mësuesi Martin Luther King Jr.?",
                "question_en": "Who was Dr. Martin Luther King Jr.?",
                "options": ["Luftoi për barazi dhe drejtësi", "Një shkrimtar", "Një piktor", "Një muzikant"],
                "correct_answer": "Luftoi për barazi dhe drejtësi",
                "explanation_sq": "Martin Luther King Jr. luftoi me paqe për të drejtat e të gjithë njerëzve në Amerikë.",
                "explanation_en": "Martin Luther King Jr. fought peacefully for the rights of all people in America."
            },
            {
                "question_sq": "Kush ishte Leonardo da Vinci?",
                "question_en": "Who was Leonardo da Vinci?",
                "options": ["Artist dhe shpikës", "Mbret", "Ushtarak", "Mësues"],
                "correct_answer": "Artist dhe shpikës",
                "explanation_sq": "Leonardo da Vinci ishte piktor i famshëm (Mona Lisa) dhe shpikës i talentuar italian.",
                "explanation_en": "Leonardo da Vinci was a famous painter (Mona Lisa) and talented Italian inventor."
            },
            {
                "question_sq": "Kush ishte William Shakespeare?",
                "question_en": "Who was William Shakespeare?",
                "options": ["Shkrimtar i madh anglez", "Mbret", "Luftëtar", "Shkencëtar"],
                "correct_answer": "Shkrimtar i madh anglez",
                "explanation_sq": "Shakespeare ishte shkrimtar anglez që shkroi drama dhe poezi të famshme.",
                "explanation_en": "Shakespeare was an English writer who wrote famous plays and poetry."
            },
            {
                "question_sq": "Kush ishte Mozart?",
                "question_en": "Who was Mozart?",
                "options": ["Kompozitor muzike", "Piktor", "Shkencëtar", "Sportist"],
                "correct_answer": "Kompozitor muzike",
                "explanation_sq": "Wolfgang Amadeus Mozart ishte kompozitor austriak që shkroi muzikë të mrekullueshme.",
                "explanation_en": "Wolfgang Amadeus Mozart was an Austrian composer who wrote wonderful music."
            },
            {
                "question_sq": "Kush ishte Marie Curie?",
                "question_en": "Who was Marie Curie?",
                "options": ["Shkencëtare e parë femër me Nobel", "Piktore", "Këngëtare", "Mësuese"],
                "correct_answer": "Shkencëtare e parë femër me Nobel",
                "explanation_sq": "Marie Curie ishte shkencëtare që zbuloi elemente të rëndësishme dhe fitoi Çmimin Nobel.",
                "explanation_en": "Marie Curie was a scientist who discovered important elements and won the Nobel Prize."
            },
            {
                "question_sq": "Kush ishte Thomas Edison?",
                "question_en": "Who was Thomas Edison?",
                "options": ["Shpiku llambën elektrike", "Shpiku makinën", "Shpiku telefonin", "Shpiku kompjuterin"],
                "correct_answer": "Shpiku llambën elektrike",
                "explanation_sq": "Thomas Edison shpiku llambën elektrike dhe shumë gjëra të tjera që përdorim sot.",
                "explanation_en": "Thomas Edison invented the electric light bulb and many other things we use today."
            },
            {
                "question_sq": "Kush ishte Mahatma Gandhi?",
                "question_en": "Who was Mahatma Gandhi?",
                "options": ["Luftoi me paqe për lirinë e Indisë", "Mbret", "Sportist", "Shkencëtar"],
                "correct_answer": "Luftoi me paqe për lirinë e Indisë",
                "explanation_sq": "Gandhi udhëhoqi Indinë drejt pavarësisë duke përdorur metoda paqësore.",
                "explanation_en": "Gandhi led India towards independence using peaceful methods."
            }
        ]
    }
]

# Insert History quizzes
for quiz in history_quizzes:
    db.quizzes.update_one(
        {"quiz_id": quiz["quiz_id"]},
        {"$set": quiz},
        upsert=True
    )
    print(f"   ✅ Created: {quiz['title_sq']} ({len(quiz['questions'])} questions)")

print(f"\n✅ Created {len(history_quizzes)} History quizzes!")
print("="*70)
print("🎉 ALL CONTENT CREATION COMPLETE!")
