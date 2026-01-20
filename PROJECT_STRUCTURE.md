# Project Structure

```
SAAHAYAK_ai/
│
├── README.md                    # Main documentation
├── QUICKSTART.md                # Quick start guide
├── CONTRIBUTING.md              # Contribution guidelines
├── LICENSE                      # MIT License
├── .gitignore                   # Git ignore rules
├── setup.sh                     # Setup script (macOS/Linux)
├── setup.bat                    # Setup script (Windows)
│
├── backend/                     # Python Flask Backend
│   ├── app.py                   # Main Flask application
│   ├── requirements.txt         # Python dependencies
│   ├── README.md               # Backend documentation
│   │
│   ├── ml_models/              # ML Model Implementations
│   │   ├── __init__.py
│   │   ├── sentiment_analyzer.py      # Logistic Regression sentiment analysis
│   │   ├── toxicity_detector.py       # Hybrid ML + rule-based toxicity detection
│   │   ├── response_generator.py      # Template-based response generation
│   │   └── models/                    # Trained model files (auto-generated)
│   │       ├── sentiment_model.pkl
│   │       ├── sentiment_vectorizer.pkl
│   │       ├── toxicity_model.pkl
│   │       └── toxicity_vectorizer.pkl
│   │
│   └── cybersecurity/          # Cybersecurity Modules
│       ├── __init__.py
│       ├── threat_detector.py         # Cyber threat detection
│       └── cyber_awareness.py         # Educational content
│
└── frontend/                    # React Frontend
    ├── package.json            # Node.js dependencies
    ├── README.md               # Frontend documentation
    │
    ├── public/
    │   └── index.html          # HTML template
    │
    └── src/
        ├── index.js            # React entry point
        ├── index.css           # Global styles
        ├── App.js              # Main app component
        ├── App.css             # App styles
        │
        └── components/         # React Components
            ├── Header.js              # Header component
            ├── Header.css
            ├── ChatInterface.js       # Chat UI component
            ├── ChatInterface.css
            ├── ExplanationPanel.js    # AI analysis display
            └── ExplanationPanel.css
```

## Key Files Explained

### Backend

- **app.py**: Main Flask server with REST API endpoints
- **sentiment_analyzer.py**: ML model for emotion detection (calm/stressed/angry/distressed)
- **toxicity_detector.py**: Detects harmful language using ML + rules
- **response_generator.py**: Creates empathetic, context-aware responses
- **threat_detector.py**: Identifies cyber threats (phishing, scams, etc.)
- **cyber_awareness.py**: Educational content about digital safety

### Frontend

- **App.js**: Main React component managing state and API calls
- **ChatInterface.js**: Chat UI with message history
- **ExplanationPanel.js**: Displays AI analysis and "Pause & Reflect" feature
- **Header.js**: Branding and navigation

## Data Flow

1. User types message → `ChatInterface.js`
2. Message sent → `App.js` → POST `/api/analyze`
3. Backend processes → `app.py` → ML models → Response
4. Results displayed → `ExplanationPanel.js` + `ChatInterface.js`
5. If flagged → "Pause & Reflect" modal appears

## Model Training

Models train automatically on first run:
- Training data is synthetic and peace-focused
- Models saved to `backend/ml_models/models/`
- Takes ~5-10 seconds on first run
- Subsequent runs load pre-trained models instantly

## Configuration

- **Backend Port**: Default 5000 (change in `app.py`)
- **Frontend Port**: Default 3000 (React auto-detects if busy)
- **CORS**: Enabled for localhost development
- **Debug Mode**: Enabled in Flask (disable for production)
