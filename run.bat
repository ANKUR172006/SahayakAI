@echo off
REM Sahaayak AI - Complete Setup and Run Script
REM This script installs dependencies and runs both backend and frontend

echo.
echo ========================================
echo   🕊️  Sahaayak AI - PeaceTech Assistant
echo ========================================
echo.

REM Check for Python
echo [1/6] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
python --version
echo ✅ Python found
echo.

REM Check for Node.js
echo [2/6] Checking Node.js installation...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js 16+ from https://nodejs.org/
    pause
    exit /b 1
)
node --version
echo ✅ Node.js found
echo.

REM Setup Backend
echo [3/6] Setting up backend...
cd backend

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install Python dependencies
echo Installing Python dependencies...
pip install -q --upgrade pip
pip install -q -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install Python dependencies
    pause
    exit /b 1
)
echo ✅ Backend dependencies installed
cd ..
echo.

REM Setup Frontend
echo [4/6] Setting up frontend...
cd frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing Node.js dependencies (this may take a few minutes)...
    call npm install
    if errorlevel 1 (
        echo ❌ Failed to install Node.js dependencies
        pause
        exit /b 1
    )
    echo ✅ Frontend dependencies installed
) else (
    echo ✅ Frontend dependencies already installed
)
cd ..
echo.

REM Create directories for models if they don't exist
echo [5/6] Preparing ML models directory...
if not exist "backend\ml_models\models" (
    mkdir backend\ml_models\models
    echo ✅ Models directory created
) else (
    echo ✅ Models directory exists
)
echo.

REM Start Backend Server
echo [6/6] Starting servers...
echo.
echo ========================================
echo   Starting Backend Server (Port 5000)
echo ========================================
echo.

cd backend
start "Sahaayak AI Backend" cmd /k "venv\Scripts\activate.bat && python app.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start Frontend
echo ========================================
echo   Starting Frontend Server (Port 3000)
echo ========================================
echo.

cd ..\frontend
start "Sahaayak AI Frontend" cmd /k "npm start"

echo.
echo ========================================
echo   ✅ Setup Complete!
echo ========================================
echo.
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Both servers are running in separate windows.
echo Close those windows to stop the servers.
echo.
echo Press any key to exit this window...
pause >nul
