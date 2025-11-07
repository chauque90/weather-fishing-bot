# 🎣 Weather Fishing Bot

An intelligent web application that helps fishermen determine the best weather conditions for fishing. Get real-time weather data and expert recommendations on when to cast your line!

## Features

- 🌤️ **Real-time Weather Data** - Get current weather conditions for any location
- 🎯 **Fishing Condition Analysis** - Intelligent scoring system based on multiple factors:
  - Temperature (optimal: 15-25°C)
  - Barometric pressure (optimal: 1013-1020 hPa)
  - Wind speed (optimal: 5-20 km/h)
  - Cloud cover (light clouds preferred)
  - Weather conditions (rain, storms, etc.)
  - Visibility
- 📊 **Fishing Score** - Get a 0-100 score rating fishing conditions
- 💡 **Smart Recommendations** - Actionable advice based on current conditions
- ⏰ **Best Time Suggestions** - Know the optimal fishing windows
- 📈 **24-Hour Forecast** - Plan your fishing trips in advance
- 📍 **Location Services** - Use your current location or search any city

## Setup Instructions

### 1. Get an OpenWeatherMap API Key

1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to the API Keys section
4. Copy your API key

### 2. Install Dependencies

```bash
cd weather-fishing-bot
pip install -r requirements.txt
```

Or if you prefer using a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your API key:

```
WEATHER_API_KEY=your_actual_api_key_here
```

Alternatively, you can set it as an environment variable:

```bash
export WEATHER_API_KEY=your_actual_api_key_here
```

Or modify `app.py` directly (not recommended for production).

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

Open your browser and navigate to `http://localhost:5000`

## Usage

1. **Enter a Location**: Type a city name (e.g., "Miami, FL") or coordinates (e.g., "25.7617,-80.1918")
2. **Use Current Location**: Click "📍 Use My Location" to automatically detect your location
3. **Get Report**: Click "Get Fishing Report" to see:
   - Current weather conditions
   - Fishing condition rating and score
   - Detailed recommendations
   - Best time to fish
   - Detailed weather metrics
4. **View Forecast**: Click "Load Forecast" to see 24-hour fishing condition predictions

## How Fishing Conditions Are Evaluated

The bot analyzes multiple factors to determine fishing conditions:

### Temperature (15-25°C optimal)
- Fish are most active in moderate temperatures
- Extreme heat or cold reduces fish activity

### Barometric Pressure (1013-1020 hPa optimal)
- Stable, moderate pressure indicates good fishing
- Rapid pressure changes can affect fish behavior

### Wind Speed (5-20 km/h optimal)
- Moderate wind creates surface action
- Too little wind may require artificial action
- Strong winds can be dangerous

### Cloud Cover
- Light clouds are ideal for visibility
- Heavy overcast can stimulate feeding

### Weather Conditions
- Clear/partly cloudy: Excellent
- Light rain: Can stimulate activity
- Heavy rain/storms: Dangerous - stay safe

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, JavaScript
- **API**: OpenWeatherMap
- **Styling**: Modern CSS with gradients and animations

## Safety Note

⚠️ **Always prioritize safety on the water!**
- Check local weather warnings
- Never fish during storms or dangerous conditions
- Follow local fishing regulations
- Inform someone of your plans
- Wear appropriate safety gear

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Support

For issues or questions, please open an issue on the repository.

---

Made with ❤️ for fishermen everywhere!

