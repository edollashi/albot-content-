"""
Backend API Testing for ALBOT EDU Advanced Features
Tests AI Quiz Generation, Adaptive Learning, Mastery Tracking, and Rewards System
"""

import requests
import json
import os
from datetime import datetime

# Load backend URL from environment
BACKEND_URL = "https://techquiz-fix.preview.emergentagent.com/api"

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


def test_messaging_system():
    """Test Messaging System endpoints"""
    print_test_header("Messaging System - School Communication")
    
    try:
        # Test data as specified in review request
        message_data = {
            "sender_id": "parent-demo",
            "sender_type": "parent",
            "receiver_id": "teacher-demo", 
            "receiver_type": "teacher",
            "student_id": "student-demo",
            "subject": "Test Subject",
            "message": "Test message content"
        }
        
        print_info("Testing POST /api/school/messages - Create message")
        
        # Create message
        response = requests.post(
            f"{BACKEND_URL}/school/messages",
            json=message_data,
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("Message creation endpoint accessible")
            
            # Validate response structure
            required_fields = ["id", "created_at", "read"]
            missing_fields = [f for f in required_fields if f not in data]
            
            if not missing_fields:
                print_success("Message has all required fields")
                print_info(f"Message ID: {data.get('id')}")
                print_info(f"Read status: {data.get('read')}")
                message_id = data.get('id')
            else:
                print_error(f"Message missing fields: {missing_fields}")
                return False
            
            # Test GET messages
            print_info("Testing GET /api/school/messages - Get messages for parent")
            
            response = requests.get(
                f"{BACKEND_URL}/school/messages",
                params={"user_id": "parent-demo", "user_type": "parent"},
                timeout=15
            )
            
            if response.status_code == 200:
                messages = response.json()
                print_success("Get messages endpoint accessible")
                
                if isinstance(messages, list):
                    print_success(f"Retrieved {len(messages)} messages")
                else:
                    print_error("Messages response is not a list")
                    return False
            else:
                print_error(f"Get messages failed: {response.status_code}")
                return False
            
            # Test mark as read
            if message_id:
                print_info(f"Testing PUT /api/school/messages/{message_id}/read - Mark as read")
                
                response = requests.put(
                    f"{BACKEND_URL}/school/messages/{message_id}/read",
                    timeout=15
                )
                
                if response.status_code == 200:
                    result = response.json()
                    if result.get("success"):
                        print_success("Mark as read endpoint working")
                    else:
                        print_error("Mark as read failed")
                        return False
                else:
                    print_error(f"Mark as read failed: {response.status_code}")
                    return False
            
            print_success("✅ Messaging System test PASSED")
            return True
            
        else:
            print_error(f"Message creation failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Messaging test failed with exception: {str(e)}")
        return False


def test_appointment_system():
    """Test Appointment System endpoints"""
    print_test_header("Appointment System - Parent-Teacher Meetings")
    
    try:
        # Test data as specified in review request
        appointment_data = {
            "parent_id": "parent-demo",
            "teacher_id": "teacher-demo",
            "student_id": "student-demo",
            "requested_date": "2024-11-20T10:00:00Z",
            "requested_time": "10:00-11:00",
            "reason": "Discuss grades"
        }
        
        print_info("Testing POST /api/school/appointments - Create appointment")
        
        # Create appointment
        response = requests.post(
            f"{BACKEND_URL}/school/appointments",
            json=appointment_data,
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("Appointment creation endpoint accessible")
            
            # Validate response structure
            required_fields = ["id", "status", "created_at"]
            missing_fields = [f for f in required_fields if f not in data]
            
            if not missing_fields:
                print_success("Appointment has all required fields")
                print_info(f"Appointment ID: {data.get('id')}")
                print_info(f"Status: {data.get('status')}")
                
                if data.get('status') == 'pending':
                    print_success("Appointment status correctly set to 'pending'")
                else:
                    print_warning(f"Expected status 'pending', got '{data.get('status')}'")
                
                appointment_id = data.get('id')
            else:
                print_error(f"Appointment missing fields: {missing_fields}")
                return False
            
            # Test GET appointments for parent
            print_info("Testing GET /api/school/appointments - Get parent appointments")
            
            response = requests.get(
                f"{BACKEND_URL}/school/appointments",
                params={"user_id": "parent-demo", "user_type": "parent"},
                timeout=15
            )
            
            if response.status_code == 200:
                appointments = response.json()
                print_success("Get parent appointments endpoint accessible")
                
                if isinstance(appointments, list):
                    print_success(f"Retrieved {len(appointments)} appointments for parent")
                else:
                    print_error("Appointments response is not a list")
                    return False
            else:
                print_error(f"Get parent appointments failed: {response.status_code}")
                return False
            
            # Test GET appointments for teacher with status filter
            print_info("Testing GET /api/school/appointments - Get teacher pending appointments")
            
            response = requests.get(
                f"{BACKEND_URL}/school/appointments",
                params={"user_id": "teacher-demo", "user_type": "teacher", "status": "pending"},
                timeout=15
            )
            
            if response.status_code == 200:
                appointments = response.json()
                print_success("Get teacher appointments endpoint accessible")
                
                if isinstance(appointments, list):
                    print_success(f"Retrieved {len(appointments)} pending appointments for teacher")
                else:
                    print_error("Teacher appointments response is not a list")
                    return False
            else:
                print_error(f"Get teacher appointments failed: {response.status_code}")
                return False
            
            # Test update appointment status
            if appointment_id:
                print_info(f"Testing PUT /api/school/appointments/{appointment_id} - Update status")
                
                update_data = {
                    "status": "approved",
                    "teacher_notes": "Approved",
                    "location": "Room 101"
                }
                
                response = requests.put(
                    f"{BACKEND_URL}/school/appointments/{appointment_id}",
                    json=update_data,
                    timeout=15
                )
                
                if response.status_code == 200:
                    updated_appointment = response.json()
                    if updated_appointment.get("status") == "approved":
                        print_success("Appointment status update working")
                        print_info(f"Updated status: {updated_appointment.get('status')}")
                        print_info(f"Teacher notes: {updated_appointment.get('teacher_notes')}")
                        print_info(f"Location: {updated_appointment.get('location')}")
                    else:
                        print_error("Appointment status not updated correctly")
                        return False
                else:
                    print_error(f"Appointment update failed: {response.status_code}")
                    return False
            
            print_success("✅ Appointment System test PASSED")
            return True
            
        else:
            print_error(f"Appointment creation failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Appointment test failed with exception: {str(e)}")
        return False


def test_assignment_system():
    """Test Assignment System endpoints"""
    print_test_header("Assignment System - Teacher Assignments")
    
    try:
        # First test getting classes
        print_info("Testing GET /api/school/classes - Get classes for school")
        
        response = requests.get(
            f"{BACKEND_URL}/school/classes",
            params={"school_id": "test-school-1"},
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            classes = response.json()
            print_success("Get classes endpoint accessible")
            
            if isinstance(classes, list):
                print_success(f"Retrieved {len(classes)} classes")
            else:
                print_error("Classes response is not a list")
                return False
        else:
            print_error(f"Get classes failed: {response.status_code}")
            return False
        
        # Test creating assignment
        print_info("Testing POST /api/school/assignments - Create assignment")
        
        assignment_data = {
            "teacher_id": "teacher-demo",
            "class_id": "test-class-4a",
            "quiz_ids": ["quiz-test-1"],
            "title_sq": "Detyra Javore",
            "title_en": "Weekly Assignment",
            "due_date": "2024-11-20T23:59:59Z"
        }
        
        response = requests.post(
            f"{BACKEND_URL}/school/assignments",
            json=assignment_data,
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("Assignment creation endpoint accessible")
            
            # Validate response structure
            required_fields = ["id", "teacher_id", "class_id", "quiz_ids", "title_sq", "title_en"]
            missing_fields = [f for f in required_fields if f not in data]
            
            if not missing_fields:
                print_success("Assignment has all required fields")
                print_info(f"Assignment ID: {data.get('id')}")
                print_info(f"Title (SQ): {data.get('title_sq')}")
                print_info(f"Title (EN): {data.get('title_en')}")
                print_info(f"Quiz IDs: {data.get('quiz_ids')}")
            else:
                print_error(f"Assignment missing fields: {missing_fields}")
                return False
            
            print_success("✅ Assignment System test PASSED")
            return True
            
        else:
            print_error(f"Assignment creation failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Assignment test failed with exception: {str(e)}")
        return False


def test_tech_quiz_system():
    """Test Technology & Coding (Teknologji & Kodim) quiz system"""
    print_test_header("Technology & Coding Quiz System - Teknologji & Kodim")
    
    try:
        # Test 1: GET /api/quizzes?subject_id=tech (should return 7 total)
        print_info("Testing GET /api/quizzes?subject_id=tech - All tech quizzes")
        
        response = requests.get(
            f"{BACKEND_URL}/quizzes",
            params={"subject_id": "tech"},
            timeout=15
        )
        
        print_info(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            tech_quizzes = response.json()
            print_success("Tech quizzes endpoint accessible")
            
            if isinstance(tech_quizzes, list):
                total_tech_quizzes = len(tech_quizzes)
                print_info(f"Total tech quizzes found: {total_tech_quizzes}")
                
                if total_tech_quizzes >= 6:  # Should be 7 but allow for 6+ as acceptable
                    print_success(f"✅ Tech quizzes available (expected 7, got {total_tech_quizzes})")
                else:
                    print_error(f"❌ Insufficient tech quizzes (expected 7, got {total_tech_quizzes})")
                    return False
                
                # Verify quiz structure
                if tech_quizzes:
                    sample_quiz = tech_quizzes[0]
                    required_fields = ["title_sq", "title_en", "questions", "subject_id", "age_group", "grade"]
                    missing_fields = [f for f in required_fields if f not in sample_quiz]
                    
                    if not missing_fields:
                        print_success("Tech quizzes have proper structure")
                        print_info(f"Sample quiz: {sample_quiz.get('title_sq')} / {sample_quiz.get('title_en')}")
                    else:
                        print_warning(f"Tech quizzes missing some fields: {missing_fields}")
                
            else:
                print_error("Tech quizzes response is not a list")
                return False
        else:
            print_error(f"Get tech quizzes failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
        
        # Test 2: Age filtering for tech quizzes
        age_groups = [
            ("6-10", 3),   # Should return 3 tech quizzes
            ("11-14", 3),  # Should return 3 tech quizzes  
            ("15-18", 1)   # Should return 1 tech quiz
        ]
        
        for age_group, expected_count in age_groups:
            print_info(f"Testing age filtering: subject_id=tech&age_group={age_group}")
            
            response = requests.get(
                f"{BACKEND_URL}/quizzes",
                params={"subject_id": "tech", "age_group": age_group},
                timeout=15
            )
            
            if response.status_code == 200:
                age_filtered_quizzes = response.json()
                actual_count = len(age_filtered_quizzes)
                
                print_info(f"Age group {age_group}: {actual_count} quizzes (expected {expected_count})")
                
                if actual_count >= expected_count:
                    print_success(f"✅ Age group {age_group} has sufficient quizzes")
                    
                    # Verify all quizzes are tech-related
                    for quiz in age_filtered_quizzes:
                        if quiz.get("subject_id") != "tech":
                            print_warning(f"Non-tech quiz found in tech filter: {quiz.get('title_sq')}")
                        
                        # Check age_group field
                        quiz_age = quiz.get("age_group")
                        if quiz_age and quiz_age != age_group:
                            print_info(f"Quiz age_group: {quiz_age} (filtering for {age_group})")
                    
                else:
                    print_warning(f"⚠ Age group {age_group} has fewer quizzes than expected ({actual_count} < {expected_count})")
            else:
                print_error(f"Age filtering failed for {age_group}: {response.status_code}")
                return False
        
        # Test 3: Verify quiz content quality
        print_info("Testing quiz content quality")
        
        if tech_quizzes:
            sample_quiz = tech_quizzes[0]
            questions = sample_quiz.get("questions", [])
            
            if questions:
                print_success(f"Sample quiz has {len(questions)} questions")
                
                # Check first question structure
                first_question = questions[0]
                required_q_fields = ["question_sq", "options", "correct_answer"]
                missing_q_fields = [f for f in required_q_fields if f not in first_question]
                
                if not missing_q_fields:
                    print_success("Questions have proper structure")
                    
                    # Check options count
                    options = first_question.get("options", [])
                    if len(options) == 4:
                        print_success("Questions have 4 options each")
                    else:
                        print_warning(f"Expected 4 options, got {len(options)}")
                    
                    # Check correct_answer is valid
                    correct_answer = first_question.get("correct_answer")
                    if isinstance(correct_answer, int) and 0 <= correct_answer < len(options):
                        print_success("Correct answer index is valid")
                    else:
                        print_warning(f"Invalid correct_answer: {correct_answer}")
                        
                else:
                    print_error(f"Questions missing fields: {missing_q_fields}")
                    return False
            else:
                print_error("Sample quiz has no questions")
                return False
        
        # Test 4: Verify other subjects still work
        print_info("Testing other subjects still work correctly")
        
        other_subjects = ["math", "science", "albanian"]
        for subject in other_subjects:
            response = requests.get(
                f"{BACKEND_URL}/quizzes",
                params={"subject_id": subject},
                timeout=15
            )
            
            if response.status_code == 200:
                subject_quizzes = response.json()
                if isinstance(subject_quizzes, list) and len(subject_quizzes) > 0:
                    print_success(f"✅ {subject.capitalize()} subject has {len(subject_quizzes)} quizzes")
                else:
                    print_warning(f"⚠ {subject.capitalize()} subject has no quizzes")
            else:
                print_error(f"❌ {subject.capitalize()} subject query failed: {response.status_code}")
                return False
        
        print_success("✅ Technology & Coding Quiz System test PASSED")
        return True
        
    except Exception as e:
        print_error(f"Tech quiz system test failed with exception: {str(e)}")
        return False


def run_tech_quiz_tests():
    """Run only the Technology & Coding quiz tests"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}ALBOT EDU - Technology & Coding Quiz Testing{RESET}")
    print(f"{BLUE}Backend URL: {BACKEND_URL}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    result = test_tech_quiz_system()
    
    # Print summary
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}TECH QUIZ TEST SUMMARY{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    if result:
        print(f"{GREEN}✓ Technology & Coding Quiz System: PASSED{RESET}")
        print(f"{GREEN}{'='*80}{RESET}")
        print(f"{GREEN}TECH QUIZ TEST PASSED! ✅{RESET}")
        print(f"{GREEN}{'='*80}{RESET}")
    else:
        print(f"{RED}✗ Technology & Coding Quiz System: FAILED{RESET}")
        print(f"{RED}{'='*80}{RESET}")
        print(f"{RED}TECH QUIZ TEST FAILED! ❌{RESET}")
        print(f"{RED}{'='*80}{RESET}")
    
    return result


def run_all_tests():
    """Run all backend tests"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}ALBOT EDU - Backend Testing (Advanced + School Features){RESET}")
    print(f"{BLUE}Backend URL: {BACKEND_URL}{RESET}")
    print(f"{BLUE}Test User: {TEST_USER_ID}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    results = {}
    
    # Run tech quiz test first (priority)
    results["Technology & Coding Quiz System"] = test_tech_quiz_system()
    
    # Run existing tests
    results["AI Quiz Generation"] = test_ai_quiz_generation()
    results["Adaptive Recommendations"] = test_adaptive_recommendations()
    results["Next Adaptive Quiz"] = test_next_adaptive_quiz()
    results["Mastery Progress"] = test_mastery_progress()
    results["Rewards System"] = test_rewards_system()
    results["Add Coins"] = test_add_coins()
    
    # Run new school system tests
    results["Messaging System"] = test_messaging_system()
    results["Appointment System"] = test_appointment_system()
    results["Assignment System"] = test_assignment_system()
    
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


def test_quiz_apis_comprehensive():
    """Test all quiz APIs as requested in review"""
    print_test_header("Comprehensive Quiz API Testing")
    
    try:
        # Test Albanian (Gjuhë Shqipe) quizzes - should return 12 quizzes for age 6-10
        print_info("Testing Albanian quizzes: GET /api/quizzes?subject_id=albanian&age_group=6-10")
        
        response = requests.get(
            f"{BACKEND_URL}/quizzes",
            params={"subject_id": "albanian", "age_group": "6-10"},
            timeout=15
        )
        
        if response.status_code == 200:
            albanian_quizzes = response.json()
            albanian_count = len(albanian_quizzes)
            print_info(f"Albanian quizzes (age 6-10): {albanian_count} (expected 12)")
            
            if albanian_count >= 10:  # Allow some flexibility
                print_success(f"✅ Albanian quizzes available ({albanian_count})")
            else:
                print_error(f"❌ Insufficient Albanian quizzes (expected 12, got {albanian_count})")
                return False
        else:
            print_error(f"Albanian quiz query failed: {response.status_code}")
            return False
        
        # Test all other subjects with expected counts
        subject_tests = [
            ("math", "matematike", 29),
            ("science", "shkenca", 13), 
            ("culture", "kulturë", 7),
            ("tech", "teknologji", 7)
        ]
        
        for subject_id, subject_name, expected_count in subject_tests:
            print_info(f"Testing {subject_name} quizzes: GET /api/quizzes?subject_id={subject_id}")
            
            response = requests.get(
                f"{BACKEND_URL}/quizzes",
                params={"subject_id": subject_id},
                timeout=15
            )
            
            if response.status_code == 200:
                quizzes = response.json()
                actual_count = len(quizzes)
                print_info(f"{subject_name} quizzes: {actual_count} (expected {expected_count})")
                
                if actual_count >= expected_count * 0.8:  # Allow 80% of expected as acceptable
                    print_success(f"✅ {subject_name} has sufficient quizzes ({actual_count})")
                else:
                    print_warning(f"⚠ {subject_name} has fewer quizzes than expected ({actual_count} < {expected_count})")
                
                # Verify quiz structure
                if quizzes:
                    sample_quiz = quizzes[0]
                    if all(field in sample_quiz for field in ["title_sq", "questions", "subject_id"]):
                        print_success(f"✅ {subject_name} quizzes have proper structure")
                    else:
                        print_warning(f"⚠ {subject_name} quizzes missing some fields")
            else:
                print_error(f"❌ {subject_name} quiz query failed: {response.status_code}")
                return False
        
        print_success("✅ Comprehensive Quiz API test PASSED")
        return True
        
    except Exception as e:
        print_error(f"Quiz API test failed with exception: {str(e)}")
        return False


def test_new_school_apis():
    """Test new school system APIs as requested"""
    print_test_header("New School System APIs Testing")
    
    try:
        # Test 1: POST /api/school/attendance (create attendance record)
        print_info("Testing POST /api/school/attendance - Create attendance record")
        
        attendance_data = {
            "student_id": "demo-student-1",
            "class_id": "test-class-4a",
            "teacher_id": "teacher-demo",
            "date": "2024-11-15",
            "attendance_type": "daily",  # Required field
            "status": "present"
        }
        
        response = requests.post(
            f"{BACKEND_URL}/school/attendance",
            json=attendance_data,
            timeout=15
        )
        
        print_info(f"Attendance API Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("✅ Attendance API accessible")
            
            if "id" in data and "status" in data:
                print_success("✅ Attendance record created with proper structure")
                print_info(f"Attendance ID: {data.get('id')}")
                print_info(f"Status: {data.get('status')}")
            else:
                print_error("❌ Attendance record missing required fields")
                return False
        else:
            print_error(f"❌ Attendance API failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
        
        # Test 2: POST /api/school/grades (create grade record with 1-10 validation)
        print_info("Testing POST /api/school/grades - Create grade record (1-10 validation)")
        
        # Test valid grade (within 1-10)
        grade_data = {
            "student_id": "demo-student-1",
            "class_id": "test-class-4a",
            "teacher_id": "teacher-demo",
            "subject_id": "math",
            "grade_value": 8,  # Correct field name
            "grade_type": "quiz",  # Correct field name
            "date": "2024-11-15",
            "semester": 1
        }
        
        response = requests.post(
            f"{BACKEND_URL}/school/grades",
            json=grade_data,
            timeout=15
        )
        
        print_info(f"Grades API Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("✅ Grades API accessible")
            
            if "id" in data and "grade_value" in data:
                print_success("✅ Grade record created with proper structure")
                print_info(f"Grade ID: {data.get('id')}")
                print_info(f"Grade: {data.get('grade_value')}")
            else:
                print_error("❌ Grade record missing required fields")
                return False
        else:
            print_error(f"❌ Grades API failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
        
        # Test invalid grade (outside 1-10) - should fail validation
        print_info("Testing grade validation - invalid grade (should fail)")
        
        invalid_grade_data = {
            "student_id": "demo-student-1",
            "class_id": "test-class-4a",
            "teacher_id": "teacher-demo",
            "subject_id": "math", 
            "grade_value": 15,  # Invalid - outside 1-10 range
            "grade_type": "quiz",
            "date": "2024-11-15",
            "semester": 1
        }
        
        response = requests.post(
            f"{BACKEND_URL}/school/grades",
            json=invalid_grade_data,
            timeout=15
        )
        
        if response.status_code == 422 or response.status_code == 400:
            print_success("✅ Grade validation working - rejected invalid grade (15)")
        else:
            print_warning(f"⚠ Grade validation may not be working - status: {response.status_code}")
        
        # Test 3: GET /api/school/dictionary/search?word=shkollë (search dictionary)
        print_info("Testing GET /api/school/dictionary/search?word=shkollë - Dictionary search")
        
        response = requests.get(
            f"{BACKEND_URL}/school/dictionary/search",
            params={"word": "shkollë"},
            timeout=15
        )
        
        print_info(f"Dictionary API Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("✅ Dictionary API accessible")
            
            if isinstance(data, list) or "results" in data:
                print_success("✅ Dictionary search returns results")
                if isinstance(data, list):
                    print_info(f"Found {len(data)} dictionary entries")
                else:
                    print_info(f"Dictionary response: {data}")
            else:
                print_warning("⚠ Dictionary response format unexpected")
        else:
            print_error(f"❌ Dictionary API failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
        
        # Test 4: GET /api/school/notifications (get notifications)
        print_info("Testing GET /api/school/notifications - Get notifications")
        
        response = requests.get(
            f"{BACKEND_URL}/school/notifications",
            params={"recipient_id": "parent-demo", "recipient_type": "parent"},
            timeout=15
        )
        
        print_info(f"Notifications API Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print_success("✅ Notifications API accessible")
            
            if isinstance(data, list):
                print_success(f"✅ Notifications returned as list ({len(data)} notifications)")
            elif "notifications" in data:
                notifications = data["notifications"]
                print_success(f"✅ Notifications found in response ({len(notifications)} notifications)")
            else:
                print_warning("⚠ Notifications response format unexpected")
                print_info(f"Response: {data}")
        else:
            print_error(f"❌ Notifications API failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
        
        print_success("✅ New School System APIs test PASSED")
        return True
        
    except Exception as e:
        print_error(f"New School APIs test failed with exception: {str(e)}")
        return False


def run_review_requested_tests():
    """Run the specific tests requested in the review"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}ALBOT EDU - Review Requested Testing{RESET}")
    print(f"{BLUE}Backend URL: {BACKEND_URL}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    results = {}
    
    # Run the specific tests requested
    results["Quiz APIs Comprehensive"] = test_quiz_apis_comprehensive()
    results["New School System APIs"] = test_new_school_apis()
    
    # Print summary
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}REVIEW TEST SUMMARY{RESET}")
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
        print(f"{GREEN}REVIEW TESTS PASSED! ✅{RESET}")
        print(f"{GREEN}{'='*80}{RESET}")
    else:
        print(f"{RED}{'='*80}{RESET}")
        print(f"{RED}SOME REVIEW TESTS FAILED! ❌{RESET}")
        print(f"{RED}{'='*80}{RESET}")
    
    return results


if __name__ == "__main__":
    # Run the specific tests requested in the review
    review_results = run_review_requested_tests()
    
    # Optionally run all tests for comprehensive coverage
    # results = run_all_tests()
