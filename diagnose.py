#!/usr/bin/env python3
"""Diagnostic script to test API key and Flask app configuration"""

import os
import sys
from dotenv import load_dotenv
import requests

# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv('WEATHER_API_KEY', 'your_api_key_here').strip()
BASE_URL = "https://api.openweathermap.org/data/2.5"

print("=" * 70)
print("API Key Diagnostic Test")
print("=" * 70)
print()

# Test 1: Check API key loading
print("1. Checking API Key Loading")
print("-" * 70)
print(f"   API Key from .env: {API_KEY[:10]}...{API_KEY[-5:] if len(API_KEY) > 15 else 'NOT SET'}")
print(f"   API Key length: {len(API_KEY)}")
print(f"   API Key valid: {'✅ YES' if API_KEY and API_KEY != 'your_api_key_here' and len(API_KEY) == 32 else '❌ NO'}")
print()

# Test 2: Test API key with simple request
print("2. Testing API Key with OpenWeatherMap")
print("-" * 70)
test_location = "London"
url = f"{BASE_URL}/weather?q={test_location}&appid={API_KEY}&units=metric"
print(f"   Test URL: {url[:80]}...")
print()

try:
    response = requests.get(url, timeout=10)
    print(f"   Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ SUCCESS! Weather for {data['name']}: {data['weather'][0]['description']}")
        print(f"   Temperature: {data['main']['temp']}°C")
    elif response.status_code == 401:
        error_data = response.json()
        print(f"   ❌ 401 UNAUTHORIZED")
        print(f"   Error message: {error_data.get('message', 'Unknown error')}")
        print(f"   Error code: {error_data.get('cod', 'N/A')}")
        print()
        print("   Possible causes:")
        print("   - API key is invalid or incorrect")
        print("   - API key needs activation (wait 10-15 minutes after creation)")
        print("   - API key has been revoked or disabled")
        print("   - Account subscription issue")
    else:
        error_data = response.json()
        print(f"   ❌ ERROR: {response.status_code}")
        print(f"   Response: {error_data}")
except Exception as e:
    print(f"   ❌ EXCEPTION: {str(e)}")
print()

# Test 3: Test with coordinates
print("3. Testing API Key with Coordinates")
print("-" * 70)
test_coords = "-26.083684436940747,28.255734914404005"
lat, lon = test_coords.split(',')
url = f"{BASE_URL}/weather?lat={lat.strip()}&lon={lon.strip()}&appid={API_KEY}&units=metric"
print(f"   Coordinates: {lat.strip()}, {lon.strip()}")
print()

try:
    response = requests.get(url, timeout=10)
    print(f"   Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ SUCCESS! Weather for {data['name']}: {data['weather'][0]['description']}")
        print(f"   Temperature: {data['main']['temp']}°C")
    elif response.status_code == 401:
        error_data = response.json()
        print(f"   ❌ 401 UNAUTHORIZED")
        print(f"   Error message: {error_data.get('message', 'Unknown error')}")
        print(f"   Full error: {error_data}")
    else:
        error_data = response.json()
        print(f"   ❌ ERROR: {response.status_code}")
        print(f"   Response: {error_data}")
except Exception as e:
    print(f"   ❌ EXCEPTION: {str(e)}")
print()

# Test 4: Check .env file directly
print("4. Checking .env File")
print("-" * 70)
try:
    with open('.env', 'r') as f:
        content = f.read()
        lines = content.strip().split('\n')
        for line in lines:
            if 'WEATHER_API_KEY' in line:
                key_part = line.split('=')[1].strip() if '=' in line else 'NOT FOUND'
                print(f"   Line in .env: WEATHER_API_KEY={key_part[:10]}...{key_part[-5:] if len(key_part) > 15 else key_part}")
                print(f"   Length: {len(key_part)}")
                print(f"   Has spaces: {'YES (problem!)' if ' ' in key_part or key_part != key_part.strip() else 'NO (good)'}")
except Exception as e:
    print(f"   ❌ Error reading .env: {str(e)}")
print()

# Summary
print("=" * 70)
print("Summary")
print("=" * 70)
if API_KEY and API_KEY != 'your_api_key_here' and len(API_KEY) == 32:
    print("✅ API Key format looks correct")
    print()
    print("If you're still getting 401 errors:")
    print("1. Make sure you've RESTARTED the Flask app after updating .env")
    print("2. Wait 10-15 minutes if you just created the API key")
    print("3. Check your OpenWeatherMap account at: https://openweathermap.org/api")
    print("4. Verify the API key status shows as 'Active'")
    print("5. Make sure you're using the correct API key from your account")
else:
    print("❌ API Key is not properly configured")
    print("   Please check your .env file")
print("=" * 70)

