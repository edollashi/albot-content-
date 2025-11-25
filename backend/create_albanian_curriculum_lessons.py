#!/usr/bin/env python3
"""
Krijon mësime të hollësishme për Gjuhën Shqipe - Klasa 2
Bazuar në materialet e librit mësimor
"""
import os
from pymongo import MongoClient
from datetime import datetime

mongo_url = os.environ.get('MONGO_URL')
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
client = MongoClient(mongo_url)
db = client[DB_NAME]

# MËSIMI 1: FJALIA
lesson_fjalia = {
    "lesson_id": "albanian_g2_l01_fjalia",
    "title_sq": "Fjalia - Si Ndërtohet dhe Përse Është e Rëndësishme",
    "title_en": "The Sentence - How It's Built",
    "subject_id": "albanian",
    "grade_level": 2,
    "age_group": "7-8",
    "unit": "Gramatika Bazike",
    "order": 1,
    "estimated_duration": "45 minuta",
    "content_sq": """
# 📝 Çfarë është Fjalia?

Fjalia është një **grup fjalësh që kanë kuptim së bashku**. Imagjinoni sikur po ndërtoni një shtëpi me blloqe LEGO - çdo bllok është një fjalë, dhe kur i vendosni së bashku në mënyrën e duhur, krijojnë diçka të bukur!

## 🏗️ Si Ndërtohet një Fjali?

Një fjali e mirë ka tri pjesë të rëndësishme:

### 1. **Fillimi me Shkronjë të Madhe**
Çdo fjali fillon GJITHMONË me shkronjë të madhe. Kjo është si një flamur që thotë: "Kujdes! Këtu fillon diçka e re!"

**Shembull:**
- ✅ **M**oti është i bukur.
- ❌ moti është i bukur. (Gabim - mungon shkronja e madhe)

### 2. **Fjalët që Lidhen me Kuptim**
Fjalët në fjali duhet të lidhen mirë dhe të kenë kuptim. Jo çdo grup fjalësh është fjali!

**Shembuj:**
- ✅ "Macja ha peshk." - Ka kuptim të qartë!
- ❌ "Macja peshk ha të." - Fjalë të palidhura, s'ka kuptim!

### 3. **Mbarimi me Pikë (. ? !)**
Çdo fjali mbaronme një nga këto shenja:
- **Pika (.)** - për deklarata normale: "Unë lexoj një libër."
- **Pikëpyetja (?)** - për pyetje: "Ku je ti?"
- **Pikëçuditja (!)** - për habitje ose emocione: "Sa bukur!"

## 🎯 Pyetjet që Përgjigjet Fjalia

Një fjali e mirë përgjigjet për disa pyetje:

| Pyetja | Shembull |
|--------|----------|
| **KUSH?** | Nëna (kush bëri veprimin?) |
| **ÇFARË BËN?** | gatuajti (çfarë veprimi?) |
| **ÇFARË?** | drekë (çfarë u gatua?) |
| **KU?** | në kuzhinë (ku ndodhi?) |
| **KUR?** | sot (kur ndodhi?) |

**Fjalia e plotë:** "Nëna gatuajti drekë në kuzhinë sot."

## 🌟 Lloje të Fjalive

### 📢 Fjali Deklarative (Thonë Diçka)
Këto fjali na japin informacion.
- "Qielli është blu."
- "Unë shkova në shkollë."

### ❓ Fjali Pyetëse (Pyesin Diçka)
Këto fjali bëjnë një pyetje dhe mbarojnë me **?**
- "Ku është libri im?"
- "A do të vijësh të luash?"

### ❗ Fjali Habitore (Shprehin Emocione)
Këto fjali shprehin gëzim, habitje, ose emocione të forta dhe mbarojnë me **!**
- "Sa bukur!"
- "Kujdes!"
- "Fitova!"

## 💡 Këshilla për të Shkruar Fjali të Mira

1. **Filloni me të madhe** - Gjithmonë!
2. **Mendoni logjikisht** - A ka kuptim ajo që shkruani?
3. **Lexojeni me zë** - Nëse tingëllon keq, rishikojeni!
4. **Mos harroni pikën** - Çdo fjali duhet të mbarojë!
5. **Lini hapësira** - Midis fjalëve duhet të ketë hapësirë.

## ✍️ Ushtr ime Praktike

**Ushtrime 1:** Identifikoni gabimet në këto fjali:
1. libri është mbi tavolinë
2. Ku je ti.
3. Sa bukur është moti

**Përgjigjet:**
1. ❌ Mungon shkronja e madhe dhe pika → ✅ "Libri është mbi tavolinë."
2. ❌ Mungon pikëpyetja → ✅ "Ku je ti?"
3. ❌ Mungon pikëçuditja → ✅ "Sa bukur është moti!"

## 🎓 Përmbledhje

- Fjalia = grup fjalësh me kuptim
- Filloni me **shkronjë të madhe**
- Mbaroni me **pikë (. ? !)**
- Fjalët duhet të **lidhen logjikisht**
- Ka tre lloje: deklarative, pyetëse, habitore
""",
    "content_en": "The Sentence - Understanding Basic Sentence Structure",
    "learning_objectives_sq": [
        "Të kuptojnë çfarë është një fjali",
        "Të mësojnë rregullat bazike të shkrimit të fjalive",
        "Të identifikojnë pjesët e një fjalie",
        "Të dallojnë llojet e ndryshme të fjalive"
    ],
    "key_concepts_sq": [
        "Fjalia",
        "Shkronja e madhe",
        "Pika, pikëpyetja, pikëçuditja",
        "Rendi i fjalëve",
        "Kuptimi"
    ],
    "difficulty": "bazë",
    "prerequisites": [],
    "related_quizzes": ["albanian_grade2_fjalia"],
    "created_at": datetime.utcnow().isoformat()
}

