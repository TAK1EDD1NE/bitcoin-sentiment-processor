import requests
from config import SUPABASE_URL, SUPABASE_KEY

def save_result(data):
    url = f"{SUPABASE_URL}/rest/v1/tweets"

    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=representation"  # Returns the inserted row
    }
    print(data)
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code >= 300:
        print("Supabase insert failed:", response.text)
        return None
    
    print("Successfully inserted:", response.json())
    return response.json()