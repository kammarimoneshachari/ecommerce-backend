import requests

# Step 1: Login and get token
token_url = "http://127.0.0.1:8000/api/token/"
credentials = {
    "username": "monesh",
    "password": "Meghana@123"
}

token_response = requests.post(token_url, json=credentials)
if token_response.status_code == 200:
    access_token = token_response.json().get("access")
    print("✅ Login successful.")
else:
    print("❌ Login failed:", token_response.text)
    exit()

# Step 2: Access orders
orders_url = "http://127.0.0.1:8000/api/orders/"
headers = {
    "Authorization": f"Bearer {access_token}"
}

orders_response = requests.get(orders_url, headers=headers)
print("\n📦 Orders Response:")
print("Status Code:", orders_response.status_code)
print("Response:", orders_response.json())
