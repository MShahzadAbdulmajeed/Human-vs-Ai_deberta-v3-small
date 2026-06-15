import requests
import json
import jwt
import datetime

url = "http://localhost:8000/predict"
SECRET_KEY = "mysecretkey"

def generate_token():
    payload = {
        "user_id": "test_user",
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token

texts = [
    "That's a very common and smart approach: using Python (Flask/FastAPI) for the complex ML inference and Node.js (Nest.js/Next.js) for the main application logic and front-end. The key is separating these into two independent services (Microservices)."
]

token = generate_token()
headers = {"Authorization": f"Bearer {token}"}

print("Testing with valid token...")
for text in texts:
    payload = {"text": text}
    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Input: {text}")
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        else:
            print(f"Error: {response.text}")
        print("-" * 30)
    except Exception as e:
        print(f"Error: {e}")

print("\nTesting with invalid token...")
try:
    response = requests.post(url, json={"text": "test"}, headers={"Authorization": "Bearer invalid_token"})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")

print("\nTesting without token...")
try:
    response = requests.post(url, json={"text": "test"})
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
