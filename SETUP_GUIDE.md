# 🚀 Quick Setup Guide

## Step 1: Get Your OpenWeatherMap API Key (FREE)

1. **Visit**: https://openweathermap.org/api
2. **Click**: "Sign Up" (top right)
3. **Create Account**: Fill in your details (it's free!)
4. **Verify Email**: Check your email and verify your account
5. **Get API Key**:
   - Log in to your account
   - Go to "API Keys" tab
   - You'll see a default key or create a new one
   - Copy the API key

## Step 2: Add Your API Key

1. Open the `.env` file in the project folder
2. Replace `your_openweathermap_api_key_here` with your actual API key
3. Save the file

**Example:**
```
WEATHER_API_KEY=abc123def456ghi789jkl012mno345pq
```

## Step 3: Run the Application

### Option A: Using the virtual environment (Recommended)

```bash
cd /Users/johnnychauque/weather-fishing-bot
source venv/bin/activate
python app.py
```

### Option B: Direct run (if you installed dependencies globally)

```bash
cd /Users/johnnychauque/weather-fishing-bot
python3 app.py
```

## Step 4: Open in Browser

Once the server is running, you'll see:
```
 * Running on http://0.0.0.0:5000
```

Open your browser and go to:
**http://localhost:5000**

## Troubleshooting

### "API key not valid" error
- Make sure you copied the entire API key
- Check that there are no extra spaces
- Wait a few minutes after creating the key (it may take time to activate)

### "Module not found" error
- Make sure you activated the virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Port already in use
- Change the port in `app.py`: `app.run(debug=True, host='0.0.0.0', port=5001)`
- Or stop the other process using port 5000

## Need Help?

Check the main README.md for more detailed information.

