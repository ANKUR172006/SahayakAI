@echo off
REM Sahaayak AI Setup Script for Windows

echo 🕊️ Setting up Sahaayak AI...
echo.

REM Backend setup
echo 📦 Setting up backend...
cd backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
echo ✅ Backend setup complete!
echo.

REM Frontend setup
echo 📦 Setting up frontend...
cd ..\frontend
call npm install
echo ✅ Frontend setup complete!
echo.

echo 🎉 Setup complete!
echo.
echo To run the application:
echo 1. Terminal 1: cd backend ^&^& venv\Scripts\activate ^&^& python app.py
echo 2. Terminal 2: cd frontend ^&^& npm start
echo.
echo Then open http://localhost:3000 in your browser
pause
