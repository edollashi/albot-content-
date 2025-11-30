#!/usr/bin/env python3
"""
Migration Script: Update Albanian Lessons with Missing Fields
This script runs on startup to ensure lessons have all required fields
"""
import os
from pymongo import MongoClient

def run_migration():
    """Update Albanian lessons with estimated_time and total_questions"""
    try:
        mongo_url = os.environ.get('MONGO_URL')
        if not mongo_url:
            print("⚠️  MONGO_URL not found, skipping migration")
            return
        
        client = MongoClient(mongo_url, serverSelectionTimeoutMS=5000)
        db = client['albot_edu']
        
        print("🔄 Running migration: Update Albanian Lessons")
        
        # Define lesson configurations
        lesson_configs = {
            "Alfabeti dhe Tingujt": {"duration": 15, "questions": 2, "difficulty": "easy"},
            "Leximi me Kuptim": {"duration": 12, "questions": 2, "difficulty": "easy"},
            "Shkrimi i Drejtë": {"duration": 12, "questions": 1, "difficulty": "easy"},
            "Gramatika Themelore": {"duration": 18, "questions": 2, "difficulty": "medium"},
            "Letërsia për Fëmijë": {"duration": 15, "questions": 2, "difficulty": "easy"}
        }
        
        updated_count = 0
        
        for title, config in lesson_configs.items():
            # Check if lesson exists and needs update
            lesson = db.curriculum.find_one({"subject_id": "albanian", "title": title})
            
            if lesson:
                # Only update if fields are missing
                update_needed = False
                update_fields = {}
                
                if 'estimated_time' not in lesson or lesson.get('estimated_time') is None:
                    update_fields['estimated_time'] = config['duration']
                    update_needed = True
                
                if 'total_questions' not in lesson or lesson.get('total_questions') is None:
                    update_fields['total_questions'] = config['questions']
                    update_needed = True
                
                if 'duration' not in lesson:
                    update_fields['duration'] = config['duration']
                    update_needed = True
                
                if 'difficulty' not in lesson:
                    update_fields['difficulty'] = config['difficulty']
                    update_needed = True
                
                if 'grade_level' not in lesson:
                    update_fields['grade_level'] = 2
                    update_needed = True
                
                if update_needed:
                    result = db.curriculum.update_one(
                        {"_id": lesson["_id"]},
                        {"$set": update_fields}
                    )
                    if result.modified_count > 0:
                        updated_count += 1
                        print(f"  ✅ Updated: {title}")
        
        if updated_count > 0:
            print(f"✅ Migration complete: {updated_count} lessons updated")
        else:
            print("✅ Migration complete: All lessons already up to date")
        
        client.close()
        
    except Exception as e:
        print(f"⚠️  Migration error (non-fatal): {e}")
        # Don't raise - migrations should not block app startup

if __name__ == "__main__":
    run_migration()
