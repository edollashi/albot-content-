"""
Enhanced Lesson Models for ALBOT EDU
Fusion of MyMaths + Atom Learning pedagogies
Supports: Visual animations, Interactive questions, Progress tracking
"""
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
from datetime import datetime, timezone
import uuid


# ============ ENHANCED LESSON SLIDE ============

class InteractiveElement(BaseModel):
    """Interactive element within a slide (drag-drop, visual manipulations, etc.)"""
    model_config = ConfigDict(extra="ignore")
    element_type: str  # "drag_drop", "number_split", "visual_machine", "grid", "loop_card"
    
    # For "number_split" (MyMaths style - splitting 45 into 40+5)
    split_data: Optional[Dict[str, Any]] = None  # {"number": 45, "tens": 40, "ones": 5}
    
    # For "visual_machine" (MyMaths style - machines that process tens and ones)
    machine_data: Optional[Dict[str, Any]] = None  # {"input_tens": 40, "input_ones": 5, ...}
    
    # For "drag_drop" items
    draggable_items: List[Dict[str, str]] = []  # [{"id": "item1", "content": "40", "position": "left"}]
    drop_zones: List[Dict[str, str]] = []  # [{"id": "zone1", "label": "Tens", "accepts": ["item1"]}]
    
    # For "grid" (Atom/MyMaths style)
    grid_data: Optional[Dict[str, Any]] = None  # {"rows": 3, "cols": 3, "values": [[1,2,3],...]}
    
    # For "loop_card" game (MyMaths style)
    loop_cards: List[Dict[str, str]] = []  # [{"question": "5+5", "answer": "10"}]
    reveal_image: Optional[str] = None  # Image URL to reveal gradually
    
    # Animation config
    animation_type: Optional[str] = None  # "fade", "slide", "bounce", "split"
    animation_duration: int = 1000  # milliseconds


class QuestionSlide(BaseModel):
    """Enhanced question slide with multiple interaction types"""
    model_config = ConfigDict(extra="ignore")
    slide_number: int
    question_type: str  # "fill_blank", "multiple_choice", "drag_drop", "sequence", "grid_completion", "visual_split"
    
    # Question text
    question_sq: str
    question_en: str
    
    # Visual elements
    image_url: Optional[str] = None
    diagram_data: Optional[Dict[str, Any]] = None  # JSON for visual diagrams
    
    # Multiple choice options
    options: List[Dict[str, Any]] = []  # [{"id": "A", "text": "10", "image": "url" or None}]
    
    # Fill in the blank
    blanks: List[Dict[str, Any]] = []  # [{"id": "blank1", "position": 5, "answer": "10"}]
    
    # Drag and drop
    interactive_element: Optional[InteractiveElement] = None
    
    # Correct answer(s)
    correct_answer: str  # Single answer or JSON for multiple
    correct_answers: List[str] = []  # For multiple correct answers
    
    # Feedback
    feedback_correct_sq: str = "Shumë mirë! ✅"
    feedback_correct_en: str = "Well done! ✅"
    feedback_incorrect_sq: str = "Jo saktë. Provo përsëri! ❌"
    feedback_incorrect_en: str = "Not quite. Try again! ❌"
    explanation_sq: Optional[str] = None
    explanation_en: Optional[str] = None
    
    # Hints
    hints: List[str] = []  # Progressive hints
    
    # Timing (for Beat the Clock style)
    time_limit: Optional[int] = None  # seconds
    
    # Points/rewards
    points: int = 10  # Base points for correct answer
    time_bonus: bool = False  # Award bonus for speed


class TeachingSlide(BaseModel):
    """Slide for explaining concepts (MyMaths CPA style)"""
    model_config = ConfigDict(extra="ignore")
    slide_number: int
    title_sq: str
    title_en: str
    
    # Content
    content_sq: str  # Explanation text
    content_en: str
    
    # Visual teaching aids
    visual_type: Optional[str] = None  # "number_split", "machine_process", "diagram", "animation"
    visual_data: Optional[Dict[str, Any]] = None
    
    # Step-by-step breakdown
    steps: List[Dict[str, str]] = []  # [{"step_sq": "Ndaj numrin", "step_en": "Split the number", "visual": "..."}]
    
    # Examples
    examples: List[Dict[str, Any]] = []  # [{"problem": "45+52", "solution_steps": [...]}]
    
    # Interactive element for demonstration
    interactive_demo: Optional[InteractiveElement] = None
    
    # Audio narration
    audio_url: Optional[str] = None


class GameSlide(BaseModel):
    """Game-based learning slide (MyMaths themed games)"""
    model_config = ConfigDict(extra="ignore")
    slide_number: int
    game_type: str  # "loop_card", "beat_clock", "themed_quest", "addition_grid", "mars_math"
    
    # Game config
    title_sq: str
    title_en: str
    instructions_sq: str
    instructions_en: str
    
    # Theme
    theme: str  # "space", "mars", "underwater", "forest"
    background_image: Optional[str] = None
    
    # Characters
    characters: List[Dict[str, str]] = []  # [{"name": "Alien Ali", "image": "url", "role": "guide"}]
    
    # Questions/challenges
    challenges: List[QuestionSlide] = []
    
    # Timing
    is_timed: bool = False
    total_time: Optional[int] = None  # seconds
    
    # Rewards
    completion_reward: int = 50  # coins
    perfect_score_bonus: int = 20


# ============ ENHANCED LESSON ============

