#!/bin/bash

# Weather Fishing Bot Startup Script

echo "🎣 Starting Weather Fishing Bot..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Creating it now..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
    echo ""
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import flask" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
    echo "✅ Dependencies installed"
    echo ""
fi

# Check if API key is set
if grep -q "your_openweathermap_api_key_here" .env 2>/dev/null; then
    echo "⚠️  WARNING: API key not configured!"
    echo "   Please edit .env file and add your OpenWeatherMap API key"
    echo "   Get a free key at: https://openweathermap.org/api"
    echo ""
    read -p "Press Enter to continue anyway (app will not work without API key)..."
fi

# Start the application
echo "🚀 Starting Flask server..."
echo "   Open http://localhost:5000 in your browser"
echo ""
python app.py

