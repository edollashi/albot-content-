#!/usr/bin/env python3
"""
Test Grade 2 Science Lessons - Enhanced Lessons API
Verification of 3 new interactive Science lessons
"""

import requests
import json

# Backend URL
BACKEND_URL = "https://learning-platform-23.preview.emergentagent.com/api"

# Color codes
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_success(message):
    print(f"{GREEN}✓ {message}{RESET}")

def print_error(message):
    print(f"{RED}✗ {message}{RESET}")

def print_warning(message):
    print(f"{YELLOW}⚠ {message}{RESET}")

def print_info(message):
    print(f"{BLUE}ℹ {message}{RESET}")

def test_science_lessons():
    """Test Grade 2 Science Lessons via Enhanced Lessons API"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}GRADE 2 SCIENCE LESSONS VERIFICATION{RESET}")
    print(f"{BLUE}Testing Enhanced Lessons API for Science Grade 2{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    try:
        # Expected lessons from review request
        expected_lessons = [
            {
                "lesson_id": "science_klasa2_kafshet",
                "title_sq": "Kafshët Rreth Nesh",
                "slides": 12
            },
            {
                "lesson_id": "science_klasa2_bimet", 
                "title_sq": "Bimët Rreth Nesh",
                "slides": 10
            },
            {
                "lesson_id": "science_klasa2_trupi",
                "title_sq": "Trupi Ynë dhe Shqisat", 
                "slides": 12
            }
        ]
        
        # Test 1: GET /api/school/enhanced-lessons?subject_id=science&grade=2
        print_info("Testing GET /api/school/enhanced-lessons?subject_id=science&grade=2")
        
        response = requests.get(
            f"{BACKEND_URL}/school/enhanced-lessons",
            params={"subject_id": "science", "grade": 2},
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            lessons = response.json()
            print_success("Enhanced lessons API accessible")
            
            if isinstance(lessons, list):
                print_info(f"Found {len(lessons)} Science lessons for Grade 2")
                
                if len(lessons) >= 3:
                    print_success(f"✅ Sufficient lessons found ({len(lessons)} >= 3)")
                else:
                    print_error(f"❌ Insufficient lessons (expected 3, got {len(lessons)})")
                    return False
                
                # Check each expected lesson
                found_lessons = []
                total_slides = 0
                
                for expected in expected_lessons:
                    lesson_found = False
                    
                    for lesson in lessons:
                        lesson_id = lesson.get("lesson_id") or lesson.get("id")
                        title_sq = lesson.get("title_sq", "")
                        
                        # Match by lesson_id or title
                        if (lesson_id == expected["lesson_id"] or 
                            expected["lesson_id"] in (lesson_id or "") or
                            expected["title_sq"] in title_sq):
                            
                            lesson_found = True
                            found_lessons.append(lesson)
                            
                            print_success(f"✅ Found: {lesson_id} - {title_sq}")
                            
                            # Verify lesson structure
                            required_fields = ["lesson_id", "title_sq", "subject_id", "grade", "difficulty", "slides"]
                            missing_fields = [f for f in required_fields if f not in lesson]
                            
                            if not missing_fields:
                                print_success(f"   ✅ All required fields present")
                            else:
                                print_error(f"   ❌ Missing fields: {missing_fields}")
                                return False
                            
                            # Verify field values
                            if lesson.get("subject_id") != "science":
                                print_error(f"   ❌ Wrong subject_id: {lesson.get('subject_id')}")
                                return False
                            
                            if lesson.get("grade") != 2:
                                print_error(f"   ❌ Wrong grade: {lesson.get('grade')}")
                                return False
                            
                            if lesson.get("difficulty") != "beginner":
                                print_error(f"   ❌ Wrong difficulty: {lesson.get('difficulty')}")
                                return False
                            
                            # Count slides
                            slides = lesson.get("slides", [])
                            slide_count = len(slides)
                            total_slides += slide_count
                            
                            print_info(f"   Slides: {slide_count} (expected ~{expected['slides']})")
                            
                            # Verify slide types
                            teaching_slides = 0
                            question_slides = 0
                            
                            for slide in slides:
                                slide_type = slide.get("type")
                                
                                if slide_type == "teaching":
                                    teaching_slides += 1
                                    # Check teaching slide structure
                                    if not ("title_sq" in slide and "content_sq" in slide):
                                        print_error(f"   ❌ Teaching slide missing title_sq or content_sq")
                                        return False
                                        
                                elif slide_type == "question":
                                    question_slides += 1
                                    # Check question slide structure
                                    required_q_fields = ["question_sq", "options", "correct_answer"]
                                    missing_q_fields = [f for f in required_q_fields if f not in slide]
                                    
                                    if missing_q_fields:
                                        print_error(f"   ❌ Question slide missing: {missing_q_fields}")
                                        return False
                            
                            print_info(f"   Teaching slides: {teaching_slides}, Question slides: {question_slides}")
                            break
                    
                    if not lesson_found:
                        print_error(f"❌ Missing lesson: {expected['lesson_id']} - {expected['title_sq']}")
                        return False
                
                print_success(f"✅ All 3 expected lessons found")
                print_info(f"Total slides: {total_slides} (expected ~34)")
                
                if total_slides >= 30:
                    print_success(f"✅ Total slide count acceptable: {total_slides}")
                else:
                    print_warning(f"⚠ Lower slide count: {total_slides}")
                
                # Test individual lesson endpoints
                print_info("Testing individual lesson endpoints...")
                
                for lesson in found_lessons:
                    lesson_id = lesson.get("lesson_id") or lesson.get("id")
                    
                    response = requests.get(
                        f"{BACKEND_URL}/school/enhanced-lessons/{lesson_id}",
                        timeout=15
                    )
                    
                    if response.status_code == 200:
                        print_success(f"✅ Individual endpoint works: {lesson_id}")
                    else:
                        print_error(f"❌ Individual endpoint failed: {lesson_id} ({response.status_code})")
                        return False
                
                print_success("✅ Grade 2 Science Lessons verification PASSED")
                return True
                
            else:
                print_error("❌ Response is not a list")
                return False
                
        else:
            print_error(f"❌ API failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"❌ Test failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_science_lessons()
    
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}FINAL RESULT{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    if success:
        print(f"{GREEN}✅ SCIENCE LESSONS TEST PASSED{RESET}")
        print(f"{GREEN}All 3 Science lessons are working correctly{RESET}")
    else:
        print(f"{RED}❌ SCIENCE LESSONS TEST FAILED{RESET}")
        print(f"{RED}Issues found with Science lessons implementation{RESET}")
    
    print(f"{BLUE}{'='*80}{RESET}")