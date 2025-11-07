@echo off
REM Weather Fishing Bot Startup Script for Windows

echo 🎣 Starting Weather Fishing Bot...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found. Creating it now...
    python -m venv venv
    echo ✅ Virtual environment created
    echo.
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo 📦 Installing dependencies...
    pip install -r requirements.txt
    echo ✅ Dependencies installed
    echo.
)

REM Check if API key is set
findstr /C:"your_openweathermap_api_key_here" .env >nul 2>&1
if not errorlevel 1 (
    echo ⚠️  WARNING: API key not configured!
    echo    Please edit .env file and add your OpenWeatherMap API key
    echo    Get a free key at: https://openweathermap.org/api
    echo.
    pause
)

REM Start the application
echo 🚀 Starting Flask server...
echo    Open http://localhost:5000 in your browser
echo.
python app.py
pause

