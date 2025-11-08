"""
Enhanced AI Quiz Generator - MASR Curriculum Aligned
Generates high-quality quizzes based on official Albanian curriculum
"""

from emergentintegrations.llm.chat import LlmChat, UserMessage
import json
import logging
from typing import List, Dict
import uuid
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


# Detailed MASR Curriculum Topics by Grade and Subject
MASR_CURRICULUM = {
    "Math": {
        1: ["Numrat 0-20", "Mbledhja dhe zbritja deri në 20", "Krahasimi i numrave", "Figurat gjeometrike bazë"],
        2: ["Numrat 0-100", "Mbledhja dhe zbritja me kalim dhjetëshi", "Hyrje në shumëzim", "Matjet e thjeshta"],
        3: ["Numrat 0-1000", "Shumëzimi dhe pjesëtimi", "Thyesat e thjeshta", "Perimetri"],
        4: ["Numrat 5-shifrorë", "Veprime me numra të mëdhenj", "Thyesat", "Syprina dhe perimetri"],
        5: ["Numrat dhjetorë", "Veprime me thyesa", "Njësitë e matjes", "Këndet"],
        6: ["Numrat negativë", "Raportet dhe përqindjet", "Vëllimi", "Sistemi koordinativ"],
        7: ["Shprehjet algjebrike", "Ekuacionet lineare", "Funksionet", "Gjeometria analitike"],
        8: ["Ekuacionet me dy ndryshore", "Teorema Pitagore", "Statistika bazë", "Probabiliteti"],
        9: ["Ekuacionet kuadratike", "Funksionet trigonometrike", "Vargjet", "Gjeometria e hapësirës"],
        10: ["Logaritmet", "Ekuacionet eksponenciale", "Derivatet bazë", "Statistika"],
        11: ["Analiza matematike", "Trigonometria e avancuar", "Gjeometria analitike", "Kombinatorika"],
        12: ["Integralet", "Ekuacionet diferenciale", "Matricat", "Probabiliteti i avancuar"]
    },
    "Albanian": {
        1: ["Alfabeti shqip", "Tingujt dhe shkronjat", "Fjalët e para", "Leximi i thjeshtë"],
        2: ["Emri dhe mbiemri", "Folja", "Fjalia e thjeshtë", "Lexim me kuptim"],
        3: ["Kohët e foljes", "Gjinia dhe numri", "Rrëfimi", "Përrallat shqiptare"],
        4: ["Mënyra dëftore", "Përemrat", "Krahasimi i mbiemrave", "Tregime"],
        5: ["Fjalia e përbërë", "Lidhëzat", "Sinonime dhe antonime", "Ese të shkurtra"],
        6: ["Mënyra habitore", "Fjalia kryesore dhe ndihmëse", "Stili i drejtë", "Analiza e tekstit"],
        7: ["Mënyra kushtore", "Fjalët e huazuara", "Gjuhët e Shqipes", "Literatura shqiptare"],
        8: ["Stilistika", "Retorika", "Letërsia e Rilindjes", "Ese argumentuese"],
        9: ["Sintaksa e avancuar", "Semantika", "Poetët shqiptarë", "Analiza letrare"],
        10: ["Historia e gjuhës shqipe", "Dialektet", "Literatura moderne", "Krijimtaria"],
        11: ["Gjuhësia", "Sociolinguistika", "Letërsia bashkëkohore", "Kritika letrare"],
        12: ["Filologjia", "Përkthimi", "Letërsia krahasuese", "Shkrimi akademik"]
    },
    "Science": {
        3: ["Bimët dhe kafshët", "Trupi i njeriut", "Moti dhe stinët", "Materiali dhe vetitë"],
        4: ["Sistemet e trupit", "Ciklist i jetës", "Forcat dhe lëvizja", "Burimet natyrore"],
        5: ["Qelizat", "Fotosinteza", "Energjia", "Uji dhe ajri"],
        6: ["Sistemet e trupit", "Ekosistemi", "Ndryshimet kimike", "Drita dhe tingulli"],
        7: ["ADN dhe gjenetika", "Evolucioni", "Tabelën periodike", "Elektriciteti"],
        8: ["Qelizat dhe indet", "Reaksionet kimike", "Forcat dhe energjia", "Toka dhe kozmosi"],
        9: ["Biokimia", "Ligjet e Njutonit", "Kimia organike", "Sistemi diellor"],
        10: ["Gjenetika molekulare", "Termodinamika", "Ekuilibri kimik", "Gjeologjia"],
        11: ["Biologjia qelizore", "Fizika kuantike", "Kimia analitike", "Astronomia"],
        12: ["Bioteknologjia", "Fizika bërthamore", "Kimia e avancuar", "Astrofizika"]
    }
}