# MËSIMI 2: Nga Fjala te Fjalia
lesson_fjala_ne_fjali = {
    "lesson_id": "albanian_g2_l02_fjala_fjali",
    "title_sq": "Nga Fjala te Fjalia - Si Bashkohen Fjalët",
    "title_en": "From Word to Sentence",
    "subject_id": "albanian",
    "grade_level": 2,
    "age_group": "7-8",
    "unit": "Gramatika Bazike",
    "order": 2,
    "estimated_duration": "40 minuta",
    "content_sq": """
# 🧩 Si Bashkohen Fjalët për të Formuar Fjali?

Çdo fjali fillon me **fjalë të veçanta** që bashkohen për të krijuar një kuptim të plotë. Mendojeni sikur po bëni një puzël - çdo copë (fjalë) duhet të vendoset në vendin e duhur!

## 📚 Çfarë është një Fjalë?

Një **fjalë** është njësia më e vogël e gjuhës që ka kuptim. 

**Shembuj të fjalëve:**
- Emra: qen, libër, Aldi, shkollë
- Veprime: vrapon, lexon, gatuajti
- Përshkrime: i madh, e bukur, shpejt

## 🔗 Si Lidhen Fjalët?

Fjalët nuk mund të vendosen rastësisht! Ato duhet të ndjekin një **rend logjik**.

### Struktura Bazike e Fjalise në Shqip:

```
KUSH + ÇFARË BËN + ÇFARË/KU/SI
```

**Shembuj:**
1. **Djali** (kush?) + **luante** (çfarë bën?) + **top** (çfarë?)
   → "Djali luante top."

2. **Macja** (kush?) + **ngjitet** (çfarë bën?) + **në pemë** (ku?)
   → "Macja ngjitet në pemë."

3. **Era** (çfarë?) + **fryn** (çfarë bën?) + **fortë** (si?)
   → "Era fryn fortë."

## 🎨 Të Shtojmë Më Shumë Fjalë!

Mund ta bëjmë një fjali më të pasur duke shtuar **fjalë shtesë** që përshkruajnë ose japin më shumë informacion.

### Shembull i Zgjerimit të Fjalisë:

**Fillimi (fjali e thjeshtë):**
- "Qeni vrapoi."

**Shtojmë KU:**
- "Qeni vrapoi **në park**."

**Shtojmë SI:**
- "Qeni vrapoi **shpejt** në park."

**Shtojmë CILËSI:**
- "Qeni **i vogël** vrapoi shpejt në park."

**Shtojmë KUR:**
- "Qeni i vogël vrapoi shpejt në park **sot**."

**Rezultati final:** "Qeni i vogël vrapoi shpejt në park sot." ✨

## 📊 Numërimi i Fjalëve

Si numërojmë fjalët në një fjali? Shumë thjeshtë:

**Metoda 1: Numëroni hapësirat**
- "Macja ha peshk"
- Ka 2 hapësira → 2 + 1 = **3 fjalë**

**Metoda 2: Numëroni me gishta**
- Thoni çdo fjalë ngadalë dhe numëroni!
- "Ma-cja" (1), "ha" (2), "peshk" (3)

## ⚠️ Gabime të Shpeshta

### Gabim 1: Fjalë pa Lidhje
❌ "Libër qen luaj top mësues"
✅ "Mësuesi lexon një libër."

### Gabim 2: Rend i Gabuar
❌ "Në shkollë vajti Aldi djeshti."
✅ "Aldi vajti në shkollë dje."

### Gabim 3: Fjalë të Përsëritura
❌ "Djali djali luante top."
✅ "Djali luante top."

## 🎯 Llojet e Fjalëve në Fjali

### 1. **Emrat** - Emërtojnë persona, sende, vende
- Shembuj: Mira, libër, shkollë, qen

### 2. **Foljet** - Tregojnë veprime
- Shembuj: vrapon, lexon, shkruan, luan

### 3. **Mbiemrat** - Përshkruajnë
- Shembuj: i madh, e bukur, shpejt, fortë

### 4. **Parafjalët** - Lidhje dhe pozicion
- Shembuj: në, me, për, nga, te

## ✍️ Ushtrime Praktike

**Ushtrime 1:** Sa fjalë ka në këto fjali?
1. "Dielli ndrin."
2. "Mësuesi lexon një libër të madh."
3. "Fëmija luante me topin në oborr."

**Përgjigjet:**
1. 2 fjalë
2. 5 fjalë  
3. 6 fjalë

**Ushtrime 2:** Renditni këto fjalë për të bërë fjali:
1. "shkollë / në / vajti / Aldi"
2. "bukur / është / sot / moti"

**Përgjigjet:**
1. "Aldi vajti në shkollë."
2. "Moti është bukur sot."

## 🌟 Këshilla për Fëmijë

1. **Mendoni para se të shkruani** - Çfarë doni të thoni?
2. **Filloni me të thjeshtën** - Pastaj shtoni më shumë fjalë
3. **Lexoni me zë** - A tingëllon mirë?
4. **Pyesni veten:** KUSH? ÇFARË? KU? KUR? SI?

## 🎓 Përmbledhje

- Fjalët janë njësitë më të vogla me kuptim
- Fjalët bashkohen për të bërë fjali
- Rendi i fjalëve është i rëndësishëm
- Mund ta bëjmë një fjali më të pasur duke shtuar fjalë shtesë
- Numëroni fjalët duke numëruar hapësirat
""",
    "content_en": "From Word to Sentence - Building Sentences",
    "learning_objectives_sq": [
        "Të kuptojnë çfarë është një fjalë",
        "Të mësojnë si bashkohen fjalët për të formuar fjali",
        "Të kuptojnë rendin e fjalëve në shqip",
        "Të mësojnë si të zgjerojnë fjalitë"
    ],
    "key_concepts_sq": [
        "Fjala",
        "Rendi i fjalëve",
        "Zgjerimi i fjalisë",
        "Llojet e fjalëve"
    ],
    "difficulty": "bazë",
    "prerequisites": ["albanian_g2_l01_fjalia"],
    "related_quizzes": ["albanian_grade2_fjala_ne_fjali"],
    "created_at": datetime.utcnow().isoformat()
}

