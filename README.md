# 🕊️ Sahaayak AI - Create for Peace

**A next-generation PeaceTech assistant for emotional well-being, conflict prevention, and cyber safety**

---

## 📋 Table of Contents

1. [Problem Statement](#problem-statement)
2. [Peace and Social Impact Alignment](#peace-and-social-impact-alignment)
3. [ML and GenAI Explanation](#ml-and-genai-explanation)
4. [Cybersecurity Innovation](#cybersecurity-innovation)
5. [System Architecture](#system-architecture)
6. [Setup Instructions](#setup-instructions)
7. [Ethical AI Considerations](#ethical-ai-considerations)
8. [Future Scope](#future-scope)

---

## 🎯 Problem Statement

In today's digital age, online environments present significant challenges to peace, emotional well-being, and cyber safety:

- **Cyberbullying & Online Harassment**: Millions of users face toxic interactions daily, leading to emotional distress and mental health issues
- **Hate Speech & Digital Conflict**: Harmful language spreads rapidly, escalating conflicts and undermining peaceful communication
- **Cyber Threats**: Phishing, scams, impersonation, and fraud pose constant risks to users' security and privacy
- **Digital Stress**: The overwhelming nature of online interactions contributes to anxiety, stress, and emotional exhaustion
- **Lack of Empathetic Support**: Users often lack immediate, empathetic guidance when facing online challenges

**Sahaayak AI** addresses these challenges by providing a peace-focused assistant that combines:
- Real-time sentiment + stress detection (including panic signals)
- Trend-based **Conflict Risk Score** (emotional escalation prediction across messages)
- Toxicity/harassment detection to prevent harmful communication
- Cyber threat identification (phishing, scams, impersonation, fraud, blackmail/extortion, account takeover)
- GenAI-inspired, template-based response synthesis (no external LLM APIs)
- **Peace nudging** + forced micro-pause (“Pause & Reflect”) to de-escalate
- Explainable AI feedback (simple reasons + next steps)

---

## 🌍 Peace and Social Impact Alignment

### Core Values

Sahaayak AI is fundamentally aligned with the **"Create for Peace"** theme through:

1. **Prevention Over Punishment**: Rather than surveillance or enforcement, the system focuses on prevention, education, and peaceful conflict resolution
2. **Empathy-First Approach**: Every interaction is designed to understand, validate, and support users' emotional experiences
3. **Digital Peace Promotion**: The system actively encourages peaceful communication patterns and helps users rephrase aggressive messages
4. **Accessibility**: Free, open-source, and designed to be accessible to anyone facing online challenges
5. **Education & Awareness**: Empowers users with knowledge about cyber safety and digital ethics

### Social Impact

- **Reduces Cyberbullying**: By detecting toxic language and suggesting peaceful alternatives, the system helps prevent harmful interactions
- **Supports Mental Health**: Sentiment analysis and empathetic responses provide immediate emotional support
- **Prevents Cybercrime**: Early detection of threats helps users avoid scams, phishing, and fraud
- **Promotes Digital Literacy**: Educates users about responsible online behavior and legal consequences
- **Fosters Inclusive Communities**: Encourages respectful communication that includes all voices

### Ethical Design Principles

- **No Personal Data Storage**: User messages are processed in real-time without storage
- **Transparency**: All AI decisions are explainable, showing users why certain flags were raised
- **User Autonomy**: "Pause & Reflect" gives users control over their communication choices
- **Non-Surveillance**: The system supports users without monitoring or reporting to authorities
- **Privacy-First**: No external APIs, no data collection, fully local processing

---

## 🤖 ML and GenAI Explanation

### 1. Sentiment & Stress Model

**Technology**: Logistic Regression with TF-IDF Vectorization

**How It Works**:
- Text preprocessing: Converts input to lowercase, removes special characters
- Feature extraction: Uses TF-IDF (Term Frequency-Inverse Document Frequency) to convert text into numerical features
- Classification: Logistic Regression model classifies messages into five emotional states:
  - **Calm**: Peaceful, positive, or neutral states
  - **Stressed**: Anxious, overwhelmed, or pressured states
  - **Angry**: Frustrated, irritated, or agitated states
  - **Distressed**: Hurt, vulnerable, or suffering states
  - **Panic**: High-intensity distress / panic signals (PoC)

**Stress Score (PoC)**:
- A simple, explainable score computed from class probabilities (stressed/distressed/panic).

**Why This Approach**:
- Lightweight and fast for real-time processing
- Interpretable results (confidence scores for each class)
- No external dependencies or API calls required
- Can be trained on domain-specific data for better accuracy

**Training Data**:
The model is trained on synthetic data aligned with peace-focused scenarios. In production, this would be replaced with real-world datasets from mental health and conflict resolution domains.

### 2. Toxicity & Hate Speech Detection

**Technology**: Hybrid ML (Naive Bayes) + Rule-Based Classifier

**How It Works**:
- **ML Component**: Multinomial Naive Bayes classifier trained on toxic/non-toxic examples
- **Rule-Based Component**: Pattern matching for known toxic phrases and hate speech keywords
- **Hybrid Scoring**: Combines ML probability (60%) with rule-based scores (40%) for robust detection

**Features**:
- Detects abusive language, threats, and hate speech
- Provides risk levels (low, medium, high)
- Explains why content was flagged
- Identifies escalation risks

**Why Hybrid Approach**:
- ML catches nuanced patterns learned from data
- Rules catch known harmful phrases that might be missed
- Combined approach reduces false positives and negatives
- More transparent and explainable than pure ML

### 3. GenAI-Inspired Response Generation

**Technology**: Template-Driven Natural Language Generation

**How It Works**:
- **Context stacking**: sentiment + stress + toxicity + cyber threat + conflict risk + peace score
- **Template selection**: picks safe, peace-first responses aligned with the current context
- **Peace nudges**: suggests calmer replacements and a rewrite preview when useful

### 4. Emotional Escalation Prediction (Conflict Risk Score)

**Technology**: Trend-based scoring (explainable heuristics over recent session signals)

**How It Works**:
- Uses **in-session memory** of recent sentiment intensity, stress, toxicity, and cyber risk
- Computes a **Conflict Risk Score** in \([0,1]\) and a band: low / medium / high
- Produces plain-language reasons (e.g., “intensity trending upward”)

### 5. Digital Peace Score

**What it is**:
- A real-time peace index \([0,1]\) that rewards de-escalation and safer behavior.
- Shown in the UI to encourage self-reflection and kinder responses.

### 6. Crisis Mode (Non-medical)

**When it activates**:
- High-confidence panic/distress, high-risk harmful language, or high-severity cyber threats (e.g., blackmail).

**What it does**:
- Offers grounding steps and generic safety resources (no diagnosis; not medical advice).
- **Personalization**: Adapts language to match user's emotional state
- **Peaceful Rephrasing**: Suggests alternative ways to express feelings without harm

**Key Features**:
- Empathetic responses that validate emotions
- Contextual guidance based on detected issues
- Peaceful conflict resolution suggestions
- Educational content about cyber safety

**Why Template-Based (Not LLM)**:
- **Privacy**: No data sent to external APIs
- **Control**: Ensures responses align with peace values
- **Reliability**: Consistent, predictable outputs
- **Transparency**: Users can see how responses are generated
- **Cost**: No API costs, fully local

**Future Enhancement**: Could integrate open-source LLMs (like Llama, Mistral) for more natural language generation while maintaining privacy.

---

## 🔒 Cybersecurity Innovation

### 1. Cyber Threat Detection

**Capabilities**:
- **Phishing Detection**: Identifies common phishing keywords and patterns
- **Scam Identification**: Detects "too good to be true" offers and fraud indicators
- **Impersonation Alerts**: Flags messages claiming to be from banks, services, or organizations
- **Suspicious Link Detection**: Identifies shortened URLs and suspicious domains
- **Fraud Prevention**: Detects requests for money transfers, gift cards, or financial information

**How It Works**:
- Keyword-based pattern matching for known threat indicators
- Risk scoring system (low, medium, high)
- Immediate safety guidance when threats are detected
- Educational recommendations for staying safe

### 2. Digital Ethics & Cyber Law Awareness

**Educational Modules**:
- **Cyberbullying Awareness**: What it is, how to respond, legal consequences
- **Privacy Protection**: Password security, two-factor authentication, privacy settings
- **Digital Citizenship**: Responsible online behavior, intellectual property, misinformation
- **Legal Consequences**: Understanding laws around harassment, defamation, and cybercrime

**Approach**:
- Proactive education rather than reactive punishment
- Accessible explanations of complex legal concepts
- Emphasis on prevention and peaceful resolution
- Promotes understanding over fear

### 3. Secure-by-Design Architecture

**Security Features**:
- **No Data Storage**: Messages processed in real-time, never stored
- **Local Processing**: All ML models run locally, no external API calls
- **Transparent AI**: Users see exactly why flags were raised
- **Privacy-First**: No tracking, no analytics, no user profiling
- **Open Source**: Code is auditable, ensuring no hidden surveillance

---

## 🏗️ System Architecture

### Overview

```
┌─────────────────┐
│  React Frontend │
│  (Chat UI)      │
└────────┬────────┘
         │ HTTP/REST
         ▼
┌─────────────────┐
│  Flask Backend  │
│  (API Server)   │
└────────┬────────┘
         │
         ├──► Sentiment Analyzer (ML)
         ├──► Toxicity Detector (Hybrid ML + Rules)
         ├──► Threat Detector (Rule-Based)
         └──► Response Generator (Template-Based)
```

### Component Breakdown

#### Frontend (React)
- **ChatInterface**: Main chat UI with message history
- **ExplanationPanel**: Real-time AI analysis display
- **Pause & Reflect**: Warning system for potentially harmful messages
- **Header**: Branding and navigation

#### Backend (Flask)
- **app.py**: Main Flask application with REST API endpoints
- **ML Models**:
  - `sentiment_analyzer.py`: Logistic Regression sentiment classifier
  - `toxicity_detector.py`: Hybrid ML + rule-based toxicity detection
  - `response_generator.py`: Template-driven response generation
- **Cybersecurity**:
  - `threat_detector.py`: Cyber threat identification
  - `cyber_awareness.py`: Educational content module

### Processing Pipeline

```
User Input
    │
    ▼
[Sentiment Analysis] ──► Emotional State (calm/stressed/angry/distressed)
    │
    ▼
[Toxicity Detection] ──► Is Toxic? Risk Level? Reasons?
    │
    ▼
[Threat Detection] ──► Cyber Threats? Risk Level? Recommendations?
    │
    ▼
[Response Generation] ──► Contextual, Empathetic Response
    │
    ▼
[Pause & Reflect Check] ──► Needs Warning? Show Explanation Panel
    │
    ▼
User Response (with AI Explanation)
```

### Data Flow

1. **User sends message** → Frontend sends POST to `/api/analyze`
2. **Backend processes** → Runs through all ML models sequentially
3. **Results combined** → Sentiment + Toxicity + Threat data merged
4. **Response generated** → Context-aware empathetic reply created
5. **Frontend displays** → Shows response + explainable AI panel
6. **If flagged** → Pause & Reflect modal appears with options

---

## 🚀 Setup Instructions

### Prerequisites

- **Python 3.8+** (for backend)
- **Node.js 16+** and **npm** (for frontend)
- **Git** (for cloning repository)

### Quick Start (Windows - Recommended!)

**Just double-click `run.bat`** - It will:
- ✅ Check for Python and Node.js
- ✅ Install all dependencies automatically
- ✅ Run both backend and frontend servers
- ✅ Open separate windows for each server

The application will be available at `http://localhost:3000`

### Step 1: Clone Repository

```bash
git clone <repository-url>
cd SAAHAYAK_ai
```

### Step 2: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# The ML models will train automatically on first run
# This may take a few seconds
```

### Step 3: Frontend Setup

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install
```

### Step 4: Run the Application

#### Option A: Automated (Windows)
**Double-click `run.bat`** - Installs dependencies and runs both servers automatically!

#### Option B: Manual (All Platforms)

**Terminal 1 - Start Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # macOS/Linux
python app.py
```
Backend will run on `http://localhost:5000`

**Terminal 2 - Start Frontend:**
```bash
cd frontend
npm start
```
Frontend will run on `http://localhost:3000` and automatically open in browser

### Step 5: Access the Application

Open your browser and navigate to `http://localhost:3000`

### Troubleshooting

**Backend Issues:**
- Ensure Python 3.8+ is installed: `python --version`
- If port 5000 is busy, change it in `backend/app.py`: `app.run(port=5001)`
- ML models train on first run - this is normal and takes a few seconds

**Frontend Issues:**
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and reinstall: `rm -rf node_modules && npm install`
- Ensure backend is running before starting frontend

**Model Training:**
- Models are saved in `backend/ml_models/models/` after first training
- To retrain, delete `.pkl` files in that directory

---

## ⚖️ Ethical AI Considerations

### Transparency

- **Explainable AI**: All decisions are explained to users in simple terms
- **Visible Analysis**: Users see sentiment scores, toxicity flags, and threat detections
- **Open Source**: Code is available for audit and review

### Privacy

- **No Data Storage**: Messages are processed in real-time and never stored
- **No External APIs**: All processing happens locally
- **No Tracking**: No analytics, cookies, or user profiling
- **No Personal Information**: System doesn't request or store personal data

### User Autonomy

- **Pause & Reflect**: Users always have the choice to proceed or rephrase
- **No Enforcement**: System provides guidance but doesn't block or censor
- **Educational Focus**: Empowers users with knowledge rather than restrictions

### Bias Mitigation

- **Diverse Training Data**: Models trained on varied examples (in production)
- **Rule-Based Safeguards**: Hybrid approach reduces ML bias
- **Regular Updates**: Models can be retrained with new data

### Limitations & Disclaimers

- **PoC Level**: This is a proof of concept, not production-ready
- **Accuracy**: ML models have limitations and may produce false positives/negatives
- **Not a Replacement**: Not a substitute for professional mental health or legal support
- **Educational Tool**: Designed for awareness and prevention, not enforcement

### Ethical AI Statement

> "Sahaayak AI is designed to promote peace, empathy, and cyber safety. It does not surveil, censor, or report users. Instead, it empowers individuals with knowledge, support, and tools for peaceful digital communication. The system respects user autonomy, privacy, and dignity while providing intelligent guidance for navigating online challenges."

---

## 🔮 Future Scope

### Short-Term Enhancements

1. **Improved ML Models**:
   - Train on real-world datasets from mental health and conflict resolution domains
   - Fine-tune models for better accuracy
   - Add multilingual support (Hindi, Spanish, etc.)

2. **Enhanced Response Generation**:
   - Integrate open-source LLMs (Llama, Mistral) for more natural responses
   - Maintain privacy with local LLM deployment
   - Context memory for multi-turn conversations

3. **Advanced Features**:
   - Voice input/output support
   - Mobile app (React Native)
   - Browser extension for real-time web page analysis

### Medium-Term Goals

1. **Platform Integration**:
   - Browser extension for social media platforms
   - API for third-party integrations
   - WhatsApp/Telegram bot integration

2. **Community Features**:
   - Peer support network (with privacy safeguards)
   - Community-driven peace initiatives
   - Resource library for cyber safety

3. **Advanced Cybersecurity**:
   - Real-time link scanning
   - Image analysis for deepfakes
   - Advanced phishing detection with ML

### Long-Term Vision

1. **Global Impact**:
   - Multilingual support for 50+ languages
   - Cultural adaptation for different regions
   - Partnerships with NGOs and educational institutions

2. **Research & Development**:
   - Collaboration with AI ethics researchers
   - Publication of findings on digital peace
   - Open-source contributions to AI safety

3. **Scalability**:
   - Cloud deployment options
   - API for developers
   - Enterprise solutions for organizations

### Technical Roadmap

- **Q1**: Improved ML models, multilingual support
- **Q2**: LLM integration, mobile app
- **Q3**: Platform integrations, browser extension
- **Q4**: Advanced cybersecurity features, global deployment

---

## 📝 License

This project is open-source and available under the MIT License. See LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please read CONTRIBUTING.md (to be added) for guidelines.

## 📧 Contact

For questions, suggestions, or collaboration opportunities, please open an issue on the repository.

---

## 🙏 Acknowledgments

- Built with ❤️ for the "Create for Peace" initiative
- Inspired by the need for empathy and safety in digital spaces
- Dedicated to all those working towards a more peaceful online world

---

**"In a world where you can be anything, be peaceful."** 🕊️

---

*Last Updated: 2026*
