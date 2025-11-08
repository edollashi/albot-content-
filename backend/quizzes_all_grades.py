"""
Quiz Collection for All Grades and Subjects
Consolidates all quiz data for easy import
"""

from quizzes_math_grade4 import MATH_GRADE4_UNIT1_QUIZZES
from quizzes_math_grade4_complete import (
    MATH_GRADE4_UNIT1_ADDITIONAL, 
    MATH_GRADE4_UNIT2_QUIZZES,
    MATH_GRADE4_UNIT3_QUIZZES
)
from quizzes_science_grade4 import SCIENCE_GRADE4_QUIZZES
from quizzes_albanian_grade4 import ALBANIAN_GRADE4_QUIZZES
from quizzes_grade5_6 import (
    MATH_GRADE5_QUIZZES,
    MATH_GRADE6_QUIZZES,
    SCIENCE_GRADE5_6_QUIZZES
)
from quizzes_additional import (
    ADDITIONAL_MATH_QUIZZES,
    ADDITIONAL_ALBANIAN_QUIZZES,
    ADDITIONAL_SCIENCE_QUIZZES
)
from quizzes_quick_50 import (
    QUICK_MATH_QUIZZES,
    QUICK_SCIENCE_QUIZZES,
    QUICK_ALBANIAN_QUIZZES
)
from quizzes_culture_tech_diaspora import (
    CULTURE_QUIZZES,
    TECH_QUIZZES,
    DIASPORA_QUIZZES
)
from quizzes_preschool import PRESCHOOL_QUIZZES
from quizzes_diaspora_lessons import DIASPORA_LESSON_QUIZZES

# Combine all quizzes
ALL_QUIZZES = (
    PRESCHOOL_QUIZZES +
    DIASPORA_LESSON_QUIZZES +
    MATH_GRADE4_UNIT1_QUIZZES +
    MATH_GRADE4_UNIT1_ADDITIONAL +
    MATH_GRADE4_UNIT2_QUIZZES +
    MATH_GRADE4_UNIT3_QUIZZES +
    SCIENCE_GRADE4_QUIZZES +
    ALBANIAN_GRADE4_QUIZZES +
    MATH_GRADE5_QUIZZES +
    MATH_GRADE6_QUIZZES +
    SCIENCE_GRADE5_6_QUIZZES +
    ADDITIONAL_MATH_QUIZZES +
    ADDITIONAL_ALBANIAN_QUIZZES +
    ADDITIONAL_SCIENCE_QUIZZES +
    QUICK_MATH_QUIZZES +
    QUICK_SCIENCE_QUIZZES +
    QUICK_ALBANIAN_QUIZZES +
    CULTURE_QUIZZES +
    TECH_QUIZZES +
    DIASPORA_QUIZZES
)

def get_quizzes_by_grade(grade: int):
    """Get all quizzes for a specific grade"""
    # Currently we have Grade 4 quizzes
    if grade == 4:
        return ALL_QUIZZES
    return []

def get_quizzes_by_subject(subject_id: str, grade: int = None):
    """Get quizzes filtered by subject and optionally grade"""
    subject_map = {
        "math": "math_",
        "science": "sci_",
        "albanian": "alb_"
    }
    
    prefix = subject_map.get(subject_id, "")
    filtered = [q for q in ALL_QUIZZES if q["quiz_id"].startswith(prefix)]
    
    if grade:
        filtered = [q for q in filtered if f"_{grade}_" in q["quiz_id"]]
    
    return filtered

def get_quiz_stats():
    """Get statistics about available quizzes"""
    total_quizzes = len(ALL_QUIZZES)
    total_questions = sum(len(q["questions"]) for q in ALL_QUIZZES)
    
    by_subject = {}
    for quiz in ALL_QUIZZES:
        subject = quiz["quiz_id"].split("_")[0]
        if subject not in by_subject:
            by_subject[subject] = {"quizzes": 0, "questions": 0}
        by_subject[subject]["quizzes"] += 1
        by_subject[subject]["questions"] += len(quiz["questions"])
    
    return {
        "total_quizzes": total_quizzes,
        "total_questions": total_questions,
        "by_subject": by_subject
    }
