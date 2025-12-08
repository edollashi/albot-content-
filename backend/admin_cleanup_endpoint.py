"""
Add temporary admin endpoint to cleanup lessons
This will be added to server.py temporarily
"""

cleanup_code = '''
@api_router.post("/admin/cleanup-math-lessons")
async def admin_cleanup_math_lessons():
    """TEMPORARY: Delete duplicate/empty math lessons"""
    try:
        lessons_to_delete = [
            "102005b9-8a87-4561-a978-d55fbb0acfbb",
            "9542d39d-3071-4848-bd82-c65e0e3664b0",
            "3af361c9-178c-4e50-96ad-bc3ab20504f9",
            "33a333ec-e1c5-42cc-8a22-461e39ae1b6c",
            "da81f50d-5a59-4328-b159-a73eabde8b15"
        ]
        
        total_deleted = 0
        for lesson_id in lessons_to_delete:
            for coll in ['curriculum', 'enhanced_lessons', 'lessons']:
                r1 = await db[coll].delete_many({"lesson_id": lesson_id})
                r2 = await db[coll].delete_many({"id": lesson_id})
                total_deleted += r1.deleted_count + r2.deleted_count
        
        return {"success": True, "deleted": total_deleted}
    except Exception as e:
        return {"success": False, "error": str(e)}
'''

print("Add this code to server.py after line 1370 (before @app.on_event):")
print(cleanup_code)
