#!/usr/bin/env python3
"""
Fix remaining database hardcoding issues found by deployment agent
"""
import os
import re

# Files that still have hardcoded db names
files_to_fix = [
    'randomize_lesson_answers.py',
    'routes_leaderboard.py',
    'create_more_grade2_quizzes.py',
    'create_grade2_math_quizzes.py',
    'create_grade2_technology_quizzes.py',
    'create_grade2_science_lessons.py',
    'randomize_quiz_answers.py',
    'create_grade2_albanian_content.py',
    'create_grade2_science_quizzes.py',
    'routes_coins_shop.py',
]

fixed_count = 0
error_count = 0

for filename in files_to_fix:
    filepath = f'/app/backend/{filename}'
    
    if not os.path.exists(filepath):
        print(f"⚠️  Skip: {filename} (not found)")
        continue
    
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        
        original_content = content
        
        # Replace all variations of hardcoded db access
        # Pattern 1: db = client.albot_edu
        content = re.sub(
            r'(\s+)db = client\.albot_edu',
            r'\1DB_NAME = os.environ.get("DB_NAME", "albot_edu")\n\1db = client[DB_NAME]',
            content
        )
        
        # Pattern 2: db = client["albot_edu"]
        content = re.sub(
            r'(\s+)db = client\["albot_edu"\]',
            r'\1DB_NAME = os.environ.get("DB_NAME", "albot_edu")\n\1db = client[DB_NAME]',
            content
        )
        
        # Pattern 3: db = client['albot_edu']
        content = re.sub(
            r"(\s+)db = client\['albot_edu'\]",
            r'\1DB_NAME = os.environ.get("DB_NAME", "albot_edu")\n\1db = client[DB_NAME]',
            content
        )
        
        # Only write if changed
        if content != original_content:
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"✅ Fixed: {filename}")
            fixed_count += 1
        else:
            print(f"⏭️  Skip: {filename} (already correct)")
    
    except Exception as e:
        print(f"❌ Error fixing {filename}: {str(e)}")
        error_count += 1

print(f"\n{'='*60}")
print(f"📊 Summary:")
print(f"   ✅ Fixed: {fixed_count} files")
print(f"   ❌ Errors: {error_count} files")
print(f"{'='*60}")
