"""
Albanian Language Quizzes for Grade 4 - Based on Albanian Curriculum
Gjuha Shqipe - Gramatikë, Lexim, Shkrim
Total: 15 kuize, 150 pyetje
"""

ALBANIAN_GRADE4_QUIZZES = [
    # NJËSIA 1: Gramatikë - Emri
    {
        "quiz_id": "alb_4_u1_q1",
        "module_id": "grammar",
        "theme_id": "noun",
        "title_sq": "Emri - Bazat",
        "title_en": "Noun - Basics",
        "difficulty": "easy",
        "questions": [
            {
                "question_sq": "Çfarë është emri?",
                "question_en": "What is a noun?",
                "options": [
                    "Fjalë që tregon gjëra, vende, kafshë, njerëz",
                    "Fjalë që tregon veprim",
                    "Fjalë që lidh fjali",
                    "Fjalë që përshkruan"
                ],
                "correct_answer": 0,
                "explanation_sq": "Emri është pjesë e ligjëratës që tregon gjëra, vende, kafshë, njerëz. Shembull: libër, Tiranë, qen, Ardi.",
                "explanation_en": "A noun is a part of speech that shows things, places, animals, people. Example: book, Tirana, dog, Ardi."
            },
            {
                "question_sq": "Cili është emër në fjal: 'Mësuesi shpjegon mësimin'?",
                "question_en": "Which is a noun in: 'The teacher explains the lesson'?",
                "options": ["Mësuesi dhe mësimin", "Shpjegon", "I", "Në"],
                "correct_answer": 0,
                "explanation_sq": "'Mësuesi' dhe 'mësimin' janë emra sepse tregojnë person dhe gjë.",
                "explanation_en": "'Teacher' and 'lesson' are nouns because they show person and thing."
            },
            {
                "question_sq": "Sa gjini ka emri në shqip?",
                "question_en": "How many genders does noun have in Albanian?",
                "options": ["Dy: mashkullor dhe femëror", "Një", "Tri", "Katër"],
                "correct_answer": 0,
                "explanation_sq": "Emri në shqip ka dy gjini: mashkullor (djali, mali) dhe femëror (vajza, toka).",
                "explanation_en": "Albanian noun has two genders: masculine (boy, mountain) and feminine (girl, land)."
            },
            {
                "question_sq": "Cili emër është mashkullor?",
                "question_en": "Which noun is masculine?",
                "options": ["Libri", "Lula", "Tavolina", "Vajza"],
                "correct_answer": 0,
                "explanation_sq": "Libri është emër mashkullor. Emrat mashkullor përfundojnë shpesh me -i, -u, bashkëtingëllore.",
                "explanation_en": "Book is a masculine noun. Masculine nouns often end with -i, -u, consonants."
            },
            {
                "question_sq": "Cili emër është femëror?",
                "question_en": "Which noun is feminine?",
                "options": ["Shoqja", "Deti", "Malli", "Shoku"],
                "correct_answer": 0,
                "explanation_sq": "Shoqja është emër femëror. Emrat femëror përfundojnë shpesh me -a, -e.",
                "explanation_en": "Friend (female) is a feminine noun. Feminine nouns often end with -a, -e."
            },
            {
                "question_sq": "Si është shumësi i fjalës 'libër'?",
                "question_en": "What is the plural of 'book'?",
                "options": ["Libra", "Librët", "Libër", "Libro"],
                "correct_answer": 0,
                "explanation_sq": "Shumësi i 'libër' është 'libra'. Emrat në shumës ndryshojnë formë.",
                "explanation_en": "Plural of 'book' is 'books'. Nouns in plural change form."
            },
            {
                "question_sq": "Si është njëjësi i fjalës 'fëmijë'?",
                "question_en": "What is the singular of 'children'?",
                "options": ["Fëmijë", "Fëmija", "Fëmijët", "Fëmijësh"],
                "correct_answer": 0,
                "explanation_sq": "Njëjësi i 'fëmijë' është 'fëmijë' (e njëjtë formë). Disa emra nuk ndryshojnë në njëjës.",
                "explanation_en": "Singular of 'children' is 'child' (same form). Some nouns don't change in singular."
            },
            {
                "question_sq": "Çfarë është rasa emërore?",
                "question_en": "What is nominative case?",
                "options": [
                    "Rasa që përgjigjet: Kush? Çfarë?",
                    "Rasa që përgjigjet: Kujt?",
                    "Rasa që përgjigjet: Kë? Çfarë?",
                    "Rasa që përgjigjet: Prej kujt?"
                ],
                "correct_answer": 0,
                "explanation_sq": "Rasa emërore përgjigjet pyetjeve: Kush? Çfarë? Shembull: Djali lexon.",
                "explanation_en": "Nominative case answers: Who? What? Example: The boy reads."
            },
            {
                "question_sq": "Në cilin rasë është emri: 'Libri i Artit'?",
                "question_en": "In which case is the noun: 'Arti's book'?",
                "options": ["Gjinore (i kujt?)", "Emërore", "Dhanore", "Kallëzore"],
                "correct_answer": 0,
                "explanation_sq": "'I Artit' është në rasën gjinore sepse përgjigjet: i kujt? = i Artit.",
                "explanation_en": "'Arti's' is in genitive case because it answers: whose? = Arti's."
            },
            {
                "question_sq": "Cili është shumësi i fjalës 'zog'?",
                "question_en": "What is the plural of 'bird'?",
                "options": ["Zogj", "Zoga", "Zogu", "Zogët"],
                "correct_answer": 0,
                "explanation_sq": "Shumësi i 'zog' është 'zogj'. Disa emra formojnë shumës me mbaresa të veçanta.",
                "explanation_en": "Plural of 'bird' is 'birds'. Some nouns form plural with special endings."
            }
        ]
    },
    # NJËSIA 2: Gramatikë - Mbiemri
    {
        "quiz_id": "alb_4_u2_q1",
        "module_id": "grammar",
        "theme_id": "adjective",
        "title_sq": "Mbiemri - Cilësitë",
        "title_en": "Adjective - Qualities",
        "difficulty": "easy",
        "questions": [
            {
                "question_sq": "Çfarë është mbiemri?",
                "question_en": "What is an adjective?",
                "options": [
                    "Fjalë që tregon cilësinë e emrit",
                    "Fjalë që tregon veprim",
                    "Fjalë që lidh fjali",
                    "Fjalë që numëron"
                ],
                "correct_answer": 0,
                "explanation_sq": "Mbiemri është fjalë që tregon cilësinë, veçorinë e emrit. Shembull: i bukur, e zezë, i vogël.",
                "explanation_en": "Adjective is a word that shows quality, feature of noun. Example: beautiful, black, small."
            },
            {
                "question_sq": "Cili është mbiemër në fjalinë: 'Luli i kuq është i bukur'?",
                "question_en": "Which is adjective in: 'The red flower is beautiful'?",
                "options": ["I kuq dhe i bukur", "Luli", "Është", "Në"],
                "correct_answer": 0,
                "explanation_sq": "'I kuq' dhe 'i bukur' janë mbiemra sepse tregojnë cilësi të lulit.",
                "explanation_en": "'Red' and 'beautiful' are adjectives because they show qualities of flower."
            },
            {
                "question_sq": "Si pajtohet mbiemri me emrin?",
                "question_en": "How does adjective agree with noun?",
                "options": [
                    "Në gjini dhe numër",
                    "Vetëm në gjini",
                    "Vetëm në numër",
                    "Nuk pajtohet"
                ],
                "correct_answer": 0,
                "explanation_sq": "Mbiemri pajtohet me emrin në gjini dhe numër. Shembull: djali i mirë, vajza e mirë, djemtë e mirë.",
                "explanation_en": "Adjective agrees with noun in gender and number. Example: good boy, good girl, good boys."
            },
            {
                "question_sq": "Cila është forma e saktë: 'Vajza i mirë' apo 'Vajza e mirë'?",
                "question_en": "Which is correct: 'Girl good (masc.)' or 'Girl good (fem.)'?",
                "options": ["Vajza e mirë", "Vajza i mirë", "Të dyja", "Asnjëra"],
                "correct_answer": 0,
                "explanation_sq": "'Vajza e mirë' është e saktë sepse mbiemri duhet të jetë femëror si emri 'vajza'.",
                "explanation_en": "'Good girl (fem.)' is correct because adjective must be feminine like noun 'girl'."
            },
            {
                "question_sq": "Sa shkallë ka mbiemri?",
                "question_en": "How many degrees does adjective have?",
                "options": ["Tri: e para, e dytë, e tretë", "Dy", "Një", "Katër"],
                "correct_answer": 0,
                "explanation_sq": "Mbiemri ka tri shkallë: e para (i mirë), e dytë (më i mirë), e tretë (më i miri).",
                "explanation_en": "Adjective has three degrees: positive (good), comparative (better), superlative (best)."
            },
            {
                "question_sq": "Çfarë është shkalla e dytë e mbiemrit 'i madh'?",
                "question_en": "What is comparative degree of 'big'?",
                "options": ["Më i madh", "I madh", "Më i madhi", "I madhërishëm"],
                "correct_answer": 0,
                "explanation_sq": "Shkalla e dytë e 'i madh' është 'më i madh'. Formohet me 'më + mbiemër'.",
                "explanation_en": "Comparative of 'big' is 'bigger'. Formed with 'më + adjective'."
            },
            {
                "question_sq": "Çfarë është shkalla e tretë e mbiemrit 'i bukur'?",
                "question_en": "What is superlative degree of 'beautiful'?",
                "options": ["Më i bukuri", "I bukur", "Më i bukur", "Bukurosh"],
                "correct_answer": 0,
                "explanation_sq": "Shkalla e tretë e 'i bukur' është 'më i bukuri'. Tregon shkallën më të lartë.",
                "explanation_en": "Superlative of 'beautiful' is 'most beautiful'. Shows highest degree."
            },
            {
                "question_sq": "Plotëso: Mali është i lartë, kodra është ___ e lartë, dhe Everesti është ___ i larti.",
                "question_en": "Complete: Mountain is high, hill is ___ high, and Everest is ___ highest.",
                "options": ["më / më", "shumë / më", "pak / më", "më / shumë"],
                "correct_answer": 0,
                "explanation_sq": "Përdorim: i lartë (e para), më e lartë (e dytë), më i larti (e tretë).",
                "explanation_en": "We use: high (positive), higher (comparative), highest (superlative)."
            },
            {
                "question_sq": "Cili është mbiemri më i madh: 'i mirë', 'më i mirë', 'më i miri'?",
                "question_en": "Which is the biggest adjective: 'good', 'better', 'best'?",
                "options": ["Më i miri", "I mirë", "Më i mirë", "Të gjithë njëlloj"],
                "correct_answer": 0,
                "explanation_sq": "'Më i miri' është shkalla e tretë, më e larta e mbiemrit.",
                "explanation_en": "'Best' is superlative degree, highest form of adjective."
            },
            {
                "question_sq": "Si thuhet në shkallën e dytë: 'Deti është i thellë'?",
                "question_en": "How to say in comparative: 'Sea is deep'?",
                "options": ["Deti është më i thellë", "Deti është i thellë", "Deti është më i thelli", "Deti është thellësi"],
                "correct_answer": 0,
                "explanation_sq": "Në shkallën e dytë themi: 'më i thellë'. Shtojmë 'më' para mbiemrit.",
                "explanation_en": "In comparative we say: 'deeper'. We add 'më' before adjective."
            }
        ]
    },
    # NJËSIA 3: Gramatikë - Folja
    {
        "quiz_id": "alb_4_u3_q1",
        "module_id": "grammar",
        "theme_id": "verb",
        "title_sq": "Folja - Kohët e Foljes",
        "title_en": "Verb - Verb Tenses",
        "difficulty": "medium",
        "questions": [
            {
                "question_sq": "Çfarë është folja?",
                "question_en": "What is a verb?",
                "options": [
                    "Fjalë që tregon veprim ose gjendje",
                    "Fjalë që tregon cilësi",
                    "Fjalë që tregon gjë",
                    "Fjalë që lidh"
                ],
                "correct_answer": 0,
                "explanation_sq": "Folja është fjalë që tregon veprim (vrapoj, lexoj) ose gjendje (jam, bie).",
                "explanation_en": "Verb is a word that shows action (run, read) or state (am, fall)."
            },
            {
                "question_sq": "Cila është folja në fjalinë: 'Djali lexon librin'?",
                "question_en": "Which is the verb in: 'The boy reads the book'?",
                "options": ["Lexon", "Djali", "Librin", "Në"],
                "correct_answer": 0,
                "explanation_sq": "'Lexon' është folja sepse tregon veprimin që bën djali.",
                "explanation_en": "'Reads' is the verb because it shows action boy does."
            },
            {
                "question_sq": "Sa kohë ka folja?",
                "question_en": "How many tenses does verb have?",
                "options": ["Tre kryesore: e tashme, e shkuar, e ardhme", "Dy", "Një", "Pesë"],
                "correct_answer": 0,
                "explanation_sq": "Folja ka tri kohë kryesore: e tashme (lexoj), e shkuar (lexova), e ardhme (do të lexoj).",
                "explanation_en": "Verb has three main tenses: present (read), past (read), future (will read)."
            },
            {
                "question_sq": "Në cilën kohë është folja: 'Unë lexoj librin'?",
                "question_en": "In which tense is: 'I read the book'?",
                "options": ["E tashme", "E shkuar", "E ardhme", "Nuk dihet"],
                "correct_answer": 0,
                "explanation_sq": "'Lexoj' është kohë e tashme sepse tregon diçka që ndodh tani.",
                "explanation_en": "'Read' is present tense because it shows something happening now."
            },
            {
                "question_sq": "Si thuhet në të shkuarën: 'Unë ha bukë'?",
                "question_en": "How to say in past: 'I eat bread'?",
                "options": ["Unë hëngra bukë", "Unë ha bukë", "Unë do të ha bukë", "Unë jam duke ngrënë"],
                "correct_answer": 0,
                "explanation_sq": "Koha e shkuar e 'ha' është 'hëngra'. Tregon diçka që ndodhi më parë.",
                "explanation_en": "Past tense of 'eat' is 'ate'. Shows something happened before."
            },
            {
                "question_sq": "Si thuhet në të ardhmen: 'Ai shkruan letër'?",
                "question_en": "How to say in future: 'He writes letter'?",
                "options": ["Ai do të shkruajë letër", "Ai shkruan letër", "Ai shkroi letër", "Ai ka shkruar"],
                "correct_answer": 0,
                "explanation_sq": "Koha e ardhme formohet me 'do të + folje'. Tregon diçka që do të ndodhë.",
                "explanation_en": "Future tense is formed with 'do të + verb'. Shows something will happen."
            },
            {
                "question_sq": "Cila është forma e saktë e së shkuarës: 'shkroj'?",
                "question_en": "Which is correct past form of 'write'?",
                "options": ["Shkrova", "Shkruaj", "Shkruajta", "Shkruante"],
                "correct_answer": 0,
                "explanation_sq": "'Shkrova' është forma e saktë e së shkuarës për foljën 'shkruaj'.",
                "explanation_en": "'Wrote' is correct past form of verb 'write'."
            },
            {
                "question_sq": "Plotëso me kohën e duhur: 'Dje unë ___ në shkollë, sot ___ në shtëpi, nesër ___ te gjyshi.'",
                "question_en": "Complete with right tense: 'Yesterday I ___ at school, today ___ at home, tomorrow ___ at grandpa's.'",
                "options": ["Isha / jam / do të jem", "Jam / jam / jam", "Do të jem / isha / jam", "Isha / do të jem / jam"],
                "correct_answer": 0,
                "explanation_sq": "Dje = e shkuar (isha), sot = e tashme (jam), nesër = e ardhme (do të jem).",
                "explanation_en": "Yesterday = past (was), today = present (am), tomorrow = future (will be)."
            },
            {
                "question_sq": "Çfarë është dëftorja?",
                "question_en": "What is indicative mood?",
                "options": [
                    "Mënyra që tregon fakte, gjendja reale",
                    "Mënyra që urdhëron",
                    "Mënyra që dëshiron",
                    "Mënyra që habit"
                ],
                "correct_answer": 0,
                "explanation_sq": "Dëftorja është forma që tregon fakte dhe ngjarje reale. Shembull: Djali lexon.",
                "explanation_en": "Indicative is the form showing facts and real events. Example: Boy reads."
            },
            {
                "question_sq": "Në cilën mënyrë është folja: 'Lexo librin!'?",
                "question_en": "In which mood is verb: 'Read the book!'?",
                "options": ["Dëftore urdhërore", "Dëftore", "Lidhore", "Habitore"],
                "correct_answer": 0,
                "explanation_sq": "'Lexo!' është urdhër, prandaj është dëftore urdhërore.",
                "explanation_en": "'Read!' is command, therefore it's imperative mood."
            }
        ]
    },
    # NJËSIA 4: Lexim dhe Kuptim
    {
        "quiz_id": "alb_4_u4_q1",
        "module_id": "reading",
        "theme_id": "comprehension",
        "title_sq": "Kuptimi i Tekstit",
        "title_en": "Text Comprehension",
        "difficulty": "medium",
        "questions": [
            {
                "question_sq": "Teksti: 'Mira shkoi në pyll me gjyshin. Ata mblodhën kërpudha dhe fruta. Gjyshi i tregoi Mirës emrat e pemëve.' - Ku shkoi Mira?",
                "question_en": "Text: 'Mira went to forest with grandpa. They collected mushrooms and fruits. Grandpa showed Mira tree names.' - Where did Mira go?",
                "options": ["Në pyll", "Në shkollë", "Në park", "Në mal"],
                "correct_answer": 0,
                "explanation_sq": "Nga teksti: 'Mira shkoi në pyll me gjyshin', kuptojmë që ajo shkoi në pyll.",
                "explanation_en": "From text: 'Mira went to forest with grandpa', we understand she went to forest."
            },
            {
                "question_sq": "Sipas tekstit, çfarë mblodhi Mira?",
                "question_en": "According to text, what did Mira collect?",
                "options": ["Kërpudha dhe fruta", "Lule", "Gurë", "Gjethe"],
                "correct_answer": 0,
                "explanation_sq": "Teksti thotë qartë: 'Ata mblodhën kërpudha dhe fruta'.",
                "explanation_en": "Text clearly says: 'They collected mushrooms and fruits'."
            },
            {
                "question_sq": "Kush i tregoi Mirës emrat e pemëve?",
                "question_en": "Who showed Mira the tree names?",
                "options": ["Gjyshi", "Babai", "Mësuesi", "Motra"],
                "correct_answer": 0,
                "explanation_sq": "Teksti thotë: 'Gjyshi i tregoi Mirës emrat e pemëve'.",
                "explanation_en": "Text says: 'Grandpa showed Mira tree names'."
            },
            {
                "question_sq": "Çfarë mëson nga ky tekst?",
                "question_en": "What do you learn from this text?",
                "options": [
                    "Se pylli ka shumë gjëra interesante për të mësuar",
                    "Se pylli është i rrezikshëm",
                    "Se nuk duhet të shkosh në pyll",
                    "Se asgjë"
                ],
                "correct_answer": 0,
                "explanation_sq": "Teksti tregon që në pyll mësojmë gjëra të reja si emrat e pemëve dhe mblidhim fruta.",
                "explanation_en": "Text shows that in forest we learn new things like tree names and collect fruits."
            },
            {
                "question_sq": "Teksti: 'Dielli ngrohte tokën. Lulja hapi petalët. Bletët fluturuan përreth saj. Ajo u bë e lumtur.' - Kush u bë e lumtur?",
                "question_en": "Text: 'Sun warmed earth. Flower opened petals. Bees flew around it. It became happy.' - Who became happy?",
                "options": ["Lulja", "Dielli", "Bletët", "Toka"],
                "correct_answer": 0,
                "explanation_sq": "Fjalia 'Ajo u bë e lumtur' tregon për luljen.",
                "explanation_en": "Sentence 'It became happy' refers to flower."
            },
            {
                "question_sq": "Çfarë bënë bletët?",
                "question_en": "What did bees do?",
                "options": ["Fluturuan përreth lules", "Hëngrën petalë", "Flenë", "Ndërtuan shtëpi"],
                "correct_answer": 0,
                "explanation_sq": "Teksti thotë: 'Bletët fluturuan përreth saj' (lules).",
                "explanation_en": "Text says: 'Bees flew around it' (flower)."
            },
            {
                "question_sq": "Çfarë bëri dielli?",
                "question_en": "What did sun do?",
                "options": ["Ngrohte tokën", "Fshihej", "Binte", "Çohej"],
                "correct_answer": 0,
                "explanation_sq": "Teksti fillon me: 'Dielli ngrohte tokën'.",
                "explanation_en": "Text begins with: 'Sun warmed earth'."
            },
            {
                "question_sq": "Teksti: 'Lumi rrjedhte ngadalë. Peshqit notuan në ujë të kthjellët. Fëmijët luajtën në breg.' - Ku luajtën fëmijët?",
                "question_en": "Text: 'River flowed slowly. Fish swam in clear water. Children played on shore.' - Where did children play?",
                "options": ["Në breg", "Në ujë", "Në pyll", "Në shkollë"],
                "correct_answer": 0,
                "explanation_sq": "Teksti thotë qartë: 'Fëmijët luajtën në breg'.",
                "explanation_en": "Text clearly says: 'Children played on shore'."
            },
            {
                "question_sq": "Si ishte uji i lumit?",
                "question_en": "How was river water?",
                "options": ["I kthjellët", "I turbullt", "I zi", "I kuq"],
                "correct_answer": 0,
                "explanation_sq": "Teksti thotë: 'Peshqit notuan në ujë të kthjellët'.",
                "explanation_en": "Text says: 'Fish swam in clear water'."
            },
            {
                "question_sq": "Si rrjedhte lumi?",
                "question_en": "How did river flow?",
                "options": ["Ngadalë", "Shpejt", "Nuk rrjedhte", "Me valë"],
                "correct_answer": 0,
                "explanation_sq": "Fjalia e parë thotë: 'Lumi rrjedhte ngadalë'.",
                "explanation_en": "First sentence says: 'River flowed slowly'."
            }
        ]
    },
    # NJËSIA 5: Fjalor - Sinonime dhe Antonime
    {
        "quiz_id": "alb_4_u5_q1",
        "module_id": "vocabulary",
        "theme_id": "synonyms_antonyms",
        "title_sq": "Sinonime dhe Antonime",
        "title_en": "Synonyms and Antonyms",
        "difficulty": "easy",
        "questions": [
            {
                "question_sq": "Çfarë janë sinonime?",
                "question_en": "What are synonyms?",
                "options": [
                    "Fjalë me kuptim të ngjashëm",
                    "Fjalë me kuptim të kundërt",
                    "Fjalë që rimojnë",
                    "Fjalë të huaja"
                ],
                "correct_answer": 0,
                "explanation_sq": "Sinonimet janë fjalë që kanë kuptim të ngjashëm ose të njëjtë. Shembull: i madh = i gjërë.",
                "explanation_en": "Synonyms are words with similar or same meaning. Example: big = large."
            },
            {
                "question_sq": "Çfarë janë antonime?",
                "question_en": "What are antonyms?",
                "options": [
                    "Fjalë me kuptim të kundërt",
                    "Fjalë me kuptim të njëjtë",
                    "Fjalë që rimojnë",
                    "Fjalë të huaja"
                ],
                "correct_answer": 0,
                "explanation_sq": "Antonimet janë fjalë që kanë kuptim të kundërt. Shembull: i madh ↔ i vogël.",
                "explanation_en": "Antonyms are words with opposite meaning. Example: big ↔ small."
            },
            {
                "question_sq": "Cila fjalë është sinonim i 'i lumtur'?",
                "question_en": "Which word is synonym of 'happy'?",
                "options": ["I gëzuar", "I trishtuar", "I lodhur", "I uritur"],
                "correct_answer": 0,
                "explanation_sq": "'I gëzuar' dhe 'i lumtur' kanë kuptim të ngjashëm.",
                "explanation_en": "'Joyful' and 'happy' have similar meaning."
            },
            {
                "question_sq": "Cila fjalë është antonim i 'i madh'?",
                "question_en": "Which word is antonym of 'big'?",
                "options": ["I vogël", "I gjërë", "I lartë", "I fortë"],
                "correct_answer": 0,
                "explanation_sq": "'I madh' dhe 'i vogël' janë antonime (të kundërta).",
                "explanation_en": "'Big' and 'small' are antonyms (opposites)."
            },
            {
                "question_sq": "Gjej sinonimin: 'shtëpi'",
                "question_en": "Find synonym: 'house'",
                "options": ["Banesë", "Shkollë", "Park", "Rrugë"],
                "correct_answer": 0,
                "explanation_sq": "'Shtëpi' dhe 'banesë' janë sinonime.",
                "explanation_en": "'House' and 'residence' are synonyms."
            },
            {
                "question_sq": "Gjej antonimin: 'i nxehtë'",
                "question_en": "Find antonym: 'hot'",
                "options": ["I ftohtë", "I ngrohtë", "I valshëm", "I thatë"],
                "correct_answer": 0,
                "explanation_sq": "'I nxehtë' dhe 'i ftohtë' janë antonime.",
                "explanation_en": "'Hot' and 'cold' are antonyms."
            },
            {
                "question_sq": "Cila fjalë është sinonim i 'i bukur'?",
                "question_en": "Which word is synonym of 'beautiful'?",
                "options": ["I hijshëm", "I shëmtuar", "I vjetër", "I ri"],
                "correct_answer": 0,
                "explanation_sq": "'I bukur' dhe 'i hijshëm' janë sinonime.",
                "explanation_en": "'Beautiful' and 'pretty' are synonyms."
            },
            {
                "question_sq": "Gjej antonimin: 'ditë'",
                "question_en": "Find antonym: 'day'",
                "options": ["Natë", "Mëngjes", "Pasdite", "Javë"],
                "correct_answer": 0,
                "explanation_sq": "'Ditë' dhe 'natë' janë antonime.",
                "explanation_en": "'Day' and 'night' are antonyms."
            },
            {
                "question_sq": "Cila fjalë është sinonim i 'i shpejtë'?",
                "question_en": "Which word is synonym of 'fast'?",
                "options": ["I rreptë", "I ngadaltë", "I lodhur", "I fortë"],
                "correct_answer": 0,
                "explanation_sq": "'I shpejtë' dhe 'i rreptë' (në kuptimin e shpejtësisë) janë sinonime.",
                "explanation_en": "'Fast' and 'rapid' are synonyms."
            },
            {
                "question_sq": "Gjej antonimin: 'i ri (moshë)'",
                "question_en": "Find antonym: 'young'",
                "options": ["I vjetër", "I ri (i pastër)", "I vogël", "I madh"],
                "correct_answer": 0,
                "explanation_sq": "'I ri' dhe 'i vjetër' (në kuptimin e moshës) janë antonime.",
                "explanation_en": "'Young' and 'old' (in age meaning) are antonyms."
            }
        ]
    }
]
