#!/bin/bash

# Sahaayak AI Setup Script
echo "🕊️ Setting up Sahaayak AI..."
echo ""

# Backend setup
echo "📦 Setting up backend..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "✅ Backend setup complete!"
echo ""

# Frontend setup
echo "📦 Setting up frontend..."
cd ../frontend
npm install
echo "✅ Frontend setup complete!"
echo ""

echo "🎉 Setup complete!"
echo ""
echo "To run the application:"
echo "1. Terminal 1: cd backend && source venv/bin/activate && python app.py"
echo "2. Terminal 2: cd frontend && npm start"
echo ""
echo "Then open http://localhost:3000 in your browser"
