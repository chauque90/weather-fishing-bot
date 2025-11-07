#!/bin/bash

# Production startup script for Weather Fishing Bot

echo "🚀 Starting Weather Fishing Bot in Production Mode..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Run ./deploy.sh first"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Set production environment
export FLASK_ENV=production
export ENVIRONMENT=production

# Check if API key is set
if grep -q "your_api_key_here" .env 2>/dev/null; then
    echo "⚠️  WARNING: API key not configured!"
    echo "   Please edit .env file and add your OpenWeatherMap API key"
    exit 1
fi

# Check if gunicorn is installed
if ! python -c "import gunicorn" 2>/dev/null; then
    echo "📦 Installing gunicorn..."
    pip install gunicorn
fi

# Start the application with gunicorn
echo "🌟 Starting Gunicorn server..."
echo "   Environment: Production"
echo "   Check logs for startup messages"
echo ""

gunicorn -c gunicorn_config.py wsgi:app

