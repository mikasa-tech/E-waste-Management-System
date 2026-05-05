#!/bin/bash

echo "=================================================="
echo "E-Waste Management System - MongoDB Setup"
echo "=================================================="

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Check MongoDB installation
if ! command -v mongod &> /dev/null; then
    echo "⚠ MongoDB is not installed or not in PATH"
    echo "Please install MongoDB and ensure it's running:"
    echo "  Ubuntu/Debian: sudo apt-get install mongodb"
    echo "  macOS: brew install mongodb-community"
    echo "  Windows: Download from https://www.mongodb.com/try/download/community"
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "✓ MongoDB found"
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "⚠ Please edit .env file and add your email credentials!"
fi

# Initialize database
echo ""
echo "Initializing MongoDB database..."
python init_database.py

echo ""
echo "=================================================="
echo "✅ Setup Complete!"
echo "=================================================="
echo ""
echo "To start the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run the app: python app.py"
echo "  3. Visit: http://localhost:5000"
echo ""
echo "Admin Login:"
echo "  URL: http://localhost:5000/admin/login"
echo "  Email: admin@ewaste.com"
echo "  Password: admin123"
echo ""
echo "⚠ Remember to:"
echo "  - Update .env with your email credentials"
echo "  - Change admin password after first login"
echo "  - Ensure MongoDB is running"
echo "=================================================="
