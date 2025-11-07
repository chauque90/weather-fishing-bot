from flask import Flask, render_template, request, jsonify
import requests
import os
from datetime import datetime, timedelta
import json
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
# Use explicit path to ensure .env is found
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=env_path)

# Determine if we're in production
IS_PRODUCTION = os.getenv('FLASK_ENV') == 'production' or os.getenv('ENVIRONMENT') == 'production'
DEBUG_MODE = os.getenv('FLASK_DEBUG', 'False').lower() == 'true' and not IS_PRODUCTION

app = Flask(__name__)
app.config['DEBUG'] = DEBUG_MODE

# Configure logging
if IS_PRODUCTION:
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
else:
    logging.basicConfig(level=logging.DEBUG)
    logger = logging.getLogger(__name__)

# OpenWeatherMap API key - should be set as environment variable
API_KEY = os.getenv('WEATHER_API_KEY', 'your_api_key_here').strip()

# Log API key status (only in development or if not configured)
if not IS_PRODUCTION:
    if API_KEY and API_KEY != 'your_api_key_here' and len(API_KEY) > 15:
        logger.info(f"✅ API Key loaded: {API_KEY[:10]}...{API_KEY[-5:]} (length: {len(API_KEY)})")
    else:
        logger.warning(f"⚠️  WARNING: API Key not properly configured! Current value: {API_KEY[:20] if API_KEY else 'None'}")
elif not API_KEY or API_KEY == 'your_api_key_here':
    logger.error("❌ ERROR: API Key not configured in production!")

BASE_URL = "https://api.openweathermap.org/data/2.5"

def get_weather_data(location, units='metric'):
    """Fetch weather data from OpenWeatherMap API"""
    try:
        # Check if API key is valid
        if not API_KEY or API_KEY == 'your_api_key_here':
            logger.error(f"❌ API Key check failed: API_KEY='{API_KEY}'")
            return {'error': 'API key not configured'}
        
        # Try to get weather by city name or coordinates
        if ',' in location:
            # Assume it's coordinates (lat,lon)
            lat, lon = location.split(',')
            url = f"{BASE_URL}/weather?lat={lat.strip()}&lon={lon.strip()}&appid={API_KEY}&units={units}"
            if not IS_PRODUCTION:
                logger.debug(f"📍 Fetching weather for coordinates: {lat.strip()}, {lon.strip()}")
        else:
            # Assume it's a city name
            url = f"{BASE_URL}/weather?q={location}&appid={API_KEY}&units={units}"
            if not IS_PRODUCTION:
                logger.debug(f"📍 Fetching weather for location: {location}")
        
        response = requests.get(url, timeout=10)
        if not IS_PRODUCTION:
            logger.debug(f"📡 Response status: {response.status_code}")
        
        # Check response before raising for status
        if response.status_code != 200:
            error_data = response.json()
            logger.warning(f"❌ API Error Response: {error_data}")
            if error_data.get('cod') == 401:
                return {'error': f'Invalid API key (401). Please check your API key in the .env file. The API key may need to be activated (wait a few minutes after creation).'}
            elif error_data.get('cod') == 404:
                return {'error': f'Location "{location}" not found. Please check the location name or try coordinates.'}
            else:
                return {'error': f'API Error ({error_data.get("cod", "unknown")}): {error_data.get("message", str(error_data))}'}
        
        response.raise_for_status()
        data = response.json()
        if not IS_PRODUCTION:
            logger.debug(f"✅ Successfully fetched weather for: {data.get('name', 'Unknown')}")
        return data
    except requests.exceptions.HTTPError as e:
        # Get more specific error information
        logger.error(f"❌ HTTPError: {e}")
        try:
            if hasattr(e, 'response') and e.response is not None:
                error_data = e.response.json()
                if not IS_PRODUCTION:
                    logger.debug(f"❌ Error data: {error_data}")
                if error_data.get('cod') == 401:
                    return {'error': 'Invalid API key (401). Please check your API key in the .env file. The API key may need to be activated.'}
                elif error_data.get('cod') == 404:
                    return {'error': f'Location "{location}" not found. Please check the location name or try coordinates.'}
                else:
                    return {'error': f'API Error: {error_data.get("message", str(e))}'}
            else:
                return {'error': f'HTTP Error: {str(e)}'}
        except Exception as parse_error:
            logger.error(f"❌ Error parsing response: {parse_error}")
            return {'error': f'HTTP Error: {str(e)}'}
    except requests.exceptions.RequestException as e:
        logger.error(f"❌ RequestException: {e}")
        return {'error': f'Network error: {str(e)}'}
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}", exc_info=True)
        if IS_PRODUCTION:
            return {'error': 'An unexpected error occurred. Please try again later.'}
        else:
            return {'error': f'Unexpected error: {str(e)}'}

