# 📚 Udhëzuesi për Krijimin e Kuizeve

## ⚠️ RREGULL I RËNDËSISHËM: Randomizimi i Përgjigjeve

**GJITHMONË randomizoni pozicionet e përgjigjeve kur krijoni kuize të rinj!**

### Pse?
Nëse përgjigja e saktë është gjithmonë në pozicionin A (ose çdo pozicion tjetër të njëjtë), nxënësit mësojnë pattern-in dhe nuk lexojnë pyetjet me kujdes.

### Si ta bëni?

#### Metoda 1: Përdorni `quiz_utils.py`

```python
from quiz_utils import randomize_quiz_answers_on_create

# Krijoni pyetjet tuaja
questions = [
    {
        "question_sq": "Sa është 2 + 2?",
        "options": ["4", "5", "3", "6"],
        "correct_answer": 0  # Përgjigja e saktë është "4"
    },
    # ... më shumë pyetje
]

# Randomizoni përgjigjet para se të ruani në databazë
randomized_questions = randomize_quiz_answers_on_create(questions)

# Tani ruani në databazë
quiz = {
    "quiz_id": "math_addition",
    "title_sq": "Mbledhje",
    "questions": randomized_questions  # Përdorni versionin e randomizuar!
}
db.quizzes.insert_one(quiz)
```

#### Metoda 2: Script Manual

Nëse keni krijuar kuize pa randomizuar, ekzekutoni:

```bash
python3 randomize_all_quiz_answers.py
```

Ky script:
- ✅ Lexon të gjitha kuizet nga databaza
- ✅ Përziejmë options për çdo pyetje
- ✅ Përditëson correct_answer index-in
- ✅ Ruan kuizet e randomizuara në databazë

### Shpërndarja Ideale

Pozicionet e përgjigjeve të sakta duhet të jenë:
- Pozicioni 0 (A): ~25%
- Pozicioni 1 (B): ~25%
- Pozicioni 2 (C): ~25%
- Pozicioni 3 (D): ~25%

### Verifikimi

Për të verifikuar shpërndarjen:

```python
from collections import Counter

all_quizzes = db.quizzes.find()
correct_positions = []

for quiz in all_quizzes:
    for q in quiz.get('questions', []):
        correct_positions.append(q.get('correct_answer', 0))

position_counts = Counter(correct_positions)
print(position_counts)
# Output: Counter({0: 230, 2: 219, 3: 210, 1: 188})  <- Më i mirë!
# Jo:     Counter({0: 500, 1: 100, 2: 100, 3: 100})  <- Keq!
```

## 📝 Template për Kuize të Rinj

```python
from quiz_utils import randomize_quiz_answers_on_create
import os
from pymongo import MongoClient

mongo_url = os.environ.get('MONGO_URL')
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
client = MongoClient(mongo_url)
db = client[DB_NAME]

# 1. Krijoni pyetjet
questions = [
    {
        "question_sq": "Pyetja juaj këtu?",
        "question_en": "Your question here?",
        "options": ["Opcioni A", "Opcioni B", "Opcioni C", "Opcioni D"],
        "correct_answer": 0,  # Index i përgjigjes së saktë (0 = A, 1 = B, etj.)
        "explanation_sq": "Shpjegimi këtu",
        "explanation_en": "Explanation here"
    }
    # ... më shumë pyetje
]

# 2. RANDOMIZONI (IMPORTANT!)
randomized_questions = randomize_quiz_answers_on_create(questions)

# 3. Krijoni kuizin
quiz = {
    "quiz_id": "unique_quiz_id",
    "title_sq": "Titulli i Kuizit",
    "title_en": "Quiz Title",
    "subject_id": "math",  # math, science, albanian, etc.
    "grade_level": 2,
    "age_group": "6-7",
    "questions": randomized_questions  # ← Përdorni këtë!
}

# 4. Ruani në databazë
db.quizzes.insert_one(quiz)
print(f"✅ Created quiz: {quiz['title_sq']}")
```

## 🔍 Kontroll Cilësie

Para se të publikoni kuize të rinj:

1. ✅ Kontrolloni që përgjigjet janë të randomizuara
2. ✅ Testoni që correct_answer index përputhet me opsionin e duhur
3. ✅ Sigurohuni që explanation_sq është i plotë
4. ✅ Verifikoni që të gjitha fushat e kërkuara janë të plotësuara

## 🎯 Përmbledhje

**MOS HARRONI:**
```python
# ❌ KEQ - Jo randomizuar
db.quizzes.insert_one({"questions": questions})

# ✅ MIRË - Randomizuar
from quiz_utils import randomize_quiz_answers_on_create
randomized = randomize_quiz_answers_on_create(questions)
db.quizzes.insert_one({"questions": randomized})
```

Kjo siguron që fëmijët mësojnë të lexojnë dhe kuptojnë pyetjet, jo të mësojnë pattern-e! 🎓
