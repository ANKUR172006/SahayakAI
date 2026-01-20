# Quick Start Guide

Get Sahaayak AI running in 5 minutes!

## Prerequisites Check

```bash
# Check Python version (need 3.8+)
python --version

# Check Node.js version (need 16+)
node --version

# Check npm
npm --version
```

## Automated Setup (Recommended)

### Windows - Complete Setup & Run (Easiest!)
**Double-click `run.bat`** - This will:
- Check for Python and Node.js
- Install all dependencies automatically
- Run both backend and frontend servers
- Open separate windows for each server

### Windows - Setup Only
```bash
setup.bat
```

### Windows - Run After Setup
```bash
run.bat              # Separate windows (recommended)
run-single-window.bat # Same window
```

### macOS/Linux
```bash
chmod +x setup.sh
./setup.sh
```

## Manual Setup

### 1. Backend Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Frontend Setup

```bash
cd frontend
npm install
```

## Running the Application

### Terminal 1 - Backend
```bash
cd backend
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # macOS/Linux

python app.py
```

Wait for: `Running on http://127.0.0.1:5000`

### Terminal 2 - Frontend
```bash
cd frontend
npm start
```

Wait for browser to open at `http://localhost:3000`

## Testing the System

Try these test messages:

1. **Sentiment Test**: "I'm feeling really stressed about my exams"
2. **Toxicity Test**: "I hate you so much"
3. **Cyber Threat Test**: "Click here to verify your account immediately"
4. **Normal Chat**: "Thank you for your help"

## Troubleshooting

**Port already in use?**
- Backend: Change port in `backend/app.py` line: `app.run(port=5001)`
- Frontend: React will prompt to use different port

**Module not found?**
- Backend: Ensure virtual environment is activated
- Frontend: Run `npm install` again

**Models not training?**
- First run takes a few seconds to train models
- Check `backend/ml_models/models/` folder exists

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the code structure
- Try different message types to see AI analysis
- Check out the "Pause & Reflect" feature

Happy coding! 🕊️
