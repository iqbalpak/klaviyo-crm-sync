import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("KLAVIYO_API_KEY")

HEADERS = {
    "Authorization": f"Klaviyo-API-Key {api_key}",
    "revision": "2024-10-15",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

# --- Dummy luxury travel customers ---
customers = [
    {"email": "james.hartley@example.com", "first_name": "James", "last_name": "Hartley", "vip_tier": "Platinum", "destination": "Maldives", "travel_date": "2025-08-15", "booking_value": 12500},
    {"email": "sofia.marchetti@example.com", "first_name": "Sofia", "last_name": "Marchetti", "vip_tier": "Gold", "destination": "Santorini", "travel_date": "2025-07-20", "booking_value": 8700},
    {"email": "oliver.chen@example.com", "first_name": "Oliver", "last_name": "Chen", "vip_tier": "Platinum", "destination": "Bora Bora", "travel_date": "2025-09-01", "booking_value": 15200},
    {"email": "amelia.watson@example.com", "first_name": "Amelia", "last_name": "Watson", "vip_tier": "Silver", "destination": "Amalfi Coast", "travel_date": "2025-06-10", "booking_value": 6300},
    {"email": "noah.hassan@example.com", "first_name": "Noah", "last_name": "Hassan", "vip_tier": "Gold", "destination": "Dubai", "travel_date": "2025-10-05", "booking_value": 9800},
]

# --- STEP 1: Push profiles to Klaviyo ---
def push_profile(customer):
    url = "https://a.klaviyo.com/api/profiles/"
    payload = {
        "data": {
            "type": "profile",
            "attributes": {
                "email": customer["email"],
                "first_name": customer["first_name"],
                "last_name": customer["last_name"],
                "properties": {
                    "vip_tier": customer["vip_tier"],
                    "preferred_destination": customer["destination"],
                    "next_travel_date": customer["travel_date"],
                    "total_booking_value": customer["booking_value"]
                }
            }
        }
    }
    response = requests.post(url, json=payload, headers=HEADERS)
    if response.status_code in [200, 201]:
        profile_id = response.json()["data"]["id"]
        print(f"✅ Profile created: {customer['first_name']} {customer['last_name']} (ID: {profile_id})")
        return profile_id
    else:
        print(f"❌ Failed for {customer['email']}: {response.status_code} - {response.text}")
        return None

# --- STEP 2: Track booking event ---
def track_booking_event(customer):
    url = "https://a.klaviyo.com/api/events/"
    payload = {
        "data": {
            "type": "event",
            "attributes": {
                "metric": {
                    "data": {
                        "type": "metric",
                        "attributes": {"name": "Booking Confirmed"}
                    }
                },
                "profile": {
                    "data": {
                        "type": "profile",
                        "attributes": {"email": customer["email"]}
                    }
                },
                "properties": {
                    "destination": customer["destination"],
                    "travel_date": customer["travel_date"],
                    "booking_value": customer["booking_value"],
                    "currency": "USD",
                    "vip_tier": customer["vip_tier"]
                },
                "value": customer["booking_value"]
            }
        }
    }
    response = requests.post(url, json=payload, headers=HEADERS)
    if response.status_code in [200, 201, 202]:
        print(f"🎯 Event tracked: Booking Confirmed for {customer['first_name']} → {customer['destination']}")
    else:
        print(f"❌ Event failed for {customer['email']}: {response.status_code} - {response.text}")

# --- STEP 3: Pull profiles back from Klaviyo (bidirectional) ---
def pull_profiles():
    url = "https://a.klaviyo.com/api/profiles/?page[size]=5"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        profiles = response.json()["data"]
        print(f"\n📥 Pulled {len(profiles)} profiles from Klaviyo:")
        for p in profiles:
            attrs = p["attributes"]
            print(f"   → {attrs.get('first_name')} {attrs.get('last_name')} | {attrs.get('email')}")
    else:
        print(f"❌ Pull failed: {response.status_code} - {response.text}")

# --- RUN ---
print("🚀 Starting Klaviyo Sync Demo\n")
print("📤 Pushing customer profiles...")
for customer in customers:
    push_profile(customer)

print("\n📅 Tracking booking events...")
for customer in customers:
    track_booking_event(customer)

pull_profiles()

print("\n✅ Demo complete! Check your Klaviyo dashboard.")