# MËSIMI 3: Shkronja e Madhe dhe Pika
lesson_pika = {
    "lesson_id": "albanian_g2_l03_shkronja_pika",
    "title_sq": "Shkronja e Madhe dhe Shenjat e Pikësimit",
    "title_en": "Capital Letters and Punctuation",
    "subject_id": "albanian",
    "grade_level": 2,
    "age_group": "7-8",
    "unit": "Gramatika Bazike",
    "order": 3,
    "estimated_duration": "45 minuta",
    "content_sq": """
# 🔤 Shkronja e Madhe dhe Shenjat e Pikësimit

Shenjat e pikësimit dhe shkronjat e mëdha janë si **semaforët** e gjuhës - na tregojnë kur të ndalojmë, kur të vazhdojmë, dhe kur diçka është e veçantë!

## 🔡 Shkronja e Madhe

### Kur E Përdorim?

#### 1. **Në Fillim të Çdo Fjalie**
Çdo fjali, pa përjashtim, fillon me shkronjë të madhe!

**Shembuj:**
- ✅ **M**oti është i bukur.
- ✅ **U**në dua të luaj.
- ✅ **S**hkolla është e madhe.

#### 2. **Për Emrat e Personave**
Të gjithë njerëzit kanë emra të veçantë që shkruhen me shkronjë të madhe.

**Shembuj:**
- **A**ldi, **M**ira, **G**enti, **S**ara
- ❌ aldi, mira (Gabim!)
- ✅ Aldi, Mira (Saktë!)

#### 3. **Për Emrat e Vendeve**
Qytetet, shtetet, lumenjt, malet - të gjitha me shkronjë të madhe!

**Shembuj:**
- Qytete: **T**iranë, **D**urrës, **V**lorë
- Shtete: **S**hqipëri, **I**tali, **G**rqi
- Lumenj: **D**rin, **O**sum, **S**eman
- Male: **T**omorr, **K**orab

#### 4. **Për Ditët, Muajt dhe Festat**
- Ditët: **E** hënë, **E** martë, **E** premte
- Muajt: **J**anar, **S**hkurt, **M**ars
- Festat: **V**iti i Ri, **P**asha, **B**ajram

## 📍 Pika (.)

Pika është shenja më e zakonshme e pikësimit!

### Kur E Përdorim?

Pika vendoset në fund të **fjalive deklarative** - fjali që thonë diçka normale.

**Shembuj:**
- "Unë jam në klasë."
- "Libri është mbi tavolinë."
- "Mësuesi na mëson gjuhë shqipe."

### Sa Pika Duhet?

Gjithmonë **një pikë e vetme (.)**, jo dy ose tre!

- ✅ "Unë lexoj një libër."
- ❌ "Unë lexoj një libër.."
- ❌ "Unë lexoj një libër..."

**Shënim:** Tre pikat (...) përdoren vetëm për të treguar se diçka mbetet e pathënë, por kjo nuk është për fund të fjalisë normale.

## ❓ Pikëpyetja (?)

Pikëpyetja përdoret për të treguar se po **bëjmë një pyetje**.

### Kur E Përdorim?

Kur presim një përgjigje!

**Shembuj:**
- "Ku je ti?"
- "Çfarë po bën?"
- "A do të vijësh?"
- "Kush është ai?"

### Fjalë që Fillojnë Pyetje:
- **Ku** - për vend: "Ku është libri?"
- **Kush** - për person: "Kush është ai?"
- **Çfarë** - për send/veprim: "Çfarë po ha?"
- **Si** - për mënyrë: "Si je?"
- **Kur** - për kohë: "Kur do të vijësh?"
- **Pse** - për arsye: "Pse qan?"
- **Sa** - për sasi: "Sa vjeç je?"

### Zëri Ynë Ndryshon!
Kur lexojmë një pyetje, zëri ynë **ngrihet** në fund! Provoni:
- "Ti je mirë." (zë normal)
- "Ti je mirë?" (zëri ngrihet)

## ❗ Pikëçuditja (!)

Pikëçuditja shpreh **emocione të forta**: gëzim, habitje, frikë, urdhër.

### Kur E Përdorim?

#### 1. **Për Gëzim dhe Entuziazëm**
- "Fitova!"
- "Sa bukur!"
- "Ura, të pëlqen!"

#### 2. **Për Habitje**
- "Çfarë?!"
- "Nuk mund të besohet!"
- "Sa i madh!"

#### 3. **Për Urdhëra dhe Paralajmërime**
- "Kujdes!"
- "Mos e prek!"
- "Hajde shpejt!"

#### 4. **Për Frikë ose Dhimbje**
- "Ndihmë!"
- "Ah!"
- "Aman!"

### Kujdes!
Mos mbipërdorni pikëçuditjen! Nëse e vini kudo, humbet efekti:
- ❌ "Unë kam një libër! Libri është i bukur! Unë lexoj!"
- ✅ "Unë kam një libër. Libri është shumë i bukur!"

## 🎨 Shenja të Tjera (Për Të Ardhmen)

### Virgula (,)
Përdoret për të ndarë pjesë të fjalive, por do ta mësojmë më vonë!

### Dy Pikat (:)
Përdoren para një liste ose shpjegimi.

## ✍️ Ushtrime Praktike

**Ushtrime 1:** Korrigjoni këto fjali:
1. ku je ti
2. unë jam në shtëpi
3. sa bukur është moti

**Përgjigjet:**
1. "Ku je ti?"
2. "Unë jam në shtëpi."
3. "Sa bukur është moti!"

**Ushtrime 2:** Vendosni shenjën e duhur:
1. Libri është mbi tavolinë___
2. A do të vijësh të luash___
3. Kujdes___

**Përgjigjet:**
1. Libri është mbi tavolinë**.** (pikë)
2. A do të vijësh të luash**?** (pikëpyetje)
3. Kujdes**!** (pikëçuditje)

## 🎓 Përmbledhje

| Shenja | Emri | Përdoret Për | Shembull |
|--------|------|--------------|----------|
| . | Pikë | Deklarata normale | "Unë lexoj." |
| ? | Pikëpyetje | Pyetje | "Ku je?" |
| ! | Pikëçuditje | Emocione të forta | "Sa bukur!" |
| A-Z | Shkronjë e madhe | Fillim fjalie, emra | "Aldi", "Tiranë" |

## 💡 Këshilla të Rëndësishme

1. **Shkronja e madhe** = Fillim fjalie + Emra të veçantë
2. **Pika** = Fund i fjalive normale
3. **Pikëpyetja** = Pyetje që presin përgjigje
4. **Pikëçuditja** = Emocione dhe urdhëra
5. **Lexoni me zë** - Zëri juaj ndryshon me shenjat!
""",
    "content_en": "Capital Letters and Punctuation Marks",
    "learning_objectives_sq": [
        "Të kuptojnë kur përdoret shkronja e madhe",
        "Të mësojnë të tre shenjat kryesore të pikësimit",
        "Të dallojnë mes pikës, pikëpyetjes dhe pikëçuditjes",
        "Të aplikojnë rregullat e pikësimit në shkrim"
    ],
    "key_concepts_sq": [
        "Shkronja e madhe",
        "Pika (.)",
        "Pikëpyetja (?)",
        "Pikëçuditja (!)",
        "Emrat e veçantë"
    ],
    "difficulty": "bazë",
    "prerequisites": ["albanian_g2_l01_fjalia"],
    "related_quizzes": ["albanian_grade2_shkronja_pika"],
    "created_at": datetime.utcnow().isoformat()
}

# Ruaj mësimet në databazë
lessons = [lesson_fjalia, lesson_fjala_ne_fjali, lesson_pika]

print("📚 Duke krijuar Mësime për Gjuhën Shqipe...\n")

for lesson in lessons:
    existing = db.curriculum.find_one({'lesson_id': lesson['lesson_id']})
    
    if existing:
        db.curriculum.update_one(
            {'lesson_id': lesson['lesson_id']},
            {'$set': lesson}
        )
        print(f"✅ Përditësuar: {lesson['title_sq']}")
    else:
        db.curriculum.insert_one(lesson)
        print(f"✨ Krijuar i ri: {lesson['title_sq']}")

print(f"\n📊 Gjithsej mësime: {len(lessons)}")
print("✅ Procesi përfundoi!")
print("\n💡 Këto mësime tani janë të disponueshme në seksionin 'Mësime'!")