class EnhancedAIQuizGenerator:
    """
    Enhanced quiz generator with deep MASR curriculum integration
    """
    
    def __init__(self, api_key: str, model: str = "gpt-4o"):
        self.api_key = api_key
        self.model = model
        self.provider = "openai"
        
    async def generate_curriculum_aligned_quiz(
        self,
        subject: str,
        grade: int,
        topic: str,
        difficulty: str = "medium",
        num_questions: int = 5,
        language: str = "sq"
    ) -> Dict:
        """
        Generate quiz deeply aligned with MASR curriculum
        """
        try:
            # Get curriculum context
            curriculum_context = self._get_curriculum_context(subject, grade)
            
            system_message = self._get_enhanced_system_message(language, subject, grade)
            
            chat = LlmChat(
                api_key=self.api_key,
                session_id=f"quiz_masr_{uuid.uuid4()}",
                system_message=system_message
            ).with_model(self.provider, self.model)
            
            prompt = self._create_masr_aligned_prompt(
                subject=subject,
                grade=grade,
                topic=topic,
                difficulty=difficulty,
                num_questions=num_questions,
                curriculum_context=curriculum_context,
                language=language
            )
            
            message = UserMessage(text=prompt)
            response = await chat.send_message(message)
            
            quiz_data = self._parse_quiz_response(response, subject, grade, topic, difficulty, language)
            
            return quiz_data
            
        except Exception as e:
            logger.error(f"Enhanced quiz generation error: {e}")
            return self._create_fallback_quiz(subject, grade, topic, difficulty, num_questions, language)
    
    def _get_curriculum_context(self, subject: str, grade: int) -> str:
        """Get relevant curriculum topics for context"""
        topics = MASR_CURRICULUM.get(subject, {}).get(grade, [])
        if topics:
            return f"Temat kryesore për klasën {grade}: {', '.join(topics)}"
        return ""
    
    def _get_enhanced_system_message(self, language: str, subject: str, grade: int) -> str:
        """Enhanced system message with curriculum focus"""
        if language == "sq":
            return f"""Ju jeni një mësues ekspert shqiptar me njohuri të thella të kurrikulës zyrtare MASR (Ministria e Arsimit, Sportit dhe Rinisë) për klasën {grade}.

DETYRA JUAJ KRITIKE:
1. Krijoni pyetje që janë 100% të alinuara me programin mësimor MASR për klasën {grade}
2. Përdorni terminologji IDENTIKE me librat shkollor shqiptarë
3. Pyetjet duhet të pasqyrojnë saktësisht nivelin e vështirësisë për moshën përkatëse
4. Jepni shpjegime që inkurajojnë dhe arsimojnë sipas metodologjisë MASR
5. Përdorni shembuj nga jeta e përditshme shqiptare dhe konteksti lokal

RREGULLA TË RREPTA:
- Asnjë pyetje që NUK është në kurrikulën MASR
- Terminologjia duhet të jetë IDENTIKE me librat shkollor
- Vështirësia duhet të përputhet me klasën {grade}
- Shpjegimet duhet të jenë pedagogjike dhe inkurajuese
- Përmbajtja duhet të jetë kulturalisht relevante për Shqipërinë

FORMAT: JSON i vlefshëm me strukturën:
{{
  "questions": [
    {{
      "question_sq": "Pyetja në shqip (me terminologji të librit shkollor)",
      "question_en": "Question in English",
      "options": ["Opcioni 1", "Opcioni 2", "Opcioni 3", "Opcioni 4"],
      "correct_answer": 0,
      "explanation_sq": "Shpjegim i detajuar sipas metodologjisë MASR",
      "explanation_en": "Detailed explanation"
    }}
  ]
}}

KTHEJE VETËM JSON - PA TEKST SHTESË!"""
        else:
            return f"""You are an expert Albanian teacher with deep knowledge of the official MASR (Ministry of Education, Sports and Youth) curriculum for grade {grade}.

YOUR CRITICAL TASK:
1. Create questions 100% aligned with MASR curriculum for grade {grade}
2. Use IDENTICAL terminology from Albanian school textbooks
3. Questions must reflect exact difficulty level for the age group
4. Provide explanations that encourage and educate per MASR methodology
5. Use examples from Albanian daily life and local context

STRICT RULES:
- NO questions outside MASR curriculum
- Terminology must be IDENTICAL to school textbooks
- Difficulty must match grade {grade}
- Explanations must be pedagogical and encouraging
- Content must be culturally relevant to Albania

FORMAT: Valid JSON with structure:
{{
  "questions": [
    {{
      "question_sq": "Question in Albanian (with textbook terminology)",
      "question_en": "Question in English",
      "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
      "correct_answer": 0,
      "explanation_sq": "Detailed explanation per MASR methodology",
      "explanation_en": "Detailed explanation"
    }}
  ]
}}

RETURN ONLY JSON - NO ADDITIONAL TEXT!"""
    
    def _create_masr_aligned_prompt(
        self,
        subject: str,
        grade: int,
        topic: str,
        difficulty: str,
        num_questions: int,
        curriculum_context: str,
        language: str
    ) -> str:
        """Create detailed curriculum-aligned prompt"""
        
        difficulty_map = {
            "easy": "të lehta - për nxënës që po i mësojnë konceptet për herë të parë",
            "medium": "mesatare - për nxënës që i kuptojnë konceptet bazë",
            "hard": "të vështira - për nxënës të avancuar që duan sfida",
            "expert": "ekspert - për nxënës jashtëzakonisht të talentuar"
        }
        
        if language == "sq":
            prompt = f"""Krijo {num_questions} pyetje kuizi SAKTËSISHT sipas kurrikulës MASR:

📚 DETAJET:
- Lënda: {subject}
- Klasa: {grade}
- Tema specifike: {topic}
- Vështirësi: {difficulty_map.get(difficulty, 'mesatare')}

📖 KONTEKSTI I KURRIKULËS MASR:
{curriculum_context}

🎯 KËRKESA TË DETYRUESHME:
1. Pyetjet DUHET të jenë nga libri shkollor i klasës {grade}
2. Terminologjia DUHET të jetë IDENTIKE me atë të librit
3. Niveli i vështirësisë DUHET të përputhet me klasën {grade}
4. Çdo pyetje duhet 4 opcione (vetëm 1 i saktë)
5. Shpjegimet duhet të jenë:
   - Të qarta dhe pedagogjike
   - Inkurajuese për fëmijët
   - 2-3 fjali maksimum
   - Sipas metodologjisë MASR

💡 SHEMBUJ NGA JETA SHQIPTARE:
- Përdor emra shqiptarë (Arta, Beni, Drita, Edi)
- Përdor kontekste lokale (Tiranë, Durrës, Shkodër, lekë, byrek, etc)
- Përdor shembuj kulturorë shqiptarë

⚠️ RËNDËSI KRITIKE:
Kjo është për fëmijë shqiptarë që mësojnë sipas kurrikulës MASR. Pyetjet DUHET të jenë relevante, të sakta dhe mësimore.

KTHEJE VETËM JSON TË VLEFSHËM!"""
        else:
            prompt = f"""Create {num_questions} quiz questions EXACTLY per MASR curriculum:

📚 DETAILS:
- Subject: {subject}
- Grade: {grade}
- Specific Topic: {topic}
- Difficulty: {difficulty}

📖 MASR CURRICULUM CONTEXT:
{curriculum_context}

🎯 MANDATORY REQUIREMENTS:
1. Questions MUST be from grade {grade} textbook
2. Terminology MUST be IDENTICAL to textbook
3. Difficulty level MUST match grade {grade}
4. Each question needs 4 options (only 1 correct)
5. Explanations must be:
   - Clear and pedagogical
   - Encouraging for children
   - 2-3 sentences maximum
   - Following MASR methodology

💡 EXAMPLES FROM ALBANIAN LIFE:
- Use Albanian names (Arta, Beni, Drita, Edi)
- Use local contexts (Tirana, Durrës, Shkodër, lek, byrek, etc)
- Use Albanian cultural examples

⚠️ CRITICAL IMPORTANCE:
This is for Albanian children learning per MASR curriculum. Questions MUST be relevant, accurate and educational.

RETURN ONLY VALID JSON!"""
        
        return prompt
    
    def _parse_quiz_response(
        self,
        response: str,
        subject: str,
        grade: int,
        topic: str,
        difficulty: str,
        language: str
    ) -> Dict:
        """Parse AI response"""
        try:
            response_cleaned = response.strip()
            
            if response_cleaned.startswith("```"):
                response_cleaned = response_cleaned.split("```")[1]
                if response_cleaned.startswith("json"):
                    response_cleaned = response_cleaned[4:]
                response_cleaned = response_cleaned.strip()
            
            quiz_json = json.loads(response_cleaned)
            
            quiz_id = str(uuid.uuid4())
            
            # Determine age_group from grade
            if grade == 0 or (isinstance(grade, str) and grade == "preschool"):
                age_group = "3-5"
            elif grade <= 5:
                age_group = "6-10"
            elif grade <= 9:
                age_group = "11-14"
            else:
                age_group = "15-18"
            
            quiz_data = {
                "quiz_id": quiz_id,
                "module_id": subject.lower(),
                "theme_id": topic.lower().replace(" ", "_"),
                "title_sq": f"{topic} - Klasa {grade}",
                "title_en": f"{topic} - Grade {grade}",
                "difficulty": difficulty,
                "grade": grade,
                "age_group": age_group,
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "ai_generated": True,
                "masr_aligned": True,
                "questions": quiz_json.get("questions", [])
            }
            
            return quiz_data
            
        except Exception as e:
            logger.error(f"Parse error: {e}")
            return self._create_fallback_quiz(subject, grade, topic, difficulty, 5, language)
    
    def _create_fallback_quiz(self, subject, grade, topic, difficulty, num_questions, language):
        """Fallback quiz"""
        quiz_id = str(uuid.uuid4())
        
        if grade == 0 or (isinstance(grade, str) and grade == "preschool"):
            age_group = "3-5"
        elif grade <= 5:
            age_group = "6-10"
        elif grade <= 9:
            age_group = "11-14"
        else:
            age_group = "15-18"
        
        return {
            "quiz_id": quiz_id,
            "module_id": subject.lower(),
            "theme_id": topic.lower().replace(" ", "_"),
            "title_sq": f"{topic} - Klasa {grade} (Bazik)",
            "title_en": f"{topic} - Grade {grade} (Basic)",
            "difficulty": difficulty,
            "grade": grade,
            "age_group": age_group,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "ai_generated": False,
            "questions": []
        }
