#!/bin/bash

echo "🌟 Welcome to Cure Skin Setup!"
echo "================================"
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

# Create .env file from example
echo ""
echo "Setting up environment configuration..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Created .env file from .env.example"
    echo "⚠️  Please update .env with your MongoDB Atlas connection string"
else
    echo "✅ .env file already exists"
fi

# Create necessary directories
echo ""
echo "Creating necessary directories..."
mkdir -p uploads
mkdir -p models
mkdir -p static/images

# Download sample data (if needed)
echo ""
echo "Initializing database..."
echo "Database will be initialized when you first run the app"

echo ""
echo "================================"
echo "✅ Setup Complete!"
echo ""
echo "📝 Next Steps:"
echo "1. Update .env with your MongoDB Atlas connection string"
echo "2. Run the application: python app.py"
echo "3. Open browser to: http://localhost:5000"
echo ""
echo "🎉 Enjoy Cure Skin!"
echo "================================"
