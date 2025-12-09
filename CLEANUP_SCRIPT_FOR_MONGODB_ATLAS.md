# Script për Pastrimin e Mësimeve të Matematikës në MongoDB Atlas

## Hapat për të fshirë mësimet e tepërta:

### Opsioni 1: Përmes MongoDB Atlas Dashboard (MË I THJESHTË)

1. **Hyni në MongoDB Atlas**: https://cloud.mongodb.com/
2. **Zgjidhni Database-in tuaj**: `albot_edu`
3. **Hapni Collections → curriculum**
4. **Kërkoni dhe fshini këto lesson_id duke përdorur Filter:**

Përdorni këtë filter në MongoDB Atlas:
```json
{
  "$or": [
    {"id": "102005b9-8a87-4561-a978-d55fbb0acfbb"},
    {"id": "9542d39d-3071-4848-bd82-c65e0e3664b0"},
    {"id": "3af361c9-178c-4e50-96ad-bc3ab20504f9"},
    {"id": "33a333ec-e1c5-42cc-8a22-461e39ae1b6c"},
    {"id": "da81f50d-5a59-4328-b159-a73eabde8b15"}
  ]
}
```

5. **Klikoni "Delete" për të fshirë të gjithë dokumentet që u gjetën**

### Opsioni 2: Përmes Mongo Shell

Nëse keni akses në mongo shell:

```javascript
use albot_edu

db.curriculum.deleteMany({
  "$or": [
    {"id": "102005b9-8a87-4561-a978-d55fbb0acfbb"},
    {"id": "9542d39d-3071-4848-bd82-c65e0e3664b0"},
    {"id": "3af361c9-178c-4e50-96ad-bc3ab20504f9"},
    {"id": "33a333ec-e1c5-42cc-8a22-461e39ae1b6c"},
    {"id": "da81f50d-5a59-4328-b159-a73eabde8b15"}
  ]
})

db.enhanced_lessons.deleteMany({
  "$or": [
    {"id": "102005b9-8a87-4561-a978-d55fbb0acfbb"},
    {"id": "9542d39d-3071-4848-bd82-c65e0e3664b0"},
    {"id": "3af361c9-178c-4e50-96ad-bc3ab20504f9"},
    {"id": "33a333ec-e1c5-42cc-8a22-461e39ae1b6c"},
    {"id": "da81f50d-5a59-4328-b159-a73eabde8b15"}
  ]
})

db.lessons.deleteMany({
  "$or": [
    {"id": "102005b9-8a87-4561-a978-d55fbb0acfbb"},
    {"id": "9542d39d-3071-4848-bd82-c65e0e3664b0"},
    {"id": "3af361c9-178c-4e50-96ad-bc3ab20504f9"},
    {"id": "33a333ec-e1c5-42cc-8a22-461e39ae1b6c"},
    {"id": "da81f50d-5a59-4328-b159-a73eabde8b15"}
  ]
})
```

## Çfarë do të fshihen:

1. **Numrat deri në 100** - e zbrazët (ID: 102005b9...)
2. **Mbledhja dhe Zbritja deri në 100** - e zbrazët (ID: 9542d39d...)
3. **Shumëzimi dhe Pjesëtimi** - e zbrazët (ID: 3af361c9...)
4. **Matja dhe Njësitë** - e zbrazët (ID: 33a333ec...)
5. **Gjeometria** - duplikatë (ID: da81f50d...) - pa titull "Format 2D dhe 3D"

## Pas fshirjes:

Mbeten vetëm 6 mësime matematike:
- Matematikë Klasa 2 - Niveli i Vërtetë
- Koha - Orët, Minutat dhe Sekondat
- Shumëzimi - Tabelat e 2, 5 dhe 10
- Fraksionet - Gjysma dhe Çereku
- **Gjeometria - Format 2D dhe 3D** (ky është i miri)
- Matjet - Centimetra dhe Metra
