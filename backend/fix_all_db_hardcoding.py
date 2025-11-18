#!/usr/bin/env python3
"""
Script to fix database name hardcoding in all backend utility scripts.
Replaces hardcoded 'albot_edu' with os.environ.get('DB_NAME', 'albot_edu')
"""
import os
import re

# List of files to fix
utility_files = [
    'populate_enhanced_avatars.py',
    'generate_lessons_from_book.py',
    'populate_diaspora_history.py',
    'create_all_parents.py',
    'add_traditional_avatars.py',
    'create_quality_lessons.py',
    'fix_lesson_randomize.py',
    'create_albanian_quizzes.py',
    'fix_all_issues.py',
    'expand_dictionary.py',
    'add_real_students.py',
    'populate_clean_data.py',
    'fix_albanian_quiz_explanations.py',
    'create_grade2_curriculum_lessons.py',
    'create_grade2_curriculum.py',
    'create_more_grade2_science_quizzes.py',
    'create_more_grade2_math_quizzes.py',
    'fix_lesson_fields.py',
    'expand_dictionary_full.py',
    'test_excel_generation.py',
    'create_demo_data.py',
    'update_passwords.py',
    'clean_keep_only_robots.py',
    'create_5_new_lessons.py',
    'generate_all_grade2_lessons.py',
    'create_harder_questions.py',
    'create_grade2_english_culture_quizzes.py',
    'create_robot_avatars.py',
]

patterns = [
    (r"db = client\['albot_edu'\]", "DB_NAME = os.environ.get('DB_NAME', 'albot_edu')\ndb = client[DB_NAME]"),
    (r'db = client\["albot_edu"\]', "DB_NAME = os.environ.get('DB_NAME', 'albot_edu')\ndb = client[DB_NAME]"),
    (r'db = client\.albot_edu', "DB_NAME = os.environ.get('DB_NAME', 'albot_edu')\ndb = client[DB_NAME]"),
]

fixed_count = 0
error_count = 0

for filename in utility_files:
    filepath = f'/app/backend/{filename}'
    
    if not os.path.exists(filepath):
        print(f"⚠️  Skip: {filename} (not found)")
        continue
    
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        
        original_content = content
        
        # Apply all patterns
        for pattern, replacement in patterns:
            content = re.sub(pattern, replacement, content)
        
        # Only write if changed
        if content != original_content:
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"✅ Fixed: {filename}")
            fixed_count += 1
        else:
            print(f"⏭️  Skip: {filename} (already correct or no match)")
    
    except Exception as e:
        print(f"❌ Error fixing {filename}: {str(e)}")
        error_count += 1

print(f"\n{'='*60}")
print(f"📊 Summary:")
print(f"   ✅ Fixed: {fixed_count} files")
print(f"   ❌ Errors: {error_count} files")
print(f"   Total processed: {len(utility_files)} files")
print(f"{'='*60}")
