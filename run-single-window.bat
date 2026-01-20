@echo off
REM Sahaayak AI - Run Script (Single Window)
REM Runs both backend and frontend in the same window

echo.
echo ========================================
echo   🕊️  Sahaayak AI - Starting Servers
echo ========================================
echo.

REM Check if backend dependencies are installed
if not exist "backend\venv" (
    echo ❌ Backend not set up. Please run setup.bat first.
    pause
    exit /b 1
)

REM Check if frontend dependencies are installed
if not exist "frontend\node_modules" (
    echo ❌ Frontend not set up. Please run setup.bat first.
    pause
    exit /b 1
)

REM Start Backend in background
echo Starting Backend Server...
cd backend
start /B "Backend" cmd /c "venv\Scripts\activate.bat && python app.py"

REM Wait for backend to initialize
timeout /t 3 /nobreak >nul

REM Start Frontend (this will block)
echo Starting Frontend Server...
cd ..\frontend
echo.
echo ========================================
echo   Frontend will open at http://localhost:3000
echo   Backend is running at http://localhost:5000
echo.
echo   Press Ctrl+C to stop both servers
echo ========================================
echo.

call npm start
