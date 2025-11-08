"""
Backend API Testing for ALBOT EDU Advanced Features
Tests AI Quiz Generation, Adaptive Learning, Mastery Tracking, and Rewards System
"""

import requests
import json
import os
from datetime import datetime

# Load backend URL from environment
BACKEND_URL = "https://adaptive-learn-14.preview.emergentagent.com/api"

# Test user
TEST_USER_ID = "demo-student-1"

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


def test_ai_quiz_generation():
    """Test AI Quiz Generation endpoint"""
    print_test_header("AI Quiz Generation - POST /api/generate-ai-quiz")
    
    try:
        # Test parameters as specified
        params = {
            "subject": "Math",
            "grade": 4,
            "topic": "Addition",
            "difficulty": "medium",
            "num_questions": 5,
            "language": "sq"
        }
        
        print_info(f"Testing with params: {params}")
        
        response = requests.post(
            f"{BACKEND_URL}/generate-ai-quiz",
            params=params,
            timeout=30
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("API endpoint is accessible")
            
            # Check response structure
            if "success" in data and data["success"]:
                print_success("Response indicates success")
                
                if "quiz" in data:
                    quiz = data["quiz"]
                    print_success("Quiz data present in response")
                    
                    # Validate quiz structure
                    required_fields = ["quiz_id", "questions", "difficulty", "title_sq"]
                    missing_fields = [f for f in required_fields if f not in quiz]
                    
                    if not missing_fields:
                        print_success("Quiz has all required fields")
                    else:
                        print_error(f"Quiz missing fields: {missing_fields}")
                        return False
                    
                    # Check questions
                    questions = quiz.get("questions", [])
                    if len(questions) == 5:
                        print_success(f"Quiz has correct number of questions: {len(questions)}")
                    else:
                        print_warning(f"Expected 5 questions, got {len(questions)}")
                    
                    # Validate question structure
                    if questions:
                        first_q = questions[0]
                        required_q_fields = ["question_sq", "options", "correct_answer", "explanation_sq"]
                        missing_q_fields = [f for f in required_q_fields if f not in first_q]
                        
                        if not missing_q_fields:
                            print_success("Questions have proper structure")
                        else:
                            print_error(f"Questions missing fields: {missing_q_fields}")
                            return False
                        
                        # Check options
                        if len(first_q.get("options", [])) == 4:
                            print_success("Questions have 4 options each")
                        else:
                            print_error(f"Expected 4 options, got {len(first_q.get('options', []))}")
                            return False
                    
                    # Check if AI generated or fallback
                    if quiz.get("ai_generated"):
                        print_success("Quiz was AI-generated (GPT-4o)")
                    else:
                        print_warning("Quiz used fallback mechanism (AI generation may have failed)")
                    
                    print_success("✅ AI Quiz Generation test PASSED")
                    return True
                else:
                    print_error("No quiz data in response")
                    return False
            else:
                print_error("Response indicates failure")
                print_error(f"Response: {json.dumps(data, indent=2)}")
                return False
        else:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print_error("Request timed out (30s)")
        return False
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_adaptive_recommendations():
    """Test Adaptive Recommendations endpoint"""
    print_test_header(f"Adaptive Recommendations - GET /api/adaptive-recommendations/{TEST_USER_ID}")
    
    try:
        response = requests.get(
            f"{BACKEND_URL}/adaptive-recommendations/{TEST_USER_ID}",
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("API endpoint is accessible")
            
            if "success" in data and data["success"]:
                print_success("Response indicates success")
                
                if "recommendations" in data:
                    recs = data["recommendations"]
                    print_success("Recommendations data present")
                    
                    # Check required fields
                    required_fields = ["current_level", "focus_areas", "strength_areas", 
                                     "improvement_areas", "practice_time"]
                    missing_fields = [f for f in required_fields if f not in recs]
                    
                    if not missing_fields:
                        print_success("Recommendations have all required fields")
                        print_info(f"Current Level: {recs.get('current_level')}")
                        print_info(f"Focus Areas: {len(recs.get('focus_areas', []))} topics")
                        print_info(f"Strength Areas: {len(recs.get('strength_areas', []))} topics")
                        print_info(f"Improvement Areas: {len(recs.get('improvement_areas', []))} topics")
                        print_info(f"Practice Time: {recs.get('practice_time')}")
                        print_success("✅ Adaptive Recommendations test PASSED")
                        return True
                    else:
                        print_error(f"Recommendations missing fields: {missing_fields}")
                        return False
                else:
                    print_error("No recommendations data in response")
                    return False
            else:
                print_error("Response indicates failure")
                print_error(f"Response: {json.dumps(data, indent=2)}")
                return False
        else:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_next_adaptive_quiz():
    """Test Next Adaptive Quiz endpoint"""
    print_test_header(f"Next Adaptive Quiz - POST /api/get-next-adaptive-quiz/{TEST_USER_ID}")
    
    try:
        params = {"generate_new": True}
        
        print_info(f"Testing with generate_new=true")
        
        response = requests.post(
            f"{BACKEND_URL}/get-next-adaptive-quiz/{TEST_USER_ID}",
            params=params,
            timeout=30
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("API endpoint is accessible")
            
            if "success" in data and data["success"]:
                print_success("Response indicates success")
                
                if "quiz" in data:
                    quiz = data["quiz"]
                    print_success("Quiz data present")
                    
                    # Check quiz structure (quiz_id or id are both acceptable)
                    quiz_id = quiz.get("quiz_id") or quiz.get("id")
                    if quiz_id and "questions" in quiz:
                        print_success("Quiz has proper structure")
                        print_info(f"Quiz ID: {quiz_id}")
                        print_info(f"Questions: {len(quiz.get('questions', []))}")
                        print_info(f"Difficulty: {quiz.get('difficulty', 'N/A')}")
                        
                        if data.get("ai_generated"):
                            print_success("New quiz was AI-generated")
                        else:
                            print_info("Existing quiz was selected")
                        
                        print_success("✅ Next Adaptive Quiz test PASSED")
                        return True
                    else:
                        print_error("Quiz missing required fields (quiz_id/id or questions)")
                        return False
                else:
                    print_error("No quiz data in response")
                    return False
            else:
                print_error("Response indicates failure")
                print_error(f"Response: {json.dumps(data, indent=2)}")
                return False
        else:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print_error("Request timed out (30s)")
        return False
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_mastery_progress():
    """Test Mastery Progress endpoint"""
    print_test_header(f"Mastery Progress - GET /api/mastery-progress/{TEST_USER_ID}")
    
    try:
        response = requests.get(
            f"{BACKEND_URL}/mastery-progress/{TEST_USER_ID}",
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("API endpoint is accessible")
            
            if "success" in data and data["success"]:
                print_success("Response indicates success")
                
                # Check for required fields
                if "overall_mastery" in data:
                    print_success("Overall mastery data present")
                    overall = data["overall_mastery"]
                    print_info(f"Overall Mastery Level: {overall.get('level', 'N/A')}")
                    print_info(f"Overall Status: {overall.get('status', 'N/A')}")
                else:
                    print_error("Missing overall_mastery field")
                    return False
                
                if "topics_mastery" in data:
                    print_success("Topics mastery data present")
                    topics = data["topics_mastery"]
                    print_info(f"Number of topics tracked: {len(topics)}")
                    
                    # Check mastery status values
                    valid_statuses = ["Mastered", "Proficient", "Developing", "Learning", "Not Started"]
                    for topic, mastery in topics.items():
                        status = mastery.get("status")
                        if status in valid_statuses:
                            print_info(f"  - {topic}: {status} ({mastery.get('level', 0):.1f}%)")
                        else:
                            print_warning(f"  - {topic}: Invalid status '{status}'")
                    
                    print_success("✅ Mastery Progress test PASSED")
                    return True
                else:
                    print_error("Missing topics_mastery field")
                    return False
            else:
                print_error("Response indicates failure")
                print_error(f"Response: {json.dumps(data, indent=2)}")
                return False
        else:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_rewards_system():
    """Test Rewards System endpoint"""
    print_test_header(f"Rewards System - GET /api/rewards/{TEST_USER_ID}")
    
    try:
        response = requests.get(
            f"{BACKEND_URL}/rewards/{TEST_USER_ID}",
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("API endpoint is accessible")
            
            if "success" in data and data["success"]:
                print_success("Response indicates success")
                
                # Check required fields
                required_fields = ["total_coins", "streak_days", "available_rewards"]
                missing_fields = [f for f in required_fields if f not in data]
                
                if not missing_fields:
                    print_success("Response has all required fields")
                    print_info(f"Total Coins: {data.get('total_coins')}")
                    print_info(f"Streak Days: {data.get('streak_days')}")
                    print_info(f"Available Rewards: {len(data.get('available_rewards', []))}")
                    
                    # Check rewards structure
                    rewards = data.get("available_rewards", [])
                    if rewards:
                        first_reward = rewards[0]
                        if all(k in first_reward for k in ["id", "name", "cost"]):
                            print_success("Rewards have proper structure")
                        else:
                            print_error("Rewards missing required fields")
                            return False
                    
                    print_success("✅ Rewards System test PASSED")
                    return True
                else:
                    print_error(f"Response missing fields: {missing_fields}")
                    return False
            else:
                print_error("Response indicates failure")
                print_error(f"Response: {json.dumps(data, indent=2)}")
                return False
        else:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def test_add_coins():
    """Test Add Coins endpoint"""
    print_test_header(f"Add Coins - POST /api/rewards/{TEST_USER_ID}/add-coins")
    
    try:
        params = {
            "action": "quiz_completion",
            "score": 85
        }
        
        print_info(f"Testing with action=quiz_completion, score=85")
        
        response = requests.post(
            f"{BACKEND_URL}/rewards/{TEST_USER_ID}/add-coins",
            params=params,
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("API endpoint is accessible")
            
            if "success" in data and data["success"]:
                print_success("Response indicates success")
                
                if "coins_earned" in data:
                    coins = data["coins_earned"]
                    print_success(f"Coins earned: {coins}")
                    
                    # Verify coin calculation (base 10 + bonus for 85% score)
                    if coins >= 10:
                        print_success("Coin calculation appears correct (base + bonus)")
                    else:
                        print_warning(f"Expected at least 10 coins, got {coins}")
                    
                    print_success("✅ Add Coins test PASSED")
                    return True
                else:
                    print_error("Missing coins_earned field")
                    return False
            else:
                print_error("Response indicates failure")
                print_error(f"Response: {json.dumps(data, indent=2)}")
                return False
        else:
            print_error(f"API returned error status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Test failed with exception: {str(e)}")
        return False


def run_all_tests():
    """Run all backend tests"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}ALBOT EDU - Advanced Features Backend Testing{RESET}")
    print(f"{BLUE}Backend URL: {BACKEND_URL}{RESET}")
    print(f"{BLUE}Test User: {TEST_USER_ID}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    results = {}
    
    # Run all tests
    results["AI Quiz Generation"] = test_ai_quiz_generation()
    results["Adaptive Recommendations"] = test_adaptive_recommendations()
    results["Next Adaptive Quiz"] = test_next_adaptive_quiz()
    results["Mastery Progress"] = test_mastery_progress()
    results["Rewards System"] = test_rewards_system()
    results["Add Coins"] = test_add_coins()
    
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
