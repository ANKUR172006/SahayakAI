# Sahaayak AI - Backend

Flask-based REST API server for Sahaayak AI.

## Structure

```
backend/
├── app.py                 # Main Flask application
├── ml_models/            # ML model implementations
│   ├── sentiment_analyzer.py
│   ├── toxicity_detector.py
│   └── response_generator.py
├── cybersecurity/        # Cybersecurity modules
│   ├── threat_detector.py
│   └── cyber_awareness.py
└── requirements.txt      # Python dependencies
```

## API Endpoints

### POST `/api/analyze`
Analyze a user message through the complete pipeline.

**Request:**
```json
{
  "message": "Your message here"
}
```

**Response:**
```json
{
  "success": true,
  "response": "AI-generated response",
  "sentiment": {...},
  "toxicity": {...},
  "threat": {...},
  "needs_pause": false,
  "explanation": "...",
  "suggestions": [...]
}
```

### POST `/api/peaceful-rephrase`
Get peaceful rephrasing suggestions.

**Request:**
```json
{
  "message": "Aggressive message"
}
```

**Response:**
```json
{
  "success": true,
  "original": "...",
  "suggested": "...",
  "reason": "..."
}
```

### GET `/api/cyber-awareness`
Get cyber awareness tips.

**Query Parameters:**
- `topic` (optional): general, phishing, cyberbullying, privacy, digital_ethics

## Running

```bash
python app.py
```

Server runs on `http://localhost:5000` by default.
