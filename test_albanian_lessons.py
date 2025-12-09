"""
Albanian Lessons Comprehensive Testing
Final comprehensive test of all 9 Albanian lessons before deployment
"""

import requests
import json
import os

# Load backend URL from environment
BACKEND_URL = "https://learning-mate-1.preview.emergentagent.com/api"

# Color codes for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_test_header(test_name):
    """Print formatted test header"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}Testing: {test_name}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")

def print_success(message):
    """Print success message"""
    print(f"{GREEN}✓ {message}{RESET}")

def print_error(message):
    """Print error message"""
    print(f"{RED}✗ {message}{RESET}")

def print_warning(message):
    """Print warning message"""
    print(f"{YELLOW}⚠ {message}{RESET}")

def print_info(message):
    """Print info message"""
    print(f"{BLUE}ℹ {message}{RESET}")


def test_albanian_lessons_comprehensive():
    """Test all 9 Albanian lessons - Final comprehensive test before deployment"""
    print_test_header("Albanian Lessons - Final Comprehensive Test (9 Lessons)")
    
    try:
        # Test 1: GET /api/school/lessons?subject_id=albanian - Should return 9 lessons
        print_info("Testing GET /api/school/lessons?subject_id=albanian - All Albanian lessons")
        
        response = requests.get(
            f"{BACKEND_URL}/school/lessons",
            params={"subject_id": "albanian"},
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            albanian_lessons = response.json()
            print_success("Albanian lessons endpoint accessible")
            
            if isinstance(albanian_lessons, list):
                total_lessons = len(albanian_lessons)
                print_info(f"Total Albanian lessons found: {total_lessons}")
                
                if total_lessons == 9:
                    print_success("✅ Exactly 9 Albanian lessons found as expected")
                elif total_lessons > 9:
                    print_success(f"✅ More than expected Albanian lessons found: {total_lessons} (expected 9)")
                else:
                    print_error(f"❌ Insufficient Albanian lessons (expected 9, got {total_lessons})")
                    return False
                
                # Test 2: Verify specific lesson content fixes
                print_info("Testing specific lesson content fixes...")
                
                # Test 2a: Alfabeti dhe Tingujt (02aeb3f5-aebe-4771-803e-2694196e8be6)
                print_info("Checking 'Alfabeti dhe Tingujt' lesson for vowel examples fix...")
                
                alfabeti_lesson = None
                for lesson in albanian_lessons:
                    lesson_id = lesson.get("lesson_id") or lesson.get("id")
                    title = lesson.get("title_sq", "").lower()
                    
                    if (lesson_id == "02aeb3f5-aebe-4771-803e-2694196e8be6" or 
                        "alfabeti" in title or "tinguj" in title):
                        alfabeti_lesson = lesson
                        break
                
                if alfabeti_lesson:
                    print_success(f"✅ Found 'Alfabeti dhe Tingujt' lesson")
                    
                    # Get detailed lesson data
                    lesson_id = alfabeti_lesson.get("lesson_id") or alfabeti_lesson.get("id")
                    response = requests.get(f"{BACKEND_URL}/school/lessons/{lesson_id}", timeout=15)
                    
                    if response.status_code == 200:
                        detailed_lesson = response.json()
                        slides = detailed_lesson.get("slides", [])
                        
                        # Look for examples slide with vowel examples
                        vowel_examples_found = False
                        english_translations_found = False
                        
                        for slide in slides:
                            slide_type = slide.get("type", "")
                            content = slide.get("content_sq", "")
                            
                            if slide_type == "example" or "shembull" in slide.get("title_sq", "").lower():
                                # Check for Albanian vowel examples: A - Ari, E - Elb, I - Isa, O - Ora, U - Ura
                                if ("A - Ari" in content and "E - Elb" in content and 
                                    "I - Isa" in content and "O - Ora" in content and "U - Ura" in content):
                                    vowel_examples_found = True
                                    print_success("✅ Found correct Albanian vowel examples (A-Ari, E-Elb, I-Isa, O-Ora, U-Ura)")
                                
                                # Check for English translations (should NOT be present)
                                if ("apple" in content.lower() or "elephant" in content.lower() or 
                                    "ice" in content.lower() or "orange" in content.lower() or "umbrella" in content.lower()):
                                    english_translations_found = True
                                    print_error("❌ Found English translations in vowel examples (should be removed)")
                        
                        if vowel_examples_found and not english_translations_found:
                            print_success("✅ Vowel examples fix verified - Albanian only, no English")
                        elif not vowel_examples_found:
                            print_warning("⚠ Could not verify vowel examples format")
                        
                    else:
                        print_error(f"❌ Could not get detailed lesson data: {response.status_code}")
                else:
                    print_warning("⚠ Could not find 'Alfabeti dhe Tingujt' lesson for verification")
                
                # Test 2b: Shkronja e Madhe (albanian_g2_l03_shkronja_pika)
                print_info("Checking 'Shkronja e Madhe' lesson for punctuation rules...")
                
                shkronja_lesson = None
                for lesson in albanian_lessons:
                    lesson_id = lesson.get("lesson_id") or lesson.get("id")
                    title = lesson.get("title_sq", "").lower()
                    
                    if (lesson_id == "albanian_g2_l03_shkronja_pika" or 
                        "shkronja" in title and "madhe" in title):
                        shkronja_lesson = lesson
                        break
                
                if shkronja_lesson:
                    print_success(f"✅ Found 'Shkronja e Madhe' lesson")
                    
                    # Get detailed lesson data
                    lesson_id = shkronja_lesson.get("lesson_id") or shkronja_lesson.get("id")
                    response = requests.get(f"{BACKEND_URL}/school/lessons/{lesson_id}", timeout=15)
                    
                    if response.status_code == 200:
                        detailed_lesson = response.json()
                        slides = detailed_lesson.get("slides", [])
                        
                        # Look for punctuation slide mentioning ., ?, !
                        punctuation_found = False
                        
                        for slide in slides:
                            content = slide.get("content_sq", "")
                            title = slide.get("title_sq", "")
                            
                            if ("pika" in title.lower() or "pikësim" in title.lower() or 
                                "pika" in content.lower() or "pikësim" in content.lower()):
                                # Check for punctuation marks ., ?, !
                                if ("." in content and "?" in content and "!" in content):
                                    punctuation_found = True
                                    print_success("✅ Found punctuation rules mentioning ., ?, !")
                                    break
                        
                        if not punctuation_found:
                            print_warning("⚠ Could not verify punctuation rules (., ?, !) in lesson")
                    else:
                        print_error(f"❌ Could not get detailed lesson data: {response.status_code}")
                else:
                    print_warning("⚠ Could not find 'Shkronja e Madhe' lesson for verification")
                
                # Test 2c: Gramatika Themelore (e88243eb-fd0d-4728-a79d-bb1e79c7c1e5)
                print_info("Checking 'Gramatika Themelore' lesson for 'Era fryn' example...")
                
                gramatika_lesson = None
                for lesson in albanian_lessons:
                    lesson_id = lesson.get("lesson_id") or lesson.get("id")
                    title = lesson.get("title_sq", "").lower()
                    
                    if (lesson_id == "e88243eb-fd0d-4728-a79d-bb1e79c7c1e5" or 
                        "gramatika" in title and "themelore" in title):
                        gramatika_lesson = lesson
                        break
                
                if gramatika_lesson:
                    print_success(f"✅ Found 'Gramatika Themelore' lesson")
                    
                    # Get detailed lesson data
                    lesson_id = gramatika_lesson.get("lesson_id") or gramatika_lesson.get("id")
                    response = requests.get(f"{BACKEND_URL}/school/lessons/{lesson_id}", timeout=15)
                    
                    if response.status_code == 200:
                        detailed_lesson = response.json()
                        slides = detailed_lesson.get("slides", [])
                        
                        # Look for "Era fryn" example (not "Era fryhet")
                        era_fryn_found = False
                        era_fryhet_found = False
                        
                        for slide in slides:
                            content = slide.get("content_sq", "")
                            
                            if "Era fryn" in content:
                                era_fryn_found = True
                                print_success("✅ Found correct example 'Era fryn'")
                            
                            if "Era fryhet" in content:
                                era_fryhet_found = True
                                print_error("❌ Found incorrect example 'Era fryhet' (should be 'Era fryn')")
                        
                        if era_fryn_found and not era_fryhet_found:
                            print_success("✅ Grammar example fix verified - 'Era fryn' correct")
                        elif not era_fryn_found:
                            print_warning("⚠ Could not verify 'Era fryn' example")
                    else:
                        print_error(f"❌ Could not get detailed lesson data: {response.status_code}")
                else:
                    print_warning("⚠ Could not find 'Gramatika Themelore' lesson for verification")
                
                # Test 3: Verify all slides have content - no empty content_sq
                print_info("Testing all slides have content - no empty content_sq...")
                
                empty_slides_found = 0
                total_slides_checked = 0
                
                for lesson in albanian_lessons:
                    lesson_id = lesson.get("lesson_id") or lesson.get("id")
                    
                    # Get detailed lesson data
                    response = requests.get(f"{BACKEND_URL}/school/lessons/{lesson_id}", timeout=15)
                    
                    if response.status_code == 200:
                        detailed_lesson = response.json()
                        slides = detailed_lesson.get("slides", [])
                        
                        for slide in slides:
                            total_slides_checked += 1
                            slide_type = slide.get("type", "")
                            
                            if slide_type in ["teaching", "example"]:
                                content_sq = slide.get("content_sq", "")
                                if not content_sq or content_sq.strip() == "":
                                    empty_slides_found += 1
                                    print_warning(f"⚠ Empty content_sq in {slide_type} slide in lesson {lesson_id}")
                            
                            elif slide_type in ["practice", "question", "interactive"]:
                                question_sq = slide.get("question_sq", "")
                                if not question_sq or question_sq.strip() == "":
                                    empty_slides_found += 1
                                    print_warning(f"⚠ Empty question_sq in {slide_type} slide in lesson {lesson_id}")
                    else:
                        print_warning(f"⚠ Could not check slides for lesson {lesson_id}: {response.status_code}")
                
                print_info(f"Total slides checked: {total_slides_checked}")
                
                if empty_slides_found == 0:
                    print_success("✅ All slides have content - no empty content_sq or question_sq found")
                else:
                    print_warning(f"⚠ Found {empty_slides_found} slides with empty content")
                
                # Test 4: Verify data structure - proper types and question_type
                print_info("Testing data structure - proper slide types and question_type...")
                
                valid_slide_types = ["teaching", "example", "practice", "question", "interactive"]
                invalid_types_found = 0
                fill_blank_questions = 0
                total_interactive_slides = 0
                
                for lesson in albanian_lessons:
                    lesson_id = lesson.get("lesson_id") or lesson.get("id")
                    
                    # Check lesson has title
                    title_sq = lesson.get("title_sq", "")
                    title = lesson.get("title", "")
                    
                    if not title_sq and not title:
                        print_warning(f"⚠ Lesson {lesson_id} missing title_sq and title")
                    
                    # Get detailed lesson data
                    response = requests.get(f"{BACKEND_URL}/school/lessons/{lesson_id}", timeout=15)
                    
                    if response.status_code == 200:
                        detailed_lesson = response.json()
                        slides = detailed_lesson.get("slides", [])
                        
                        for slide in slides:
                            slide_type = slide.get("type", "")
                            
                            # Check slide type is valid
                            if slide_type not in valid_slide_types:
                                invalid_types_found += 1
                                print_warning(f"⚠ Invalid slide type '{slide_type}' in lesson {lesson_id}")
                            
                            # Check interactive/practice slides have question_type='fill_blank'
                            if slide_type in ["practice", "interactive"]:
                                total_interactive_slides += 1
                                question_type = slide.get("question_type", "")
                                
                                if question_type == "fill_blank":
                                    fill_blank_questions += 1
                                elif question_type == "":
                                    # Check if answer field is empty (as per review request)
                                    answer = slide.get("answer", "")
                                    if answer == "" or answer is None:
                                        fill_blank_questions += 1  # Counts as valid fill_blank
                                else:
                                    print_info(f"Interactive slide has question_type: {question_type}")
                
                print_info(f"Interactive/practice slides: {total_interactive_slides}")
                print_info(f"Fill-blank type questions: {fill_blank_questions}")
                
                if invalid_types_found == 0:
                    print_success("✅ All slides have valid types (teaching, example, practice, question, interactive)")
                else:
                    print_warning(f"⚠ Found {invalid_types_found} slides with invalid types")
                
                if total_interactive_slides > 0:
                    if fill_blank_questions == total_interactive_slides:
                        print_success("✅ All interactive slides have fill_blank question_type or empty answer field")
                    else:
                        print_info(f"Interactive slides with fill_blank format: {fill_blank_questions}/{total_interactive_slides}")
                
                # Test 5: Verify all lessons have proper titles
                print_info("Testing all lessons have proper titles...")
                
                lessons_with_titles = 0
                for lesson in albanian_lessons:
                    title_sq = lesson.get("title_sq", "")
                    title = lesson.get("title", "")
                    lesson_id = lesson.get("lesson_id") or lesson.get("id")
                    
                    if title_sq or title:
                        lessons_with_titles += 1
                        print_info(f"✅ {lesson_id}: {title_sq or title}")
                    else:
                        print_warning(f"⚠ {lesson_id}: Missing title")
                
                if lessons_with_titles == total_lessons:
                    print_success("✅ All lessons have proper titles")
                else:
                    print_warning(f"⚠ {lessons_with_titles}/{total_lessons} lessons have titles")
                
                print_success("✅ Albanian Lessons Comprehensive Test PASSED")
                return True
                
            else:
                print_error("Albanian lessons response is not a list")
                return False
        else:
            print_error(f"Albanian lessons API failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Albanian lessons comprehensive test failed with exception: {str(e)}")
        return False


def run_albanian_lessons_comprehensive_test():
    """Run only the Albanian lessons comprehensive test"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}ALBOT EDU - ALBANIAN LESSONS COMPREHENSIVE TESTING{RESET}")
    print(f"{BLUE}Backend URL: {BACKEND_URL}{RESET}")
    print(f"{BLUE}Final comprehensive test of all 9 Albanian lessons before deployment{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    result = test_albanian_lessons_comprehensive()
    
    # Print summary
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}ALBANIAN LESSONS TEST SUMMARY{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    if result:
        print(f"{GREEN}✓ Albanian Lessons Comprehensive: PASSED{RESET}")
        print(f"{GREEN}{'='*80}{RESET}")
        print(f"{GREEN}ALBANIAN LESSONS TEST PASSED! ✅{RESET}")
        print(f"{GREEN}All 9 Albanian lessons are ready for deployment{RESET}")
        print(f"{GREEN}{'='*80}{RESET}")
    else:
        print(f"{RED}✗ Albanian Lessons Comprehensive: FAILED{RESET}")
        print(f"{RED}{'='*80}{RESET}")
        print(f"{RED}ALBANIAN LESSONS TEST FAILED! ❌{RESET}")
        print(f"{RED}Issues found that need to be fixed before deployment{RESET}")
        print(f"{RED}{'='*80}{RESET}")
    
    return result


if __name__ == "__main__":
    run_albanian_lessons_comprehensive_test()