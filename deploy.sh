#!/bin/bash

# Deployment script for Weather Fishing Bot
# This script helps deploy the application to production

set -e  # Exit on error

echo "🚀 Weather Fishing Bot - Deployment Script"
echo "=========================================="
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  Warning: .env file not found"
    echo "   Creating from .env.production.example..."
    if [ -f .env.production.example ]; then
        cp .env.production.example .env
        echo "   Please edit .env and add your API key"
        exit 1
    else
        echo "   ❌ .env.production.example not found. Please create .env manually"
        exit 1
    fi
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Check if API key is set
if grep -q "your_api_key_here" .env 2>/dev/null; then
    echo "⚠️  WARNING: API key not configured in .env file!"
    echo "   Please edit .env and add your OpenWeatherMap API key"
    exit 1
fi

# Set production environment
export FLASK_ENV=production
export ENVIRONMENT=production

# Test the application
echo "🧪 Testing application..."
python -c "import app; print('✅ Application imports successfully')"

# Check if gunicorn is available
if ! command -v gunicorn &> /dev/null; then
    echo "📦 Installing gunicorn..."
    pip install gunicorn
fi

echo ""
echo "✅ Deployment preparation complete!"
echo ""
echo "To start the application:"
echo "  Development: python app.py"
echo "  Production:  gunicorn -c gunicorn_config.py wsgi:app"
echo ""
echo "Or use:"
echo "  ./start.sh (for development)"
echo "  ./start_production.sh (for production)"
echo ""