def get_forecast_data(location, units='metric'):
    """Fetch 5-day weather forecast"""
    try:
        # Check if API key is valid
        if not API_KEY or API_KEY == 'your_api_key_here':
            return {'error': 'API key not configured'}
        
        if ',' in location:
            lat, lon = location.split(',')
            url = f"{BASE_URL}/forecast?lat={lat.strip()}&lon={lon.strip()}&appid={API_KEY}&units={units}"
        else:
            url = f"{BASE_URL}/forecast?q={location}&appid={API_KEY}&units={units}"
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        try:
            if hasattr(e, 'response') and e.response is not None:
                error_data = e.response.json()
                if error_data.get('cod') == 401:
                    return {'error': 'Invalid API key. Please check your API key in the .env file.'}
                elif error_data.get('cod') == 404:
                    return {'error': f'Location "{location}" not found. Please check the location name or try coordinates.'}
                else:
                    return {'error': f'API Error: {error_data.get("message", str(e))}'}
            else:
                return {'error': f'HTTP Error: {str(e)}'}
        except:
            return {'error': f'HTTP Error: {str(e)}'}
    except requests.exceptions.RequestException as e:
        return {'error': f'Network error: {str(e)}'}
    except Exception as e:
        return {'error': f'Unexpected error: {str(e)}'}

