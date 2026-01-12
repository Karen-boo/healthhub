import requests

REGISTRY_URL = "http://localhost:8001/api/registry/patients"
HEADERS = {"access-token": "healthhub_secret_token_2026"}

# List of the 20 IDs we seeded
test_ids = [
    "12345678", "87654321", "11223344", "55667788", "99001122",
    "33445566", "77889900", "22334455", "66778899", "10101010",
    "20202020", "30303030", "40404040", "50505050", "60606060",
    "70707070", "80808080", "90909090", "12121212", "13131313"
]

def verify_feature_one():
    print("--- 🛡️ Testing Feature 1: Registry Integration ---")
    
    # 1. Test Security (Should Fail without Token)
    print("Test 1: Security Check (No Token)...", end=" ")
    fail_res = requests.get(f"{REGISTRY_URL}?national_id=12345678")
    if fail_res.status_code == 403:
        print("✅ PASSED (Access Denied)")
    else:
        print("❌ FAILED")

    # 2. Test Data Presence
    print(f"Test 2: Checking for 20 Seeded Patients...", end=" ")
    found_count = 0
    for nid in test_ids:
        res = requests.get(f"{REGISTRY_URL}?national_id={nid}", headers=HEADERS)
        if res.status_code == 200:
            found_count += 1
    
    if found_count >= 20:
        print(f"✅ PASSED (Found {found_count} patients)")
    else:
        print(f"❌ FAILED (Only found {found_count})")

    # 3. Test Data Structure
    print("Test 3: Structure Verification (Samuel Mwangi)...", end=" ")
    res = requests.get(f"{REGISTRY_URL}?national_id=12345678", headers=HEADERS)
    data = res.json()
    required_keys = ["patient_id", "national_id", "first_name", "last_name", "county"]
    if all(key in data for key in required_keys):
        print("✅ PASSED")
    else:
        print("❌ FAILED (Missing keys)")

if __name__ == "__main__":
    try:
        verify_feature_one()
    except Exception as e:
        print(f"\n❌ Error: Could not connect to Registry. Is Docker running? \n{e}")