# Troubleshooting Guide

## Error: "Invalid API key (401)"

If you're getting a 401 error even though your API key is correct, try these steps:

### 1. **Restart the Flask Application**
The app must be restarted to load the `.env` file:
```bash
# Stop the current app (Ctrl+C)
# Then restart:
cd /Users/johnnychauque/weather-fishing-bot
source venv/bin/activate
python app.py
```

### 2. **Check API Key Activation**
OpenWeatherMap API keys can take **10-15 minutes** to activate after creation. If you just created the key:
- Wait 10-15 minutes
- Try again

### 3. **Verify API Key in .env File**
Make sure your `.env` file has NO spaces around the `=` sign:
```bash
# ✅ CORRECT:
WEATHER_API_KEY=fa59046b389d3101da3d398aa33536c9

# ❌ WRONG:
WEATHER_API_KEY= fa59046b389d3101da3d398aa33536c9
WEATHER_API_KEY = fa59046b389d3101da3d398aa33536c9
```

### 4. **Test API Key Directly**
Run this test to verify your API key works:
```bash
cd /Users/johnnychauque/weather-fishing-bot
source venv/bin/activate
python test_api.py
```

### 5. **Check API Key Status**
1. Go to https://openweathermap.org/api
2. Log in to your account
3. Go to "API Keys" tab
4. Check if your key shows as "Active"
5. If it shows "Pending", wait a few more minutes

### 6. **Check for Rate Limits**
Free tier has limits:
- 60 calls/minute
- 1,000,000 calls/month

If you've exceeded these, you'll get errors. Wait a bit and try again.

### 7. **Verify Location Format**
For coordinates, use format: `lat,lon` (no spaces)
- ✅ Correct: `-26.083684436940747,28.255734914404005`
- ❌ Wrong: `-26.083684436940747, 28.255734914404005` (space after comma)

### 8. **Check Flask Console Output**
When you run the app, you should see:
```
✅ API Key loaded: fa59046b38...536c9 (length: 32)
 * Running on http://0.0.0.0:5000
```

If you see a warning instead, the API key isn't loading correctly.

### 9. **Clear Browser Cache**
Sometimes browser caching can cause issues. Try:
- Hard refresh: Ctrl+Shift+R (Windows/Linux) or Cmd+Shift+R (Mac)
- Or open in incognito/private window

### 10. **Check Network Connection**
Make sure you have internet connection and can reach:
- http://api.openweathermap.org

## Still Having Issues?

1. Check the Flask console for error messages (they now include detailed debugging info)
2. Verify the API key works using the test script
3. Make sure you've restarted the Flask app after any .env changes
4. Wait 15 minutes if you just created the API key

## Common Solutions Summary

| Issue | Solution |
|-------|----------|
| "Invalid API key" | Restart Flask app, wait 10-15 min if key is new |
| "Location not found" | Check location name or try coordinates |
| "Network error" | Check internet connection |
| App won't start | Check virtual environment is activated |
| Module not found | Run `pip install -r requirements.txt` |

