import requests

# Check if backend is running
try:
    response = requests.get('http://localhost:8000/')
    print(f"Backend server is running. Status code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Backend server is not accessible: {e}")

# Check if frontend is running (on port 3000 by default for Docusaurus)
try:
    response = requests.get('http://localhost:3000/')
    print(f"Frontend server is running. Status code: {response.status_code}")
except Exception as e:
    print(f"Frontend server is not accessible: {e}")