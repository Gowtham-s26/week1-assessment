import csv
import json
import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
API_KEY = os.getenv("API_KEY")

# 1. Read employees.csv with csv.DictReader
employees = []
with open("data/employees.csv", mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cleaned = {
            "id": int(row["id"].strip()),
            "name": row["name"].strip(),
            "department": row["department"].strip(),
            "salary": int(row["salary"].strip()),
            "city": row["city"].strip(),
        }
        employees.append(cleaned)

# 2. Write employees.json
with open("data/employees.json", mode="w", encoding="utf-8") as f:
    json.dump(employees, f, indent=2)

# 3. Write high_earners.csv (salary > 50000)
high_earners = [e for e in employees if e["salary"] > 50000]
with open("data/high_earners.csv", mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "department", "salary", "city"])
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)}  High earners: {len(high_earners)}")

# 4. Call JSONPlaceholder API with timeout=5 and handle errors
BASE_URL = "https://jsonplaceholder.typicode.com"
headers = {"X-API-Key": API_KEY} if API_KEY else {}

try:
    resp = requests.get(f"{BASE_URL}/users", headers=headers, timeout=5)
    resp.raise_for_status()
    users = resp.json()

    # Print id, name, email of first 3 users
    for user in users[:3]:
        print(f"{user.get('id')} {user.get('name')} {user.get('email')}")

    # 5. Parse nested JSON fields safely with .get() and save to users.json
    parsed_users = []
    for user in users:
        address = user.get("address", {})
        company = user.get("company", {})
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "zipcode": address.get("zipcode"),
            "company_name": company.get("name"),
        })

    with open("data/users.json", mode="w", encoding="utf-8") as f:
        json.dump(parsed_users, f, indent=2)

except requests.exceptions.Timeout:
    print("Error: Request timed out after 5 seconds.")
except requests.exceptions.ConnectionError:
    print("Error: Network connection failed.")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

# 6. Handle 404 on /users/9999
try:
    resp_404 = requests.get(f"{BASE_URL}/users/9999", timeout=5)
    if resp_404.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        resp_404.raise_for_status()
except requests.exceptions.Timeout:
    print("/users/9999 -> Timeout")
except requests.exceptions.ConnectionError:
    print("/users/9999 -> ConnectionError")