class EnhancedLesson(BaseModel):
    """Enhanced interactive lesson (MyMaths + Atom fusion)"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    lesson_id: str  # "math_2b_doubles_enhanced"
    
    # Basic info
    subject_id: str
    grade: int
    chapter_number: str
    
    # Titles
    title_sq: str
    title_en: str
    subtitle_sq: Optional[str] = None
    subtitle_en: Optional[str] = None
    
    # Learning objectives (clear goals like Atom)
    objectives_sq: List[str]
    objectives_en: List[str]
    
    # Lesson structure (MyMaths progression: Explain → Practice → Game)
    teaching_slides: List[TeachingSlide] = []  # Explanation phase
    practice_slides: List[QuestionSlide] = []  # Guided practice
    game_slides: List[GameSlide] = []  # Fun reinforcement
    
    # Total counts
    total_slides: int
    total_questions: int
    total_games: int
    
    # Pedagogical approach
    pedagogy_type: str = "CPA"  # "CPA" (Concrete-Pictorial-Abstract) or "Direct"
    scaffolding_level: str = "high"  # "high", "medium", "low"
    
    # Difficulty & pacing
    difficulty: str = "easy"
    estimated_time: int = 20  # minutes
    
    # Visual design
    color_theme: str = "teal"  # MyMaths style: "teal", "orange", "purple"
    use_animations: bool = True
    
    # Progress tracking (Atom style)
    mastery_threshold: int = 80  # % needed to complete
    retry_on_fail: bool = True
    
    # Metadata
    tags: List[str] = []  # ["place_value", "addition", "tens_and_ones"]
    order: int = 1
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# ============ ENHANCED PROGRESS TRACKING ============

class SlideProgress(BaseModel):
    """Progress for a single slide"""
    slide_number: int
    completed: bool = False
    attempts: int = 0
    correct: bool = False
    time_spent: int = 0  # seconds
    answer_given: Optional[str] = None
    hints_used: int = 0


class EnhancedLessonProgress(BaseModel):
    """Detailed progress tracking (Atom Learning style)"""
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    lesson_id: str
    
    # Current state
    current_slide: int = 1
    current_phase: str = "teaching"  # "teaching", "practice", "game"
    
    # Slide-by-slide progress
    slide_progress: List[SlideProgress] = []
    
    # Performance metrics (Atom style)
    total_correct: int = 0
    total_attempted: int = 0
    accuracy_percentage: float = 0.0
    total_time_spent: int = 0  # seconds
    hints_used_total: int = 0
    
    # Completion status
    completed: bool = False
    mastery_achieved: bool = False  # Did they reach mastery threshold?
    
    # Scoring
    points_earned: int = 0
    time_bonus_earned: int = 0
    
    # Timestamps
    started_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: Optional[datetime] = None
    last_activity: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# ============ WEEKLY ACTIVITY SUMMARY (Atom style) ============

class WeeklyActivitySummary(BaseModel):
    """Weekly summary of student activities (Atom Learning dashboard)"""
    user_id: str
    week_start: datetime
    week_end: datetime
    
    # Lessons
    lessons_started: int = 0
    lessons_completed: int = 0
    lessons_in_progress: int = 0
    
    # Performance
    total_questions_answered: int = 0
    total_correct: int = 0
    average_accuracy: float = 0.0
    
    # Time
    total_time_minutes: int = 0
    average_session_minutes: float = 0.0
    
    # Subjects breakdown
    subjects_practiced: Dict[str, int] = {}  # {"math": 5, "albanian": 3}
    
    # Achievements
    new_topics_mastered: List[str] = []
    coins_earned: int = 0
    streak_days: int = 0
    
    # Comparison (Atom style: compare to peers)
    peer_comparison: Optional[Dict[str, Any]] = None  # {"percentile": 75, "average_accuracy": 70}


# ============ STUDENT PERFORMANCE ANALYTICS (for Teacher Dashboard) ============

class StudentPerformanceAnalytics(BaseModel):
    """Detailed analytics for teacher dashboard"""
    student_id: str
    student_name: str
    
    # Overall stats
    total_lessons_completed: int
    total_questions_answered: int
    overall_accuracy: float
    
    # Subject-wise breakdown
    subject_performance: Dict[str, Dict[str, Any]] = {}
    # {"math": {"accuracy": 85, "lessons_done": 10, "time_spent": 300}}
    
    # Strengths and weaknesses
    strong_topics: List[str] = []
    weak_topics: List[str] = []
    
    # Recent activity
    last_activity_date: Optional[datetime] = None
    recent_lessons: List[Dict[str, Any]] = []
    
    # Trends
    accuracy_trend: List[float] = []  # Last 10 activities
    engagement_trend: List[int] = []  # Minutes per week


# ============ EXPORT MODELS ============

class LessonCreate(BaseModel):
    """Model for creating a new lesson"""
    lesson_id: str
    subject_id: str
    grade: int
    chapter_number: str
    title_sq: str
    title_en: str
    objectives_sq: List[str]
    objectives_en: List[str]
    teaching_slides: List[TeachingSlide]
    practice_slides: List[QuestionSlide]
    game_slides: List[GameSlide]


class LessonUpdate(BaseModel):
    """Model for updating lesson"""
    title_sq: Optional[str] = None
    title_en: Optional[str] = None
    objectives_sq: Optional[List[str]] = None
    objectives_en: Optional[List[str]] = None
    difficulty: Optional[str] = None
