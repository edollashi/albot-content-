"""
AI-Powered Quiz Generation System for ALBOT EDU
Generates curriculum-aligned quizzes dynamically using GPT-4o
"""

from emergentintegrations.llm.chat import LlmChat, UserMessage
import json
import logging
from typing import List, Dict, Optional
import uuid
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


class AIQuizGenerator:
    """
    Generate curriculum-aligned quizzes using AI
    Follows Albanian MASR curriculum standards
    """
    
    def __init__(self, api_key: str, model: str = "gpt-4o"):
        self.api_key = api_key
        self.model = model
        self.provider = "openai"
        
    async def generate_quiz(
        self,
        subject: str,
        grade: int,
        topic: str,
        difficulty: str = "medium",
        num_questions: int = 5,
        language: str = "sq"
    ) -> Dict:
        """
        Generate a quiz with AI
        
        Args:
            subject: Math, Science, Albanian, etc.
            grade: 1-12
            topic: Specific curriculum topic
            difficulty: easy, medium, hard, expert
            num_questions: Number of questions to generate
            language: sq (Albanian) or en (English)
            
        Returns:
            Quiz dictionary with questions
        """
        try:
            system_message = self._get_system_message(language)
            
            chat = LlmChat(
                api_key=self.api_key,
                session_id=f"quiz_gen_{uuid.uuid4()}",
                system_message=system_message
            ).with_model(self.provider, self.model)
            
            prompt = self._create_quiz_prompt(
                subject=subject,
                grade=grade,
                topic=topic,
                difficulty=difficulty,
                num_questions=num_questions,
                language=language
            )
            
            message = UserMessage(text=prompt)
            response = await chat.send_message(message)
            
            # Parse AI response and structure quiz
            quiz_data = self._parse_quiz_response(response, subject, grade, topic, difficulty, language)
            
            return quiz_data
            
        except Exception as e:
            logger.error(f"AI quiz generation error: {e}")
            # Return fallback quiz on error
            return self._create_fallback_quiz(subject, grade, topic, difficulty, num_questions, language)
    
    def _get_system_message(self, language: str) -> str:
        """Get system message for AI based on language"""
        if language == "sq":
            return """Ju jeni një mësues ekspert shqiptar që krijon kuize arsimore për fëmijë bazuar në kurrikulën zyrtare të MASR (Ministria e Arsimit, Sportit dhe Rinisë).

Detyra juaj:
1. Krijoni pyetje cilësore që përputhen me standardet e kurrikulës shqiptare
2. Përdorni gjuhë të qartë dhe të përshtatshme për moshën
3. Jepni shpjegime edukatve dhe inkurajuese
4. Ndiqni standardet MASR për çdo nivel shkollor
5. Përdorni shembuj nga jeta reale shqiptare kur është e mundur

Formati duhet të jetë JSON i vlefshëm me këtë strukturë:
{
  "questions": [
    {
      "question_sq": "Pyetja në shqip",
      "question_en": "Question in English", 
      "options": ["Opcioni 1", "Opcioni 2", "Opcioni 3", "Opcioni 4"],
      "correct_answer": 0,
      "explanation_sq": "Shpjegimi në shqip",
      "explanation_en": "Explanation in English"
    }
  ]
}
"""
        else:
            return """You are an expert Albanian education teacher creating educational quizzes for children based on the official MASR (Ministry of Education, Sports and Youth) curriculum.

Your tasks:
1. Create quality questions that align with Albanian curriculum standards
2. Use clear and age-appropriate language
3. Provide educational and encouraging explanations
4. Follow MASR standards for each school level
5. Use real-life Albanian examples when possible

Format must be valid JSON with this structure:
{
  "questions": [
    {
      "question_sq": "Pyetja në shqip",
      "question_en": "Question in English",
      "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
      "correct_answer": 0,
      "explanation_sq": "Shpjegimi në shqip",
      "explanation_en": "Explanation in English"
    }
  ]
}
"""
    
    def _create_quiz_prompt(
        self,
        subject: str,
        grade: int,
        topic: str,
        difficulty: str,
        num_questions: int,
        language: str
    ) -> str:
        """Create the prompt for quiz generation"""
        
        difficulty_levels = {
            "easy": "të lehta (për nxënës që po mësojnë konceptin)" if language == "sq" else "easy (for students learning the concept)",
            "medium": "mesatare (për nxënës që e kuptojnë konceptin)" if language == "sq" else "medium (for students understanding the concept)",
            "hard": "të vështira (për nxënës të avancuar)" if language == "sq" else "hard (for advanced students)",
            "expert": "ekspert (për nxënës shumë të avancuar)" if language == "sq" else "expert (for very advanced students)"
        }
        
        if language == "sq":
            prompt = f"""Krijo {num_questions} pyetje kuizi për:

Lënda: {subject}
Klasa: {grade}
Tema: {topic}
Vështirësi: {difficulty_levels.get(difficulty, 'mesatare')}

Kërkesat:
1. Pyetjet duhet të jenë në përputhje me kurrikulën shqiptare MASR për klasën {grade}
2. Çdo pyetje duhet të ketë 4 opcione
3. Vetëm një përgjigje e saktë për çdo pyetje
4. Jep shpjegime të shkurtra dhe inkurajuese (2-3 fjali)
5. Përdor shembuj nga jeta e përditshme shqiptare
6. Sigurohu që gjuha është e përshtatshme për moshën

KTHEJE VETËM JSON TË VLEFSHËM, PA TEKST SHTESË!"""
        else:
            prompt = f"""Create {num_questions} quiz questions for:

Subject: {subject}
Grade: {grade}
Topic: {topic}
Difficulty: {difficulty_levels.get(difficulty, 'medium')}

Requirements:
1. Questions must align with Albanian MASR curriculum for grade {grade}
2. Each question must have 4 options
3. Only one correct answer per question
4. Provide short and encouraging explanations (2-3 sentences)
5. Use examples from Albanian daily life
6. Ensure language is age-appropriate

RETURN ONLY VALID JSON, NO ADDITIONAL TEXT!"""
        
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
        """Parse AI response and create quiz structure"""
        try:
            # Try to extract JSON from response
            response_cleaned = response.strip()
            
            # Remove markdown code blocks if present
            if response_cleaned.startswith("```"):
                response_cleaned = response_cleaned.split("```")[1]
                if response_cleaned.startswith("json"):
                    response_cleaned = response_cleaned[4:]
                response_cleaned = response_cleaned.strip()
            
            quiz_json = json.loads(response_cleaned)
            
            # Create structured quiz
            quiz_id = str(uuid.uuid4())
            
            quiz_data = {
                "quiz_id": quiz_id,
                "module_id": subject.lower(),
                "theme_id": topic.lower().replace(" ", "_"),
                "title_sq": f"{topic} - {difficulty.capitalize()}",
                "title_en": f"{topic} - {difficulty.capitalize()}",
                "difficulty": difficulty,
                "grade": grade,
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "ai_generated": True,
                "questions": quiz_json.get("questions", [])
            }
            
            return quiz_data
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse AI response as JSON: {e}")
            logger.error(f"Response was: {response[:500]}")
            return self._create_fallback_quiz(subject, grade, topic, difficulty, 5, language)
        except Exception as e:
            logger.error(f"Error parsing quiz response: {e}")
            return self._create_fallback_quiz(subject, grade, topic, difficulty, 5, language)
    
    def _create_fallback_quiz(
        self,
        subject: str,
        grade: int,
        topic: str,
        difficulty: str,
        num_questions: int,
        language: str
    ) -> Dict:
        """Create a fallback quiz when AI generation fails"""
        quiz_id = str(uuid.uuid4())
        
        # Generic fallback questions based on subject
        fallback_questions = self._get_fallback_questions(subject, topic, language)
        
        return {
            "quiz_id": quiz_id,
            "module_id": subject.lower(),
            "theme_id": topic.lower().replace(" ", "_"),
            "title_sq": f"{topic} - {difficulty.capitalize()} (Kuiz Bazik)",
            "title_en": f"{topic} - {difficulty.capitalize()} (Basic Quiz)",
            "difficulty": difficulty,
            "grade": grade,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "ai_generated": False,
            "questions": fallback_questions[:num_questions]
        }
    
    def _get_fallback_questions(self, subject: str, topic: str, language: str) -> List[Dict]:
        """Get static fallback questions"""
        if subject.lower() == "math" or subject.lower() == "matematikë":
            return [
                {
                    "question_sq": "Sa është 5 + 3?",
                    "question_en": "What is 5 + 3?",
                    "options": ["6", "7", "8", "9"],
                    "correct_answer": 2,
                    "explanation_sq": "5 + 3 = 8. Shkëlqyer!",
                    "explanation_en": "5 + 3 = 8. Excellent!"
                },
                {
                    "question_sq": "Sa është 10 - 4?",
                    "question_en": "What is 10 - 4?",
                    "options": ["5", "6", "7", "8"],
                    "correct_answer": 1,
                    "explanation_sq": "10 - 4 = 6. Shumë mirë!",
                    "explanation_en": "10 - 4 = 6. Very good!"
                },
                {
                    "question_sq": "Sa është 3 × 4?",
                    "question_en": "What is 3 × 4?",
                    "options": ["10", "11", "12", "13"],
                    "correct_answer": 2,
                    "explanation_sq": "3 × 4 = 12. Perfect!",
                    "explanation_en": "3 × 4 = 12. Perfect!"
                }
            ]
        elif subject.lower() == "science" or subject.lower() == "shkencë":
            return [
                {
                    "question_sq": "Sa planeta ka Sistemi Diellor?",
                    "question_en": "How many planets are in the Solar System?",
                    "options": ["6", "7", "8", "9"],
                    "correct_answer": 2,
                    "explanation_sq": "Sistemi Diellor ka 8 planeta!",
                    "explanation_en": "The Solar System has 8 planets!"
                },
                {
                    "question_sq": "Cila është planeti më i madh?",
                    "question_en": "Which is the largest planet?",
                    "options": ["Toka", "Marsi", "Jupiteri", "Saturni"],
                    "correct_answer": 2,
                    "explanation_sq": "Jupiteri është planeti më i madh!",
                    "explanation_en": "Jupiter is the largest planet!"
                }
            ]
        else:
            return [
                {
                    "question_sq": f"Pyetje për {topic}",
                    "question_en": f"Question about {topic}",
                    "options": ["Opcioni A", "Opcioni B", "Opcioni C", "Opcioni D"],
                    "correct_answer": 0,
                    "explanation_sq": "Shpjegim i shkurtër.",
                    "explanation_en": "Brief explanation."
                }
            ]


