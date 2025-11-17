"""
Backend API Testing for ALBOT EDU - Age-Group Quiz Filtering
Focus: Testing age-appropriate quiz filtering and quiz generation verification
"""

import requests
import json
import re

# Backend URL
BACKEND_URL = "https://learning-platform-23.preview.emergentagent.com/api"

# Test user
TEST_USER_ID = "test-user-123"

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


def is_preschool_appropriate(quiz):
    """
    Check if a quiz is appropriate for preschool (age 3-5)
    Should NOT contain complex math like 5-digit numbers
    """
    title = quiz.get("title_sq", "") + " " + quiz.get("title_en", "")
    
    # Check for complex math indicators
    complex_indicators = [
        r'\d{5}',  # 5-digit numbers
        r'\d{4}',  # 4-digit numbers
        'multiplication table',
        'division',
        'fractions',
        'decimals',
        'algebra',
        'thyesa',  # fractions in Albanian
        'pjesëtim',  # division in Albanian
        'shumëzim i madh',  # large multiplication
    ]
    
    for indicator in complex_indicators:
        if re.search(indicator, title, re.IGNORECASE):
            return False, f"Contains complex math indicator: {indicator}"
    
    # Check questions for complex numbers
    questions = quiz.get("questions", [])
    for q in questions:
        question_text = q.get("question_sq", "") + " " + q.get("question_en", "")
        # Look for large numbers (4+ digits)
        large_numbers = re.findall(r'\d{4,}', question_text)
        if large_numbers:
            return False, f"Contains large numbers in questions: {large_numbers}"
    
    return True, "Appropriate for preschool"


