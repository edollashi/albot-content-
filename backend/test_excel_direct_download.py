"""
Test direct download of Excel file
"""
import requests
import os

BACKEND_URL = os.environ.get('REACT_APP_BACKEND_URL', 'http://localhost:8001')

url = f"{BACKEND_URL}/api/attendance-grades/export/excel/class-2a-teuta"

print(f"Testing: {url}")

response = requests.get(url)

print(f"Status: {response.status_code}")
print(f"Headers: {dict(response.headers)}")
print(f"Content length: {len(response.content)} bytes")

# Save to file
if response.status_code == 200:
    with open('/tmp/direct_download_test.xlsx', 'wb') as f:
        f.write(response.content)
    print(f"✅ File saved to /tmp/direct_download_test.xlsx")
    print(f"📊 Size: {os.path.getsize('/tmp/direct_download_test.xlsx')} bytes")
else:
    print(f"❌ Error: {response.text}")
