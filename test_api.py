#!/usr/bin/env python3
"""Quick test script to verify the API is working"""

from dotenv import load_dotenv
import os
import requests

load_dotenv()

API_KEY = os.getenv('WEATHER_API_KEY', '').strip()
BASE_URL = "http://api.openweathermap.org/data/2.5"

def test_weather_api(location="Miami"):
    """Test the weather API with a location"""
    print(f"Testing weather API for: {location}")
    print(f"API Key: {API_KEY[:10]}...{API_KEY[-5:]} (length: {len(API_KEY)})")
    print()
    
    try:
        url = f"{BASE_URL}/weather?q={location}&appid={API_KEY}&units=metric"
        print(f"Request URL: {url[:80]}...")
        response = requests.get(url, timeout=10)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ SUCCESS!")
            print(f"Location: {data['name']}, {data.get('sys', {}).get('country', '')}")
            print(f"Temperature: {data['main']['temp']}°C")
            print(f"Weather: {data['weather'][0]['description']}")
            return True
        else:
            error_data = response.json()
            print(f"❌ ERROR: {error_data.get('message', 'Unknown error')}")
            print(f"Error Code: {error_data.get('cod', 'N/A')}")
            return False
    except Exception as e:
        print(f"❌ EXCEPTION: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Weather API Test")
    print("=" * 50)
    print()
    
    # Test with Miami
    test_weather_api("Miami")
    print()
    
    # Test with New York
    print("-" * 50)
    test_weather_api("New York")
    print()
    
    print("=" * 50)
    print("Test Complete!")
    print("=" * 50)