def test_age_group_filtering(age_group, expected_characteristics):
    """Test quiz filtering for a specific age group"""
    print_test_header(f"Age Group Filtering: {age_group}")
    
    try:
        response = requests.get(
            f"{BACKEND_URL}/quizzes",
            params={"age_group": age_group},
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code != 200:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
        
        quizzes = response.json()
        print_success(f"API endpoint is accessible")
        print_info(f"Number of quizzes returned: {len(quizzes)}")
        
        if len(quizzes) == 0:
            print_error(f"No quizzes returned for age group {age_group}")
            return False
        
        # Check each quiz
        issues = []
        missing_age_group = 0
        missing_grade = 0
        inappropriate_quizzes = []
        
        for i, quiz in enumerate(quizzes):
            quiz_id = quiz.get("id", f"quiz_{i}")
            
            # Check for age_group field
            if "age_group" not in quiz:
                missing_age_group += 1
            
            # Check for grade field
            if "grade" not in quiz:
                missing_grade += 1
            
            # For age 3-5, check if quiz is appropriate
            if age_group == "3-5":
                is_appropriate, reason = is_preschool_appropriate(quiz)
                if not is_appropriate:
                    inappropriate_quizzes.append({
                        "quiz_id": quiz_id,
                        "title": quiz.get("title_sq", "N/A"),
                        "reason": reason
                    })
        
        # Report findings
        if missing_age_group > 0:
            print_warning(f"{missing_age_group}/{len(quizzes)} quizzes missing 'age_group' field")
        else:
            print_success("All quizzes have 'age_group' field")
        
        if missing_grade > 0:
            print_warning(f"{missing_grade}/{len(quizzes)} quizzes missing 'grade' field")
        else:
            print_success("All quizzes have 'grade' field")
        
        # Check for inappropriate content in age 3-5
        if age_group == "3-5":
            if inappropriate_quizzes:
                print_error(f"Found {len(inappropriate_quizzes)} inappropriate quizzes for age 3-5:")
                for quiz_info in inappropriate_quizzes[:5]:  # Show first 5
                    print_error(f"  - {quiz_info['quiz_id']}: {quiz_info['title']}")
                    print_error(f"    Reason: {quiz_info['reason']}")
                return False
            else:
                print_success("All quizzes are appropriate for preschool (no complex math)")
        
        # Display sample quizzes
        print_info(f"\nSample quizzes for age {age_group}:")
        for quiz in quizzes[:3]:
            print_info(f"  - {quiz.get('title_sq', 'N/A')} (Grade: {quiz.get('grade', 'N/A')}, Difficulty: {quiz.get('difficulty', 'N/A')})")
        
        print_success(f"✅ Age group {age_group} filtering test PASSED")
        return True
        
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_quiz_database_verification():
    """Verify total quiz count and structure"""
    print_test_header("Quiz Database Verification")
    
    try:
        response = requests.get(
            f"{BACKEND_URL}/quizzes",
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code != 200:
            print_error(f"API returned error status: {response.status_code}")
            return False
        
        quizzes = response.json()
        total_count = len(quizzes)
        
        print_success(f"API endpoint is accessible")
        print_info(f"Total quizzes in database: {total_count}")
        
        # Check if count is around 116 as expected
        if total_count >= 100:
            print_success(f"Quiz count is adequate ({total_count} quizzes)")
        else:
            print_warning(f"Expected ~116 quizzes, found {total_count}")
        
        # Check quiz structure
        if quizzes:
            sample_quiz = quizzes[0]
            required_fields = ["id", "title_sq", "title_en", "questions", "difficulty"]
            missing_fields = [f for f in required_fields if f not in sample_quiz]
            
            if not missing_fields:
                print_success("Quizzes have proper basic structure")
            else:
                print_error(f"Quizzes missing fields: {missing_fields}")
                return False
            
            # Check for age_group and grade fields
            has_age_group = sum(1 for q in quizzes if "age_group" in q)
            has_grade = sum(1 for q in quizzes if "grade" in q)
            
            print_info(f"Quizzes with age_group field: {has_age_group}/{total_count}")
            print_info(f"Quizzes with grade field: {has_grade}/{total_count}")
            
            if has_age_group > total_count * 0.5:
                print_success("Majority of quizzes have age_group field")
            else:
                print_warning("Many quizzes missing age_group field")
            
            if has_grade > total_count * 0.5:
                print_success("Majority of quizzes have grade field")
            else:
                print_warning("Many quizzes missing grade field")
            
            # Check for AI-generated quizzes
            ai_generated = sum(1 for q in quizzes if q.get("ai_generated"))
            print_info(f"AI-generated quizzes: {ai_generated}/{total_count}")
            
            print_success("✅ Quiz database verification PASSED")
            return True
        else:
            print_error("No quizzes found in database")
            return False
        
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_get_specific_quiz():
    """Test getting a specific quiz by ID"""
    print_test_header("Get Specific Quiz - GET /api/quizzes/{quiz_id}")
    
    try:
        # First get list of quizzes to get a valid ID
        response = requests.get(f"{BACKEND_URL}/quizzes", timeout=15)
        if response.status_code != 200:
            print_error("Failed to get quiz list")
            return False
        
        quizzes = response.json()
        if not quizzes:
            print_error("No quizzes available to test")
            return False
        
        # Test with first quiz
        test_quiz_id = quizzes[0].get("id")
        print_info(f"Testing with quiz ID: {test_quiz_id}")
        
        response = requests.get(
            f"{BACKEND_URL}/quizzes/{test_quiz_id}",
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            quiz = response.json()
            print_success("API endpoint is accessible")
            
            # Verify quiz structure
            if quiz.get("id") == test_quiz_id:
                print_success("Correct quiz returned")
            else:
                print_error("Wrong quiz returned")
                return False
            
            if "questions" in quiz and len(quiz["questions"]) > 0:
                print_success(f"Quiz has {len(quiz['questions'])} questions")
            else:
                print_error("Quiz has no questions")
                return False
            
            print_success("✅ Get specific quiz test PASSED")
            return True
        else:
            print_error(f"API returned error status: {response.status_code}")
            return False
        
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_quiz_submission():
    """Test quiz submission endpoint"""
    print_test_header("Quiz Submission - POST /api/quizzes/submit")
    
    try:
        # First get a quiz to submit
        response = requests.get(f"{BACKEND_URL}/quizzes", timeout=15)
        if response.status_code != 200:
            print_error("Failed to get quiz list")
            return False
        
        quizzes = response.json()
        if not quizzes:
            print_error("No quizzes available to test")
            return False
        
        # Use first quiz
        test_quiz = quizzes[0]
        test_quiz_id = test_quiz.get("id")
        num_questions = len(test_quiz.get("questions", []))
        
        print_info(f"Testing with quiz ID: {test_quiz_id}")
        print_info(f"Number of questions: {num_questions}")
        
        # Create submission with all answers as 0 (first option)
        submission_data = {
            "user_id": TEST_USER_ID,
            "quiz_id": test_quiz_id,
            "answers": [0] * num_questions
        }
        
        response = requests.post(
            f"{BACKEND_URL}/quizzes/submit",
            json=submission_data,
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print_success("API endpoint is accessible")
            
            # Check response structure
            required_fields = ["score", "total", "percentage", "results"]
            missing_fields = [f for f in required_fields if f not in result]
            
            if not missing_fields:
                print_success("Response has all required fields")
                print_info(f"Score: {result['score']}/{result['total']} ({result['percentage']}%)")
                print_info(f"Results: {len(result['results'])} question results")
            else:
                print_error(f"Response missing fields: {missing_fields}")
                return False
            
            print_success("✅ Quiz submission test PASSED")
            return True
        else:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
        
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def run_all_tests():
    """Run all age-group filtering tests"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}ALBOT EDU - Age-Group Quiz Filtering Tests{RESET}")
    print(f"{BLUE}Backend URL: {BACKEND_URL}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    results = {}
    
    # Test age-group filtering for all age groups
    age_groups = [
        ("3-5", "Preschool - simple counting, shapes, colors"),
        ("6-10", "Elementary - basic math and reading"),
        ("11-14", "Middle school - intermediate topics"),
        ("15-18", "High school - advanced topics")
    ]
    
    for age_group, description in age_groups:
        results[f"Age Group {age_group}"] = test_age_group_filtering(age_group, description)
    
    # Test quiz database verification
    results["Quiz Database Verification"] = test_quiz_database_verification()
    
    # Test existing endpoints
    results["Get Specific Quiz"] = test_get_specific_quiz()
    results["Quiz Submission"] = test_quiz_submission()
    
    # Print summary
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}TEST SUMMARY{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        if result:
            print(f"{GREEN}✓ {test_name}: PASSED{RESET}")
        else:
            print(f"{RED}✗ {test_name}: FAILED{RESET}")
    
    print(f"\n{BLUE}Total: {passed}/{total} tests passed{RESET}")
    
    if passed == total:
        print(f"{GREEN}{'='*80}{RESET}")
        print(f"{GREEN}ALL TESTS PASSED! ✅{RESET}")
        print(f"{GREEN}{'='*80}{RESET}")
    else:
        print(f"{RED}{'='*80}{RESET}")
        print(f"{RED}SOME TESTS FAILED! ❌{RESET}")
        print(f"{RED}{'='*80}{RESET}")
    
    return results


if __name__ == "__main__":
    results = run_all_tests()
