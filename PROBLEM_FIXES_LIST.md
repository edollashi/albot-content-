# ALBOT EDU - Lista e Problemeve dhe Zgjidhjeve

## ✅ TË RREGULLUARA (Completed):

### 1. ✅ Butoni "Shiko Video"
**Problemi**: Nuk bënte gjë kur klikohej
**Zgjidhja**: Ndryshuar në "Fillo Tani" që navigon te /student/register
**File**: `/app/frontend/src/pages/LandingPage.jsx`

### 2. ✅ Quiz - Mungonte butoni "Kthehu Mbrapa"
**Problemi**: Nuk mund të ktheheshe pa mbaruar kuizin
**Zgjidhja**: Shtuar buton "Kthehu Mbrapa" në krye të InteractiveQuizView
**File**: `/app/frontend/src/pages/InteractiveQuizView.jsx`

### 3. ✅ Shpjegimi shkon shpejt
**Problemi**: Auto-advance pas 2 sekondash ishte shumë shpejt
**Zgjidhja**: Ndryshuar në 4 sekonda + progress bar vizual
**File**: `/app/frontend/src/pages/InteractiveQuizView.jsx`

### 4. ✅ Shpjegimi më i qartë për fëmijë 3-10
**Problemi**: Shpjegimi ishte i vogël dhe jo vizual
**Zgjidhja**: 
- Emoji të mëdha (🌟 🤔) 8xl size
- Tekst 3xl për titull
- Background me gradient dhe border të trashë
- Progress bar për të treguar kohën e mbetur
- Shkrim më i madh dhe më i qartë
**File**: `/app/frontend/src/pages/InteractiveQuizView.jsx`

### 5. ✅ "Streak Ditore" në anglisht
**Problemi**: "12 Day Streak" ishte në anglisht
**Zgjidhja**: Ndryshuar në "12 Ditë Radhazi"
**File**: `/app/frontend/src/pages/AtomStyleDashboard.jsx`

### 6. ✅ Kuizet e reja
**Status**: 356 kuize në total tashmë në database!
- Albanian: 81
- Science: 51  
- Technology: 22
- Culture: 19
- Math: 120

---

## ⚠️ KËRKOHEN SQARIME (Need User Input):

### 7. ❓ Veshjet Tradicionale
**Feedback**: "për pjesen e veshjeve eshte e gjitha gabim fshije fare sepse eshte e vendosur keq"
**Pyetje**: 
- A duhet të fshihet video "Veshjet Tradicionale Shqiptare" nga Kultura?
- Apo vetëm seksioni me foto që kisha krijuar (i cili tashmë nuk ekziston)?
**Ku është**: `/app/frontend/src/pages/DiasporaHub.jsx` line 223

### 8. ❓ TTRock Timetable për Shumëzim
**Feedback**: "e kisha fjalen per programin TTR time table per te mesuar tabelen e shumzimit jo per te vene kalendarin mesimore"
**Sqarim**: 
- TTRock është për të mësuar tabelën e shumëzimit (lojë interaktive)
- Jo për orarin mësimor të shkollës
**Pyetje për Implementim**:
- A doni një lojë të veçantë "TTRock" për tabelën e shumëzimit?
- Apo integrim në kuizet e Math?
- Si duhet të funksionojë?

---

## 🔧 DUHEN RREGULLUAR (To Fix):

### 9. ❌ DiasporaHub - Regjistrimi në Komunitet
**Problemi**: "tek komuniteti nuk rregjistrohem dot"
**Shkaku**: Form-i i komunitetit është placeholder, nuk ka backend endpoint
**Zgjidhja**: Duhet të krijohet endpoint `/api/community/register`

### 10. ❌ Pershendetja e Diaspores
**Problemi**: "shkruaj dhe nuk e postoj dot pershendetjen"
**Shkaku**: Form-i është UI-only, nuk ka backend për të ruajtur mesazhe
**Zgjidhja**: Duhet endpoint `/api/community/greetings`

### 11. ❌ Mesuesit - Nuk mund të zgjedhë klasën
**Problemi**: "kur dua te caktoj nje detyre nuk me jep opsion te zgjedh klasen"
**Shkaku**: TeacherAssignments.jsx nuk ka integruar listën e klasave
**Zgjidhja**: Duhet të fetch-ohet lista e klasave dhe të shfaqet dropdown

### 12. ❌ Krijo Klasë - Nuk del gjë
**Problemi**: "kur e shtyp krijo klase nuk me del gje"
**Shkaku**: Modal ose form nuk po hapet
**Zgjidhja**: Duhet debug në TeacherDashboard

### 13. ❌ Orari në Anglisht dhe Gabim
**Problemi**: "orarin mesimore e ke ber ne anglisht dhe gabim se ke vendosur te henen vetem matematike"
**Shkaku**: Timetable generator krijon orare demo që mund të mos jenë realistike
**Zgjidhja**: 
- Option 1: Të përdoren template të sakta sipas MASR
- Option 2: Mësuesit të krijojnë vetë oraret (më fleksibël)

### 14. ❌ Prindërit - Mesazh dhe Takim
**Problemi**: "tek section i prinderve nese shtyp mesazh per mesuesit nuk e del azgje dhe as per kerko takim"
**Shkaku**: ParentDashboard ka vetëm UI, jo funksionalitet backend
**Zgjidhja**: Duhet endpoints për messaging dhe appointments

---

## 📋 PRIORITETET:

### CRITICAL (Do immediately):
1. ✅ Fix butoni "Shiko Video" - DONE
2. ✅ Fix Quiz shpjegimi shpejt - DONE
3. ✅ Shto buton kthehu mbrapa - DONE
4. ⚠️ Sqaro për Veshjet dhe TTRock

### HIGH (Fix next):
5. Mesuesit - zgjedhja e klasës për detyrë
6. Krijo Klasë functionality
7. Orari mësimor i saktë ose lejo mësuesit ta krijojnë

### MEDIUM (Can wait):
8. DiasporaHub komunitet registration
9. Pershendetje diaspora postimi
10. Prindërit messaging dhe appointments

---

## 💡 REKOMANDIME:

### Për Orarin Mësimor:
**Opsioni 1** (E lehtë): Template të gatshme MASR
- Përdor strukturë standarde shqiptare
- Ndryshon vetëm numrin e orëve sipas klasës

**Opsioni 2** (Më mirë): Mësuesi krijon vetë
- Form për të zgjedhur lëndët
- Drag-and-drop për të vendosur orët
- Më fleksibël për shkolla të ndryshme

### Për TTRock Shumëzim:
**Sugjerimi im**: Lojë interaktive e veçantë
- Kartela me pyetje shumëzimi
- Kohëmatës
- Leaderboard
- Gamification me shpërblime

A doni të vazhdoj me ndonjërin nga këto? Ju lutem specifikoni prioritetin!
