"""
TTRock-Style Timetable Generator for Albanian Schools
Automatically generates UK-style timetables based on curriculum hours
"""
from typing import List, Dict
import uuid
from models_school import TimetableEntry, CURRICULUM_HOURS

# TTRock-Style Time Periods (UK School Model)
TIME_PERIODS = [
    {"period": 0, "name": "Form Time", "time_start": "08:15", "time_end": "08:40"},
    {"period": 1, "name": "Period 1", "time_start": "08:40", "time_end": "09:40"},
    {"period": 2, "name": "Period 2", "time_start": "09:40", "time_end": "10:40"},
    {"period": 3, "name": "Break", "time_start": "10:40", "time_end": "11:00"},
    {"period": 4, "name": "Period 3", "time_start": "11:00", "time_end": "12:00"},
    {"period": 5, "name": "Lunch", "time_start": "12:00", "time_end": "13:00"},
    {"period": 6, "name": "Period 4", "time_start": "13:00", "time_end": "13:30"},
    {"period": 7, "name": "Period 5", "time_start": "13:30", "time_end": "14:30"},
]

# Teaching periods only (excluding Form Time, Break, Lunch)
TEACHING_PERIODS = [1, 2, 4, 6, 7]  # 5 periods per day
DAYS_OF_WEEK = [0, 1, 2, 3, 4]  # Monday to Friday
DAY_NAMES = ["E Hënë", "E Martë", "E Mërkurë", "E Enjte", "E Premte"]

def generate_timetable_for_class(
    class_id: str,
    grade: int,
    teacher_assignments: Dict[str, str] = None
) -> List[TimetableEntry]:
    """
    Generate a complete weekly timetable for a class based on curriculum hours.
    
    Args:
        class_id: The class ID
        grade: Grade level (1-12)
        teacher_assignments: Optional dict mapping subject_id to teacher_id
    
    Returns:
        List of TimetableEntry objects for the entire week
    """
    if grade not in CURRICULUM_HOURS:
        raise ValueError(f"Grade {grade} not found in curriculum hours")
    
    subject_hours = CURRICULUM_HOURS[grade]
    timetable = []
    
    # Create a schedule matrix: 5 days × 5 periods
    total_slots = len(DAYS_OF_WEEK) * len(TEACHING_PERIODS)
    
    # Prepare subject list with repetitions based on hours per week
    subject_list = []
    for subject_id, hours in subject_hours.items():
        subject_list.extend([subject_id] * hours)
    
    # Fill slots
    slot_index = 0
    for day in DAYS_OF_WEEK:
        for period_idx, period in enumerate(TEACHING_PERIODS):
            if slot_index < len(subject_list):
                subject_id = subject_list[slot_index]
                teacher_id = None
                if teacher_assignments and subject_id in teacher_assignments:
                    teacher_id = teacher_assignments[subject_id]
                
                # Get time info
                period_info = next((p for p in TIME_PERIODS if p["period"] == period), None)
                if period_info:
                    entry = TimetableEntry(
                        id=str(uuid.uuid4()),
                        class_id=class_id,
                        subject_id=subject_id,
                        day_of_week=day,
                        period=period,
                        time_start=period_info["time_start"],
                        time_end=period_info["time_end"],
                        teacher_id=teacher_id
                    )
                    timetable.append(entry)
                    slot_index += 1
    
    return timetable

def get_subject_name(subject_id: str, language: str = "sq") -> str:
    """Get localized subject name"""
    subject_names = {
        "math": {"sq": "Matematikë", "en": "Mathematics"},
        "albanian": {"sq": "Gjuha Shqipe", "en": "Albanian Language"},
        "science": {"sq": "Shkenca", "en": "Science"},
        "biology": {"sq": "Biologji", "en": "Biology"},
        "physics": {"sq": "Fizikë", "en": "Physics"},
        "chemistry": {"sq": "Kimi", "en": "Chemistry"},
        "history": {"sq": "Histori", "en": "History"},
        "geography": {"sq": "Gjeografi", "en": "Geography"},
        "english": {"sq": "Anglisht", "en": "English"},
        "art": {"sq": "Art", "en": "Art"},
        "physical_education": {"sq": "Edukim Fizik", "en": "Physical Education"},
        "music": {"sq": "Muzikë", "en": "Music"},
    }
    return subject_names.get(subject_id, {}).get(language, subject_id)

def format_timetable_display(timetable: List[TimetableEntry], language: str = "sq") -> Dict:
    """
    Format timetable for display in frontend.
    
    Returns a structured weekly view.
    """
    weekly_view = {day: [] for day in range(5)}
    
    for entry in timetable:
        weekly_view[entry.day_of_week].append({
            "period": entry.period,
            "time": f"{entry.time_start} - {entry.time_end}",
            "subject": get_subject_name(entry.subject_id, language),
            "subject_id": entry.subject_id,
            "teacher_id": entry.teacher_id
        })
    
    # Sort by period
    for day in weekly_view:
        weekly_view[day].sort(key=lambda x: x["period"])
    
    return {
        "days": [
            {"day_index": i, "day_name": DAY_NAMES[i], "periods": weekly_view[i]}
            for i in range(5)
        ],
        "time_structure": TIME_PERIODS
    }
