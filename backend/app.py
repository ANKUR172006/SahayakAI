"""
Sahaayak AI - Main Flask Application
A peace-focused AI assistant for emotional well-being and cyber safety
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from ml_models.sentiment_analyzer import SentimentAnalyzer
from ml_models.toxicity_detector import ToxicityDetector
from ml_models.response_generator import ResponseGenerator
from cybersecurity.threat_detector import ThreatDetector
from cybersecurity.cyber_awareness import CyberAwareness
from core.session_memory import InMemorySessionStore
from core.conflict_predictor import ConflictPredictor
from core.peace_nudging import PeaceNudgingEngine
from core.crisis_mode import CrisisMode

app = Flask(__name__)
CORS(app)

# Initialize ML and cybersecurity modules
sentiment_analyzer = SentimentAnalyzer()
toxicity_detector = ToxicityDetector()
response_generator = ResponseGenerator()
threat_detector = ThreatDetector()
cyber_awareness = CyberAwareness()

# Advanced PeaceTech modules (local, in-memory)
session_store = InMemorySessionStore()
conflict_predictor = ConflictPredictor()
peace_nudger = PeaceNudgingEngine()
crisis_mode = CrisisMode()

@app.route('/')
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "message": "Sahaayak AI is ready to help",
        "version": "1.0.0"
    })

@app.route('/api/analyze', methods=['POST'])
def analyze_message():
    """
    Main analysis endpoint
    Processes user input through the complete pipeline:
    User Input → Sentiment ML → Toxicity Check → Cyber Risk Analysis → Response Generation
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        session_id = (data.get("session_id") or "default").strip()
        language = (data.get("language") or "en").strip().lower()
        
        if not user_message:
            return jsonify({
                "error": "Message cannot be empty"
            }), 400

        # Get session (RAM-only)
        session_store.set_language(session_id, language)
        st = session_store.get(session_id)
        
        # Step 1: Sentiment Analysis
        sentiment_result = sentiment_analyzer.analyze(user_message)
        # Stress proxy (PoC): combine stressed/distressed/panic probabilities
        probs = sentiment_result.get("all_probabilities", {}) or {}
        stress_score = float(probs.get("stressed", 0.0)) * 0.5 + float(probs.get("distressed", 0.0)) * 0.7 + float(probs.get("panic", 0.0)) * 0.9
        stress_score = max(0.0, min(1.0, stress_score))
        
        # Step 2: Toxicity Detection
        toxicity_result = toxicity_detector.detect(user_message)
        
        # Step 3: Cyber Threat Detection
        threat_result = threat_detector.detect(user_message)

        # Step 4: Trend-based conflict escalation prediction (uses session trajectory)
        st.push(
            sentiment=sentiment_result.get("sentiment"),
            stress_score=stress_score,
            toxicity_score=float(toxicity_result.get("confidence", 0.0)),
            threat_score=int(threat_result.get("risk_score", 0)),
        )
        conflict = conflict_predictor.score(
            sentiments=st.sentiments,
            stress_scores=st.stress_scores,
            toxicity_scores=st.toxicity_scores,
            threat_scores=st.threat_scores,
        )
        st.push(conflict_risk_score=float(conflict["conflict_risk_score"]))

        # Step 5: Digital Peace Score (nudges user toward peace)
        # Start from 1.0 and subtract risk; keep smooth over time with simple inertia.
        current_peace = 1.0 - (
            float(conflict["conflict_risk_score"]) * 0.55
            + float(toxicity_result.get("confidence", 0.0)) * 0.35
            + (0.15 if threat_result.get("is_threat") else 0.0)
        )
        current_peace = max(0.0, min(1.0, current_peace))
        prev = float(st.peace_scores[-1]) if st.peace_scores else current_peace
        peace_score = round((prev * 0.65 + current_peace * 0.35), 3)
        st.push(peace_score=peace_score)

        # Step 6: Peace nudging (rewrite suggestions + micro pause)
        nudges = peace_nudger.nudge(
            user_message,
            conflict_risk_score=float(conflict["conflict_risk_score"]),
            toxicity_score=float(toxicity_result.get("confidence", 0.0)),
        )

        # Step 7: Crisis mode
        crisis = crisis_mode.evaluate(
            sentiment=sentiment_result.get("sentiment", "calm"),
            sentiment_conf=float(sentiment_result.get("confidence", 0.0)),
            toxicity_score=float(toxicity_result.get("confidence", 0.0)),
            threat_types=threat_result.get("threat_types", []) or [],
        )

        # Step 8: Community impact simulation (text-based PoC)
        # Idea: show how de-escalation reduces spread potential.
        spread_risk = float(conflict["conflict_risk_score"]) * 0.6 + float(toxicity_result.get("confidence", 0.0)) * 0.4
        spread_risk = max(0.0, min(1.0, spread_risk))
        community_impact = {
            "spread_risk": round(spread_risk, 3),
            "summary": f"Community impact simulation (PoC): estimated toxicity-spread risk = {round(spread_risk*100,1)}%. A calmer rewrite could reduce it.",
        }
        
        # Step 9: Generate Response (context stacking)
        response = response_generator.generate(
            user_message=user_message,
            sentiment=sentiment_result,
            toxicity=toxicity_result,
            threat=threat_result,
            language=language,
            conflict_risk=conflict,
            peace_score=peace_score,
            crisis=crisis,
            community_impact=community_impact,
            nudges=nudges,
        )
        
        # Step 10: Determine if Pause & Reflect is needed (forced micro-pause for high-risk)
        needs_pause = (
            toxicity_result['is_toxic']
            or threat_result['is_threat']
            or sentiment_result['sentiment'] in ['angry', 'distressed', 'panic']
            or conflict.get("risk_band") in ("high",)
        )
        micro_pause_seconds = 5 if float(conflict["conflict_risk_score"]) >= 0.75 else 0
        
        return jsonify({
            "success": True,
            "response": response['message'],
            "sentiment": sentiment_result,
            "stress": {"stress_score": round(stress_score, 3)},
            "toxicity": toxicity_result,
            "threat": threat_result,
            "conflict": conflict,
            "peace": {"peace_score": peace_score},
            "crisis": crisis,
            "nudges": nudges,
            "community_impact": community_impact,
            "needs_pause": needs_pause,
            "micro_pause_seconds": micro_pause_seconds,
            "explanation": response['explanation'],
            "suggestions": response.get('suggestions', [])
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e),
            "message": "An error occurred while processing your message"
        }), 500

@app.route('/api/cyber-awareness', methods=['GET'])
def get_cyber_awareness():
    """Get cyber awareness tips"""
    topic = request.args.get('topic', 'general')
    return jsonify(cyber_awareness.get_tips(topic))

@app.route('/api/peaceful-rephrase', methods=['POST'])
def peaceful_rephrase():
    """Suggest peaceful rephrasing for aggressive messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({"error": "Message cannot be empty"}), 400
        
        rephrased = response_generator.suggest_peaceful_rephrase(user_message)
        
        return jsonify({
            "success": True,
            "original": user_message,
            "suggested": rephrased['suggested'],
            "reason": rephrased['reason']
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
