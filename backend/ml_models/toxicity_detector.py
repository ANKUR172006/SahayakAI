"""
Toxicity and Hate Speech Detection
Hybrid ML + Rule-based classifier
"""

import re
import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import os

class ToxicityDetector:
    """
    Hybrid toxicity detector combining ML and rule-based approaches
    Identifies abusive language, hate speech, and escalation risk
    """
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=500, stop_words='english')
        self.model = None
        self.model_path = os.path.join(os.path.dirname(__file__), 'models', 'toxicity_model.pkl')
        self.vectorizer_path = os.path.join(os.path.dirname(__file__), 'models', 'toxicity_vectorizer.pkl')
        
        # Rule-based patterns for hate speech and toxicity
        self.toxic_patterns = [
            r'\b(kill|die|death|murder|suicide)\b',
            r'\b(stupid|idiot|moron|dumb|retard)\b',
            r'\b(hate|despise|loathe)\b.*\b(you|u)\b',
            r'\b(fuck|shit|damn)\b.*\b(you|off)\b',
            r'\b(worthless|useless|pathetic)\b',
        ]
        
        self.hate_speech_keywords = [
            'racist', 'sexist', 'discriminat', 'prejudice', 'bigot',
            'slur', 'derogatory', 'offensive', 'insult'
        ]
        
        # Initialize or load model
        if os.path.exists(self.model_path) and os.path.exists(self.vectorizer_path):
            self.load_model()
        else:
            self.train_model()
    
    def preprocess_text(self, text):
        """Clean and preprocess text"""
        text = text.lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def train_model(self):
        """
        Train toxicity detection model
        Uses synthetic data aligned with peace theme
        """
        # Training data
        toxic_examples = [
            "you are stupid and worthless",
            "I hate you so much",
            "you should die",
            "you're an idiot",
            "go kill yourself",
            "you're pathetic",
            "I despise you",
            "you're useless",
            "shut up you moron",
            "you're a waste of space"
        ]
        
        non_toxic_examples = [
            "thank you for your help",
            "I appreciate your support",
            "can you help me with this",
            "I understand your point",
            "let's work together",
            "I respect your opinion",
            "thanks for listening",
            "I feel better now",
            "you're very helpful",
            "I'm grateful for your assistance"
        ]
        
        texts = []
        labels = []
        
        for text in toxic_examples:
            texts.append(self.preprocess_text(text))
            labels.append(1)  # Toxic
        
        for text in non_toxic_examples:
            texts.append(self.preprocess_text(text))
            labels.append(0)  # Non-toxic
        
        # Vectorize and train
        X = self.vectorizer.fit_transform(texts)
        y = np.array(labels)
        
        self.model = MultinomialNB()
        self.model.fit(X, y)
        
        # Save model
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        with open(self.model_path, 'wb') as f:
            pickle.dump(self.model, f)
        with open(self.vectorizer_path, 'wb') as f:
            pickle.dump(self.vectorizer, f)
    
    def load_model(self):
        """Load pre-trained model"""
        with open(self.model_path, 'rb') as f:
            self.model = pickle.load(f)
        with open(self.vectorizer_path, 'rb') as f:
            self.vectorizer = pickle.load(f)
    
    def check_patterns(self, text):
        """Rule-based pattern matching"""
        text_lower = text.lower()
        
        # Check toxic patterns
        pattern_matches = sum(1 for pattern in self.toxic_patterns if re.search(pattern, text_lower))
        
        # Check hate speech keywords
        hate_speech_count = sum(1 for keyword in self.hate_speech_keywords if keyword in text_lower)
        
        return pattern_matches, hate_speech_count
    
    def detect(self, text):
        """
        Detect toxicity and hate speech
        Returns: dict with is_toxic, confidence, risk_level, and reasons
        """
        processed_text = self.preprocess_text(text)
        
        if not processed_text:
            return {
                "is_toxic": False,
                "confidence": 0.0,
                "risk_level": "low",
                "reasons": []
            }
        
        # ML-based detection
        X = self.vectorizer.transform([processed_text])
        ml_prediction = self.model.predict(X)[0]
        ml_probability = self.model.predict_proba(X)[0][1]  # Probability of toxic
        
        # Rule-based detection
        pattern_matches, hate_speech_count = self.check_patterns(text)
        
        # Combine ML and rule-based results
        rule_score = min(1.0, (pattern_matches * 0.3 + hate_speech_count * 0.2))
        combined_score = (ml_probability * 0.6 + rule_score * 0.4)
        
        is_toxic = combined_score > 0.4 or ml_prediction == 1
        
        # Determine risk level
        if combined_score > 0.7:
            risk_level = "high"
        elif combined_score > 0.4:
            risk_level = "medium"
        else:
            risk_level = "low"
        
        # Generate reasons
        reasons = []
        if ml_prediction == 1:
            reasons.append("Detected potentially harmful language")
        if pattern_matches > 0:
            reasons.append(f"Found {pattern_matches} concerning pattern(s)")
        if hate_speech_count > 0:
            reasons.append("Contains hate speech indicators")
        
        return {
            "is_toxic": is_toxic,
            "confidence": round(combined_score, 3),
            "risk_level": risk_level,
            "reasons": reasons if reasons else ["No toxicity detected"],
            "ml_score": round(float(ml_probability), 3),
            "rule_score": round(rule_score, 3)
        }
