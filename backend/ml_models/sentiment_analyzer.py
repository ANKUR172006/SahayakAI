"""
Sentiment Analysis Model
Uses Logistic Regression for sentiment classification
"""

import re
import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import os

class SentimentAnalyzer:
    """
    Lightweight ML model for sentiment analysis
    Classifies messages into: calm, stressed, angry, distressed, panic
    """
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.model = None
        self.model_path = os.path.join(os.path.dirname(__file__), 'models', 'sentiment_model.pkl')
        self.vectorizer_path = os.path.join(os.path.dirname(__file__), 'models', 'sentiment_vectorizer.pkl')
        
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
        Train sentiment analysis model with synthetic data
        In production, this would use a real dataset
        """
        # Synthetic training data aligned with peace theme
        training_data = {
            'calm': [
                "I feel good today", "Thank you for your help", "Everything is fine",
                "I appreciate your support", "Have a nice day", "I'm doing well",
                "Thanks for understanding", "I'm grateful", "Peace and love",
                "I feel peaceful", "Thank you", "I'm okay", "No worries",
                "I understand", "That makes sense", "I agree", "Sounds good"
            ],
            'stressed': [
                "I'm feeling overwhelmed", "This is too much", "I can't handle this",
                "I'm worried about everything", "I feel anxious", "I'm stressed out",
                "I don't know what to do", "I'm under pressure", "I feel tense",
                "I'm nervous", "I'm concerned", "This is stressful", "I'm panicking",
                "I feel pressured", "I'm struggling", "I'm exhausted"
            ],
            'angry': [
                "I'm so angry", "This makes me furious", "I hate this",
                "I'm really mad", "This is infuriating", "I'm annoyed",
                "This is ridiculous", "I'm frustrated", "I can't stand this",
                "This is unacceptable", "I'm irritated", "This is unfair",
                "I'm upset", "This is wrong", "I'm fed up"
            ],
            'distressed': [
                "I'm really hurt", "This is devastating", "I feel broken",
                "I'm in pain", "I'm suffering", "I feel hopeless",
                "I'm depressed", "I can't go on", "I'm devastated",
                "I feel lost", "I'm crying", "I'm heartbroken", "I'm desperate",
                "I feel alone", "I'm scared", "I'm terrified"
            ],
            'panic': [
                "I can't breathe", "I'm having a panic attack", "I'm panicking right now",
                "My heart is racing", "I feel like I'm dying", "I need help now",
                "I can't calm down", "I'm freaking out", "Everything feels unsafe",
                "I'm overwhelmed and shaking", "I feel trapped", "I can't think clearly"
            ]
        }
        
        # Prepare training data
        texts = []
        labels = []
        
        for sentiment, examples in training_data.items():
            for text in examples:
                texts.append(self.preprocess_text(text))
                labels.append(sentiment)
        
        # Vectorize texts
        X = self.vectorizer.fit_transform(texts)
        y = np.array(labels)
        
        # Train model
        self.model = LogisticRegression(max_iter=1000, random_state=42)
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
    
    def analyze(self, text):
        """
        Analyze sentiment of input text
        Returns: dict with sentiment, confidence, and emotional_state
        """
        processed_text = self.preprocess_text(text)
        
        if not processed_text:
            return {
                "sentiment": "calm",
                "confidence": 0.0,
                "emotional_state": "neutral"
            }
        
        # Vectorize and predict
        X = self.vectorizer.transform([processed_text])
        prediction = self.model.predict(X)[0]
        probabilities = self.model.predict_proba(X)[0]
        
        # Get confidence
        confidence = float(max(probabilities))
        
        # Map sentiment to emotional state
        emotional_states = {
            'calm': 'peaceful',
            'stressed': 'anxious',
            'angry': 'agitated',
            'distressed': 'vulnerable',
            'panic': 'panicked'
        }
        
        return {
            "sentiment": prediction,
            "confidence": round(confidence, 3),
            "emotional_state": emotional_states.get(prediction, 'neutral'),
            "all_probabilities": {
                label: round(float(prob), 3) 
                for label, prob in zip(self.model.classes_, probabilities)
            }
        }
