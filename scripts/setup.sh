#!/bin/bash

# Plog Setup Script
# This script helps set up the Plog project for local development

set -e

echo "🚀 Setting up Plog..."
echo ""

# Check prerequisites
echo "Checking prerequisites..."

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    exit 1
fi
echo "✅ Python 3 found: $(python3 --version)"

if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed"
    exit 1
fi
echo "✅ Node.js found: $(node --version)"

if ! command -v psql &> /dev/null; then
    echo "❌ PostgreSQL is not installed"
    exit 1
fi
echo "✅ PostgreSQL found"

echo ""

# Setup database
echo "Setting up database..."
if psql -lqt | cut -d \| -f 1 | grep -qw plog; then
    echo "⚠️  Database 'plog' already exists"
    read -p "Drop and recreate? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        dropdb plog
        createdb plog
        echo "✅ Database recreated"
    fi
else
    createdb plog
    echo "✅ Database created"
fi

echo ""

# Setup backend
echo "Setting up backend..."
cd backend

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -q -r requirements.txt

if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit backend/.env with your SMTP credentials"
fi

echo "Running database migrations..."
aerich init-db

echo "✅ Backend setup complete"

cd ..
echo ""

# Setup frontend
echo "Setting up frontend..."
cd frontend

echo "Installing dependencies..."
npm install --silent

if [ ! -f ".env.local" ]; then
    echo "Creating .env.local file..."
    cp .env.local.example .env.local
fi

echo "✅ Frontend setup complete"

cd ..
echo ""

echo "🎉 Setup complete!"
echo ""
echo "To start the application:"
echo ""
echo "1. Start the backend:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   uvicorn main:app --reload"
echo ""
echo "2. In a new terminal, start the frontend:"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "3. Open http://localhost:3000"
echo ""
echo "⚠️  Don't forget to configure SMTP in backend/.env for email to work!"
echo ""
