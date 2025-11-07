#!/usr/bin/env python3
"""Test the Flask API endpoint directly"""

import requests
import json

def test_flask_endpoint(base_url="http://localhost:5000", location="-26.083684436940747,28.255734914404005"):
    """Test the Flask weather endpoint"""
    print("=" * 60)
    print("Testing Flask Weather Endpoint")
    print("=" * 60)
    print(f"Base URL: {base_url}")
    print(f"Location: {location}")
    print()
    
    try:
        url = f"{base_url}/api/weather?location={location}"
        print(f"Request URL: {url}")
        print()
        
        response = requests.get(url, timeout=10)
        print(f"Status Code: {response.status_code}")
        print()
        
        if response.status_code == 200:
            data = response.json()
            print("✅ SUCCESS!")
            print(f"Location: {data.get('location', 'N/A')}, {data.get('country', 'N/A')}")
            print(f"Fishing Rating: {data.get('fishing', {}).get('rating', 'N/A')}")
            print(f"Fishing Score: {data.get('fishing', {}).get('score', 'N/A')}/100")
            return True
        else:
            error_data = response.json()
            print("❌ ERROR:")
            print(f"Error: {error_data.get('error', 'Unknown error')}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ ERROR: Could not connect to Flask server")
        print("   Make sure the Flask app is running:")
        print("   cd /Users/johnnychauque/weather-fishing-bot")
        print("   source venv/bin/activate")
        print("   python app.py")
        return False
    except Exception as e:
        print(f"❌ EXCEPTION: {str(e)}")
        return False

if __name__ == "__main__":
    import sys
    
    location = "-26.083684436940747,28.255734914404005"
    if len(sys.argv) > 1:
        location = sys.argv[1]
    
    test_flask_endpoint(location=location)
    print()
    print("=" * 60)