def analyze_fishing_conditions(weather_data):
    """Analyze weather conditions and provide fishing recommendations"""
    if not weather_data:
        return {
            'rating': 0,
            'message': 'Unable to fetch weather data',
            'recommendations': [],
            'factors': {}
        }
    
    temp = weather_data['main']['temp']
    humidity = weather_data['main']['humidity']
    pressure = weather_data['main']['pressure']
    wind_speed = weather_data.get('wind', {}).get('speed', 0) * 3.6  # Convert m/s to km/h
    wind_gust = weather_data.get('wind', {}).get('gust', 0) * 3.6 if weather_data.get('wind', {}).get('gust') else wind_speed
    cloudiness = weather_data['clouds']['all']
    visibility = weather_data.get('visibility', 10000) / 1000  # Convert to km
    weather_main = weather_data['weather'][0]['main'].lower()
    weather_desc = weather_data['weather'][0]['description'].lower()
    
    # Calculate fishing score (0-100)
    score = 50  # Base score
    
    factors = {}
    recommendations = []
    
    # Temperature analysis (optimal: 15-25°C)
    if 15 <= temp <= 25:
        score += 15
        factors['temperature'] = 'Excellent'
        recommendations.append(f"Temperature is ideal for fishing ({temp:.1f}°C)")
    elif 10 <= temp < 15 or 25 < temp <= 30:
        score += 10
        factors['temperature'] = 'Good'
        recommendations.append(f"Temperature is decent for fishing ({temp:.1f}°C)")
    elif 5 <= temp < 10 or 30 < temp <= 35:
        score += 5
        factors['temperature'] = 'Fair'
        recommendations.append(f"Temperature is acceptable but not optimal ({temp:.1f}°C)")
    else:
        score -= 10
        factors['temperature'] = 'Poor'
        recommendations.append(f"Temperature is not ideal for fishing ({temp:.1f}°C)")
    
    # Barometric pressure (optimal: 1013-1020 hPa, rising pressure is best)
    if 1013 <= pressure <= 1020:
        score += 15
        factors['pressure'] = 'Excellent'
        recommendations.append(f"Barometric pressure is ideal ({pressure:.0f} hPa)")
    elif 1010 <= pressure < 1013 or 1020 < pressure <= 1025:
        score += 10
        factors['pressure'] = 'Good'
        recommendations.append(f"Barometric pressure is good ({pressure:.0f} hPa)")
    elif pressure < 1010 or pressure > 1025:
        score -= 5
        factors['pressure'] = 'Fair'
        recommendations.append(f"Barometric pressure is not optimal ({pressure:.0f} hPa)")
    
    # Wind conditions (optimal: 5-20 km/h)
    if 5 <= wind_speed <= 20:
        score += 15
        factors['wind'] = 'Excellent'
        recommendations.append(f"Wind conditions are perfect ({wind_speed:.1f} km/h)")
    elif 20 < wind_speed <= 30:
        score += 8
        factors['wind'] = 'Good'
        recommendations.append(f"Wind is manageable ({wind_speed:.1f} km/h)")
    elif wind_speed < 5:
        score += 5
        factors['wind'] = 'Fair'
        recommendations.append(f"Light wind - may need to create your own action")
    elif 30 < wind_speed <= 40:
        score -= 5
        factors['wind'] = 'Poor'
        recommendations.append(f"Wind is getting strong ({wind_speed:.1f} km/h) - be cautious")
    else:
        score -= 15
        factors['wind'] = 'Dangerous'
        recommendations.append(f"Wind is too strong ({wind_speed:.1f} km/h) - not safe for fishing")
    
    # Cloud cover (light clouds are best)
    if 0 <= cloudiness <= 30:
        score += 10
        factors['clouds'] = 'Excellent'
        recommendations.append("Clear to partly cloudy - great visibility")
    elif 30 < cloudiness <= 60:
        score += 8
        factors['clouds'] = 'Good'
        recommendations.append("Partly cloudy - good conditions")
    elif 60 < cloudiness <= 80:
        score += 3
        factors['clouds'] = 'Fair'
        recommendations.append("Cloudy conditions - fish may be more active")
    else:
        score -= 5
        factors['clouds'] = 'Poor'
        recommendations.append("Heavy cloud cover - low visibility")
    
    # Weather conditions
    if weather_main in ['clear', 'sunny']:
        score += 5
        factors['weather'] = 'Excellent'
    elif weather_main in ['clouds', 'partly cloudy']:
        score += 8
        factors['weather'] = 'Excellent'
        recommendations.append("Overcast conditions often trigger fish feeding")
    elif weather_main == 'drizzle':
        score += 5
        factors['weather'] = 'Good'
        recommendations.append("Light rain can stimulate fish activity")
    elif weather_main == 'rain':
        score -= 10
        factors['weather'] = 'Poor'
        recommendations.append("Heavy rain may affect fishing - stay safe")
    elif weather_main in ['thunderstorm', 'storm']:
        score -= 20
        factors['weather'] = 'Dangerous'
        recommendations.append("⚠️ STORM CONDITIONS - DO NOT FISH, seek shelter immediately")
    elif weather_main in ['snow', 'sleet']:
        score -= 15
        factors['weather'] = 'Poor'
        recommendations.append("Snow/sleet conditions - very challenging for fishing")
    elif weather_main == 'fog':
        score -= 10
        factors['weather'] = 'Poor'
        recommendations.append("Fog reduces visibility - use caution")
    else:
        factors['weather'] = 'Unknown'
    
    # Visibility
    if visibility >= 10:
        factors['visibility'] = 'Excellent'
    elif visibility >= 5:
        factors['visibility'] = 'Good'
    else:
        factors['visibility'] = 'Poor'
        recommendations.append(f"Low visibility ({visibility:.1f} km) - be careful on the water")
    
    # Overall rating
    if score >= 80:
        rating = 'Excellent'
        recommendations.insert(0, "🌟 EXCELLENT fishing conditions! This is a great time to go fishing!")
    elif score >= 65:
        rating = 'Very Good'
        recommendations.insert(0, "✅ Very good fishing conditions - highly recommended!")
    elif score >= 50:
        rating = 'Good'
        recommendations.insert(0, "👍 Good fishing conditions - worth giving it a try!")
    elif score >= 35:
        rating = 'Fair'
        recommendations.insert(0, "⚠️ Fair conditions - fishing may be challenging")
    else:
        rating = 'Poor'
        recommendations.insert(0, "❌ Poor fishing conditions - consider waiting for better weather")
    
    # Best time recommendations based on location's local time
    time_recs = []
    
    # Get timezone offset from weather data (in seconds)
    timezone_offset = weather_data.get('timezone', 0)  # seconds from UTC
    location_time = datetime.utcnow() + timedelta(seconds=timezone_offset)
    current_hour = location_time.hour
    
    # General best fishing times (regardless of current time)
    time_recs.append("🌟 Best fishing times: Early morning (5-9 AM) and evening (5-8 PM) are prime times")
    time_recs.append("📅 Dawn and dusk are peak feeding times - fish are most active during these periods")
    
    # Current time-specific advice
    if 4 <= current_hour <= 9:
        time_recs.append(f"⏰ Current time ({location_time.strftime('%I:%M %p')} local): You're in the prime early morning window - perfect timing!")
    elif 9 < current_hour <= 12:
        time_recs.append(f"⏰ Current time ({location_time.strftime('%I:%M %p')} local): Late morning can still be productive")
    elif 12 < current_hour <= 17:
        time_recs.append(f"⏰ Current time ({location_time.strftime('%I:%M %p')} local): Afternoon fishing - early morning or evening would be better")
    elif 17 < current_hour <= 20:
        time_recs.append(f"⏰ Current time ({location_time.strftime('%I:%M %p')} local): Evening hours - excellent timing for fishing!")
    elif 20 < current_hour <= 23:
        time_recs.append(f"⏰ Current time ({location_time.strftime('%I:%M %p')} local): Night fishing can work, but dawn is typically better")
    else:  # 0-4 AM
        time_recs.append(f"⏰ Current time ({location_time.strftime('%I:%M %p')} local): Very early morning - wait a few hours for dawn (best time!)")
    
    return {
        'rating': rating,
        'score': max(0, min(100, score)),
        'message': recommendations[0] if recommendations else 'Conditions analyzed',
        'recommendations': recommendations,
        'time_recommendations': time_recs,
        'factors': factors,
        'details': {
            'temperature': temp,
            'pressure': pressure,
            'wind_speed': wind_speed,
            'wind_gust': wind_gust,
            'cloudiness': cloudiness,
            'humidity': humidity,
            'visibility': visibility,
            'weather': weather_main,
            'description': weather_desc
        }
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.after_request
def after_request(response):
    # Add security headers
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    if IS_PRODUCTION:
        response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal server error: {error}", exc_info=True)
    if IS_PRODUCTION:
        return jsonify({'error': 'An internal error occurred. Please try again later.'}), 500
    else:
        return jsonify({'error': str(error)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint to verify API key is loaded"""
    key_status = {
        'api_key_loaded': bool(API_KEY and API_KEY != 'your_api_key_here'),
        'api_key_length': len(API_KEY) if API_KEY else 0,
        'api_key_preview': f"{API_KEY[:10]}...{API_KEY[-5:]}" if API_KEY and len(API_KEY) > 15 else "NOT SET"
    }
    
    # Test the API key
    test_url = f"{BASE_URL}/weather?q=London&appid={API_KEY}&units=metric"
    try:
        test_response = requests.get(test_url, timeout=5)
        key_status['api_key_test'] = {
            'status_code': test_response.status_code,
            'working': test_response.status_code == 200,
            'message': 'API key is working' if test_response.status_code == 200 else f"Error: {test_response.json().get('message', 'Unknown')}"
        }
    except Exception as e:
        key_status['api_key_test'] = {
            'status_code': None,
            'working': False,
            'message': f'Test failed: {str(e)}'
        }
    
    return jsonify(key_status)

@app.route('/api/weather', methods=['GET'])
def get_weather():
    location = request.args.get('location', '')
    if not location:
        return jsonify({'error': 'Location parameter is required'}), 400
    
    weather_data = get_weather_data(location)
    
    # Check if we got an error response
    if isinstance(weather_data, dict) and 'error' in weather_data:
        return jsonify({'error': weather_data['error']}), 500
    
    if not weather_data:
        return jsonify({'error': 'Unable to fetch weather data. Please check the location and API key.'}), 500
    
    fishing_analysis = analyze_fishing_conditions(weather_data)
    
    return jsonify({
        'location': weather_data['name'],
        'country': weather_data.get('sys', {}).get('country', ''),
        'weather': weather_data,
        'fishing': fishing_analysis,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/forecast', methods=['GET'])
def get_forecast():
    location = request.args.get('location', '')
    if not location:
        return jsonify({'error': 'Location parameter is required'}), 400
    
    forecast_data = get_forecast_data(location)
    
    # Check if we got an error response
    if isinstance(forecast_data, dict) and 'error' in forecast_data:
        return jsonify({'error': forecast_data['error']}), 500
    
    if not forecast_data:
        return jsonify({'error': 'Unable to fetch forecast data. Please check the location and API key.'}), 500
    
    # Analyze fishing conditions for next 24-48 hours
    forecast_list = forecast_data.get('list', [])
    forecast_analysis = []
    
    for item in forecast_list[:8]:  # Next 24 hours (3-hour intervals)
        analysis = analyze_fishing_conditions(item)
        forecast_analysis.append({
            'datetime': item['dt_txt'],
            'weather': item,
            'fishing': analysis
        })
    
    return jsonify({
        'location': forecast_data['city']['name'],
        'country': forecast_data['city'].get('country', ''),
        'forecast': forecast_analysis
    })

if __name__ == '__main__':
    # Development server only
    port = int(os.getenv('PORT', 5000))
    host = os.getenv('HOST', '0.0.0.0')
    app.run(debug=DEBUG_MODE, host=host, port=port)

