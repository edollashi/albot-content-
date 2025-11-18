"""
Utility functions for quiz management
"""
import random

def shuffle_question_options(question):
    """
    Shuffle the options array and update correct_answer index accordingly.
    This prevents patterns where the correct answer is always in position A.
    
    Args:
        question: Dictionary with 'options' and 'correct_answer' keys
    
    Returns:
        Modified question dictionary with shuffled options
    """
    if 'options' not in question or 'correct_answer' not in question:
        return question
    
    options = question['options']
    correct_index = question['correct_answer']
    
    # Validate correct_index
    if correct_index < 0 or correct_index >= len(options):
        print(f"⚠️ Warning: Invalid correct_index {correct_index} for question with {len(options)} options")
        return question
    
    # Create pairs of (option, is_correct)
    paired = [(opt, i == correct_index) for i, opt in enumerate(options)]
    
    # Shuffle
    random.shuffle(paired)
    
    # Extract back
    new_options = [opt for opt, _ in paired]
    new_correct_index = next(i for i, (_, is_correct) in enumerate(paired) if is_correct)
    
    question['options'] = new_options
    question['correct_answer'] = new_correct_index
    
    return question


def shuffle_quiz_questions(quiz):
    """
    Shuffle all question options in a quiz.
    
    Args:
        quiz: Quiz dictionary with 'questions' array
    
    Returns:
        Modified quiz dictionary with shuffled question options
    """
    if 'questions' not in quiz:
        return quiz
    
    quiz['questions'] = [shuffle_question_options(q.copy()) for q in quiz['questions']]
    return quiz


def randomize_quiz_answers_on_create(questions):
    """
    Helper function to randomize answers when creating new quizzes.
    Use this when inserting new quizzes to the database.
    
    Args:
        questions: List of question dictionaries
    
    Returns:
        List of questions with randomized answer positions
    """
    return [shuffle_question_options(q) for q in questions]
