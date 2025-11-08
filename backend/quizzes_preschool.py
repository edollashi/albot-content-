"""
Quizzes for Preschool (Ages 3-5) - Albanian Curriculum
Simple, fun quizzes appropriate for young children
"""

PRESCHOOL_QUIZZES = [
    # Math - Numbers 1-10
    {
        "quiz_id": "preschool_math_1",
        "module_id": "numbers",
        "theme_id": "counting",
        "title_sq": "Numërojmë 1-10",
        "title_en": "Counting 1-10",
        "difficulty": "easy",
        "grade": "preschool",
        "age_group": "3-5",
        "questions": [
            {
                "question_sq": "Sa mollë sheh në figurë? 🍎🍎🍎",
                "question_en": "How many apples do you see? 🍎🍎🍎",
                "options": ["2", "3", "4", "5"],
                "correct_answer": 1,
                "explanation_sq": "Ka 3 mollë! Shkëlqyer! 🎉",
                "explanation_en": "There are 3 apples! Excellent! 🎉"
            },
            {
                "question_sq": "Sa yje sheh? ⭐⭐⭐⭐⭐",
                "question_en": "How many stars do you see? ⭐⭐⭐⭐⭐",
                "options": ["3", "4", "5", "6"],
                "correct_answer": 2,
                "explanation_sq": "Ka 5 yje! Shumë mirë! ⭐",
                "explanation_en": "There are 5 stars! Very good! ⭐"
            },
            {
                "question_sq": "Sa lule janë këtu? 🌸🌸",
                "question_en": "How many flowers are here? 🌸🌸",
                "options": ["1", "2", "3", "4"],
                "correct_answer": 1,
                "explanation_sq": "Janë 2 lule! Bravo! 🌸",
                "explanation_en": "There are 2 flowers! Bravo! 🌸"
            },
            {
                "question_sq": "Cili numër vjen pas 3-shit?",
                "question_en": "What number comes after 3?",
                "options": ["2", "4", "5", "6"],
                "correct_answer": 1,
                "explanation_sq": "Pas 3-shit vjen 4! Perfect! 👏",
                "explanation_en": "After 3 comes 4! Perfect! 👏"
            },
            {
                "question_sq": "Sa gishta ka një dorë? ✋",
                "question_en": "How many fingers does one hand have? ✋",
                "options": ["3", "4", "5", "6"],
                "correct_answer": 2,
                "explanation_sq": "Një dorë ka 5 gishta! Shkëlqyer! ✋",
                "explanation_en": "One hand has 5 fingers! Excellent! ✋"
            }
        ]
    },
    
    # Colors
    {
        "quiz_id": "preschool_colors_1",
        "module_id": "colors",
        "theme_id": "basic_colors",
        "title_sq": "Ngjyrat Bazë",
        "title_en": "Basic Colors",
        "difficulty": "easy",
        "grade": "preschool",
        "age_group": "3-5",
        "questions": [
            {
                "question_sq": "Ç'ngjyrë është molla? 🍎",
                "question_en": "What color is the apple? 🍎",
                "options": ["Blu", "E kuqe", "E verdhë", "Jeshile"],
                "correct_answer": 1,
                "explanation_sq": "Molla është e kuqe! Shumë mirë! 🍎",
                "explanation_en": "The apple is red! Very good! 🍎"
            },
            {
                "question_sq": "Ç'ngjyrë është qielli? ☀️",
                "question_en": "What color is the sky? ☀️",
                "options": ["Blu", "E kuqe", "Jeshile", "E zezë"],
                "correct_answer": 0,
                "explanation_sq": "Qielli është blu! Bravo! ☁️",
                "explanation_en": "The sky is blue! Bravo! ☁️"
            },
            {
                "question_sq": "Ç'ngjyrë është bananja? 🍌",
                "question_en": "What color is the banana? 🍌",
                "options": ["E kuqe", "Jeshile", "E verdhë", "Blu"],
                "correct_answer": 2,
                "explanation_sq": "Bananja është e verdhë! Perfekt! 🍌",
                "explanation_en": "The banana is yellow! Perfect! 🍌"
            },
            {
                "question_sq": "Ç'ngjyrë është bari? 🌱",
                "question_en": "What color is the grass? 🌱",
                "options": ["E kuqe", "Jeshile", "E verdhë", "Blu"],
                "correct_answer": 1,
                "explanation_sq": "Bari është jeshil! Shkëlqyer! 🌿",
                "explanation_en": "The grass is green! Excellent! 🌿"
            },
            {
                "question_sq": "Ç'ngjyrë është dielli? ☀️",
                "question_en": "What color is the sun? ☀️",
                "options": ["E zezë", "E verdhë", "Jeshile", "Blu"],
                "correct_answer": 1,
                "explanation_sq": "Dielli është i verdhë! Shumë mirë! ☀️",
                "explanation_en": "The sun is yellow! Very good! ☀️"
            }
        ]
    },
    
    # Shapes
    {
        "quiz_id": "preschool_shapes_1",
        "module_id": "shapes",
        "theme_id": "basic_shapes",
        "title_sq": "Figurat Gjeometrike",
        "title_en": "Geometric Shapes",
        "difficulty": "easy",
        "grade": "preschool",
        "age_group": "3-5",
        "questions": [
            {
                "question_sq": "Sa anë ka një trekëndësh? 🔺",
                "question_en": "How many sides does a triangle have? 🔺",
                "options": ["2", "3", "4", "5"],
                "correct_answer": 1,
                "explanation_sq": "Trekëndëshi ka 3 anë! Bravo! 🔺",
                "explanation_en": "A triangle has 3 sides! Bravo! 🔺"
            },
            {
                "question_sq": "Cila figurë është rreth? ⭕",
                "question_en": "Which shape is a circle? ⭕",
                "options": ["⭕", "⬜", "🔺", "⭐"],
                "correct_answer": 0,
                "explanation_sq": "Kjo është rreth! Shkëlqyer! ⭕",
                "explanation_en": "This is a circle! Excellent! ⭕"
            },
            {
                "question_sq": "Sa anë ka një katror? ⬜",
                "question_en": "How many sides does a square have? ⬜",
                "options": ["2", "3", "4", "5"],
                "correct_answer": 2,
                "explanation_sq": "Katrori ka 4 anë! Perfect! ⬜",
                "explanation_en": "A square has 4 sides! Perfect! ⬜"
            },
            {
                "question_sq": "Cila figurë ka pikë në krye? ⭐",
                "question_en": "Which shape has points? ⭐",
                "options": ["Rreth", "Katror", "Yll", "Zemër"],
                "correct_answer": 2,
                "explanation_sq": "Ylli ka pikë! Shumë mirë! ⭐",
                "explanation_en": "The star has points! Very good! ⭐"
            },
            {
                "question_sq": "Cila figurë shërbyen si rrotë? 🚗",
                "question_en": "Which shape looks like a wheel? 🚗",
                "options": ["Trekëndësh", "Rreth", "Katror", "Yll"],
                "correct_answer": 1,
                "explanation_sq": "Rrathi është si rrotë! Bravo! 🚗",
                "explanation_en": "The circle is like a wheel! Bravo! 🚗"
            }
        ]
    },
    
    # Animals
    {
        "quiz_id": "preschool_animals_1",
        "module_id": "animals",
        "theme_id": "basic_animals",
        "title_sq": "Kafshët",
        "title_en": "Animals",
        "difficulty": "easy",
        "grade": "preschool",
        "age_group": "3-5",
        "questions": [
            {
                "question_sq": "Çfarë thotë macja? 🐱",
                "question_en": "What does the cat say? 🐱",
                "options": ["Ham-ham", "Miau-miau", "Mu-mu", "Hup-hup"],
                "correct_answer": 1,
                "explanation_sq": "Macja thotë Miau-miau! 🐱",
                "explanation_en": "The cat says Meow! 🐱"
            },
            {
                "question_sq": "Çfarë thotë qeni? 🐶",
                "question_en": "What does the dog say? 🐶",
                "options": ["Miau-miau", "Ham-ham", "Mu-mu", "Kua-kua"],
                "correct_answer": 1,
                "explanation_sq": "Qeni thotë Ham-ham! 🐶",
                "explanation_en": "The dog says Woof-woof! 🐶"
            },
            {
                "question_sq": "Cila kafshë jep qumësht? 🥛",
                "question_en": "Which animal gives milk? 🥛",
                "options": ["Macja", "Qeni", "Lopë", "Pula"],
                "correct_answer": 2,
                "explanation_sq": "Lopë jep qumësht! Shumë mirë! 🐄",
                "explanation_en": "The cow gives milk! Very good! 🐄"
            },
            {
                "question_sq": "Cila kafshë fluturon? 🦅",
                "question_en": "Which animal flies? 🦅",
                "options": ["Qeni", "Macja", "Zog", "Kalë"],
                "correct_answer": 2,
                "explanation_sq": "Zog fluturon! Bravo! 🦅",
                "explanation_en": "Birds fly! Bravo! 🦅"
            },
            {
                "question_sq": "Cila kafshë jeton në ujë? 🐟",
                "question_en": "Which animal lives in water? 🐟",
                "options": ["Macja", "Peshk", "Qeni", "Miu"],
                "correct_answer": 1,
                "explanation_sq": "Peshku jeton në ujë! Perfect! 🐟",
                "explanation_en": "Fish live in water! Perfect! 🐟"
            }
        ]
    },
    
    # Body Parts
    {
        "quiz_id": "preschool_body_1",
        "module_id": "body",
        "theme_id": "body_parts",
        "title_sq": "Pjesët e Trupit",
        "title_en": "Body Parts",
        "difficulty": "easy",
        "grade": "preschool",
        "age_group": "3-5",
        "questions": [
            {
                "question_sq": "Me çfarë shohim? 👀",
                "question_en": "What do we see with? 👀",
                "options": ["Me veshët", "Me sy", "Me hundë", "Me gojë"],
                "correct_answer": 1,
                "explanation_sq": "Shohim me sy! Shkëlqyer! 👀",
                "explanation_en": "We see with our eyes! Excellent! 👀"
            },
            {
                "question_sq": "Me çfarë dëgjojmë? 👂",
                "question_en": "What do we hear with? 👂",
                "options": ["Me sy", "Me veshë", "Me hundë", "Me këmbë"],
                "correct_answer": 1,
                "explanation_sq": "Dëgjojmë me veshë! Bravo! 👂",
                "explanation_en": "We hear with our ears! Bravo! 👂"
            },
            {
                "question_sq": "Me çfarë hamë? 🍽️",
                "question_en": "What do we eat with? 🍽️",
                "options": ["Me sy", "Me gojë", "Me hundë", "Me veshë"],
                "correct_answer": 1,
                "explanation_sq": "Hamë me gojë! Shumë mirë! 👄",
                "explanation_en": "We eat with our mouth! Very good! 👄"
            },
            {
                "question_sq": "Me çfarë ecim? 🚶",
                "question_en": "What do we walk with? 🚶",
                "options": ["Me duar", "Me sy", "Me këmbë", "Me veshë"],
                "correct_answer": 2,
                "explanation_sq": "Ecim me këmbë! Perfect! 🦶",
                "explanation_en": "We walk with our feet! Perfect! 🦶"
            },
            {
                "question_sq": "Me çfarë marrim gjërat? ✋",
                "question_en": "What do we grab things with? ✋",
                "options": ["Me sy", "Me duar", "Me këmbë", "Me hundë"],
                "correct_answer": 1,
                "explanation_sq": "Marrim gjëra me duar! Shkëlqyer! 🤲",
                "explanation_en": "We grab things with our hands! Excellent! 🤲"
            }
        ]
    }
]