class AdaptiveQuizSelector:
    """
    Select appropriate quizzes based on student performance
    Implements adaptive learning similar to Atom Learning
    """
    
    @staticmethod
    async def get_next_quiz_for_student(
        student_history: List[Dict],
        available_quizzes: List[Dict],
        ai_generator: Optional[AIQuizGenerator] = None
    ) -> Dict:
        """
        Select the next best quiz for a student based on their history
        
        Args:
            student_history: List of completed quizzes with scores
            available_quizzes: List of available static quizzes
            ai_generator: Optional AI generator for creating new quizzes
            
        Returns:
            Next quiz (existing or newly generated)
        """
        from adaptive_learning import AdaptiveLearningEngine
        
        engine = AdaptiveLearningEngine()
        
        # Calculate student's current level
        current_level = engine.calculate_student_level(student_history)
        
        # Analyze weak topics
        weak_topics = AdaptiveQuizSelector._identify_weak_topics(student_history)
        
        # Try to find existing quiz matching criteria
        suitable_quiz = AdaptiveQuizSelector._find_suitable_quiz(
            available_quizzes,
            current_level,
            weak_topics
        )
        
        if suitable_quiz:
            return suitable_quiz
        
        # If no suitable quiz found and AI generator available, generate new one
        if ai_generator and weak_topics:
            weakest_topic = weak_topics[0]
            
            # Extract subject and grade from history
            subject = student_history[-1].get("subject", "math") if student_history else "math"
            grade = student_history[-1].get("grade", 4) if student_history else 4
            
            # Generate new quiz
            new_quiz = await ai_generator.generate_quiz(
                subject=subject,
                grade=grade,
                topic=weakest_topic,
                difficulty=current_level,
                num_questions=5
            )
            
            return new_quiz
        
        # Fallback: return first available quiz
        return available_quizzes[0] if available_quizzes else {}
    
    @staticmethod
    def _identify_weak_topics(student_history: List[Dict]) -> List[str]:
        """Identify topics where student is struggling"""
        topic_scores = {}
        
        for quiz in student_history:
            topic = quiz.get("topic", quiz.get("module_id", "unknown"))
            score = quiz.get("score", 0)
            total = quiz.get("total", 1)
            percentage = (score / total) * 100 if total > 0 else 0
            
            if topic not in topic_scores:
                topic_scores[topic] = []
            topic_scores[topic].append(percentage)
        
        # Find topics with average score < 70%
        weak_topics = []
        for topic, scores in topic_scores.items():
            avg_score = sum(scores) / len(scores)
            if avg_score < 70:
                weak_topics.append((topic, avg_score))
        
        # Sort by score (lowest first)
        weak_topics.sort(key=lambda x: x[1])
        
        return [topic for topic, _ in weak_topics]
    
    @staticmethod
    def _find_suitable_quiz(
        available_quizzes: List[Dict],
        target_difficulty: str,
        weak_topics: List[str]
    ) -> Optional[Dict]:
        """Find a quiz matching target difficulty and weak topics"""
        
        # First try: exact difficulty + weak topic
        for quiz in available_quizzes:
            if quiz.get("difficulty") == target_difficulty:
                if quiz.get("module_id") in weak_topics or quiz.get("theme_id") in weak_topics:
                    return quiz
        
        # Second try: any quiz with target difficulty
        for quiz in available_quizzes:
            if quiz.get("difficulty") == target_difficulty:
                return quiz
        
        # No suitable quiz found
        return None
