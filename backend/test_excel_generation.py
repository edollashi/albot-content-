"""
Test Excel generation to ensure it works
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from datetime import datetime, timezone

MONGO_URL = os.environ.get("MONGO_URL")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get('DB_NAME', 'albot_edu')
db = client[DB_NAME]


async def test_excel():
    """Test Excel generation"""
    
    # Get data
    classroom = await db.classes_clean.find_one({"id": "class-2a-teuta"}, {"_id": 0})
    students = await db.users_clean.find(
        {"role": "student", "class_id": "class-2a-teuta"},
        {"_id": 0}
    ).sort("last_name", 1).to_list(1000)
    
    attendance_records = await db.attendance_clean.find(
        {"class_id": "class-2a-teuta"},
        {"_id": 0}
    ).sort("date", -1).to_list(10000)
    
    grade_records = await db.grades_clean.find(
        {"class_id": "class-2a-teuta"},
        {"_id": 0}
    ).sort("date", -1).to_list(10000)
    
    print(f"✅ Classroom: {classroom.get('name')}")
    print(f"✅ Students: {len(students)}")
    print(f"✅ Attendance records: {len(attendance_records)}")
    print(f"✅ Grade records: {len(grade_records)}")
    
    # Create workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Studentët"
    
    # Header
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    
    headers = ["Nr", "Emri", "Mbiemri", "Email"]
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Data
    for row_num, student in enumerate(students, 2):
        ws.cell(row=row_num, column=1, value=row_num-1)
        ws.cell(row=row_num, column=2, value=student.get("first_name", ""))
        ws.cell(row=row_num, column=3, value=student.get("last_name", ""))
        ws.cell(row=row_num, column=4, value=student.get("email", ""))
    
    # Save
    filename = f"/tmp/Test_Klasa_2A_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    wb.save(filename)
    
    print(f"\n✅ Excel u krijua: {filename}")
    print(f"📊 Madhësia: {os.path.getsize(filename)} bytes")
    
    # Try to open and verify
    try:
        from openpyxl import load_workbook
        wb_test = load_workbook(filename)
        print(f"✅ Excel u hap me sukses!")
        print(f"📄 Sheets: {wb_test.sheetnames}")
        ws_test = wb_test.active
        print(f"📊 Rreshta: {ws_test.max_row}, Kolona: {ws_test.max_column}")
        wb_test.close()
    except Exception as e:
        print(f"❌ Gabim në hapje: {e}")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(test_excel())
