import requests
import pandas as pd
import json
from dotenv import load_dotenv
import os

# 1️⃣ Call API
response = requests.get("https://jsonplaceholder.typicode.com/posts")

# 2️⃣ Check status
print("Status Code:", response.status_code)

# 3️⃣ Convert to JSON
data = response.json()

# 4️⃣ Print total posts
print("Total Posts:", len(data))

# 5️⃣ Print first 5 titles
for post in data[:5]:
    print("-", post["title"])

post = data[0]
print(json.dumps(post, indent=2))
load_dotenv()
print("API KEY:", os.getenv("API_KEY"))