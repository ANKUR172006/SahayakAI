"""
GenAI-Inspired Response Generation Engine
Template-driven natural language generation with context-aware empathetic replies
"""

import random
from typing import Dict, List

class ResponseGenerator:
    """
    Template-based response generator that creates empathetic, contextual responses
    Inspired by GenAI principles but without external LLM APIs
    """
    
    def __init__(self):
        # Response templates organized by context
        self.templates = {
            'calm': [
                "I'm glad to hear you're feeling peaceful. How can I support you today?",
                "It's wonderful that you're in a calm state. Is there anything specific you'd like to discuss?",
                "I appreciate you sharing your peaceful feelings. I'm here to help with anything you need.",
            ],
            'stressed': [
                "I understand you're feeling stressed. Take a deep breath - you're not alone in this.",
                "It sounds like you're going through a lot right now. Would you like to talk about what's causing the stress?",
                "Stress can be overwhelming, but remember that this feeling will pass. What's on your mind?",
                "I hear that you're feeling anxious. Let's work through this together, one step at a time.",
            ],
            'angry': [
                "I can sense you're feeling angry right now. It's okay to feel this way. Would you like to talk about what's bothering you?",
                "Anger is a valid emotion. Before we continue, let's take a moment to breathe. What would help you feel better?",
                "I understand you're upset. Let's find a peaceful way to express what you're feeling. Can you tell me more?",
            ],
            'distressed': [
                "I'm truly sorry you're going through such a difficult time. You matter, and your feelings are valid.",
                "It sounds like you're in a lot of pain right now. Please know that you're not alone, and I'm here to listen.",
                "I can hear how much you're hurting. Would you like to share what's causing this distress? I'm here to support you.",
                "Your pain matters. Let's work through this together. What would help you feel safer right now?",
            ],
            'panic': [
                "I hear panic in your words. Let's slow things down together: take one slow breath in… and out.",
                "You're not alone. If you're panicking, we can do a quick grounding step together. Want to try it?",
                "This sounds intense. Let's focus on safety and calming your body first — then we can handle the situation.",
            ],
            'toxic_warning': [
                "I notice your message contains language that might be harmful. Let's pause and reflect - would you like to rephrase this in a more peaceful way?",
                "I understand you're upset, but the language used could hurt others. Can we find a kinder way to express what you're feeling?",
                "Before sending this, let's consider how it might affect others. Would you like help rephrasing this message?",
            ],
            'threat_detected': [
                "I've detected potential cyber safety concerns in your message. Let me help you understand the risks and stay safe online.",
                "This message might involve cyber threats. Let's pause and make sure you're protected before proceeding.",
                "I'm concerned about potential cybersecurity risks here. Would you like guidance on staying safe?",
            ],
            'general_help': [
                "I'm here to help you navigate this situation peacefully. What would you like to discuss?",
                "Let's work together to find a solution that promotes peace and understanding. How can I assist you?",
                "I'm listening and ready to support you. What's on your mind?",
            ]
        }

        # Minimal bilingual templates (English + Hindi) for PoC
        self.i18n_templates = {
            "hi": {
                "general_help": [
                    "मैं आपकी मदद के लिए यहाँ हूँ—शांति और समझ के साथ। आप क्या साझा करना चाहेंगे?",
                    "आइए मिलकर शांतिपूर्ण समाधान ढूँढें। मैं कैसे सहायता कर सकता/सकती हूँ?",
                ],
                "stressed": [
                    "मैं समझ सकता/सकती हूँ कि आप तनाव में हैं। एक गहरी साँस लें—आप अकेले नहीं हैं।",
                    "यह भारी लग रहा है। क्या आप बताना चाहेंगे कि तनाव किस वजह से बढ़ रहा है?",
                ],
                "angry": [
                    "आपका गुस्सा समझ में आता है। चलिए एक पल रुककर शांत तरीके से बात करते हैं।",
                    "गुस्सा होना स्वाभाविक है—क्या आप चाहेंगे कि हम इसे सम्मानजनक शब्दों में व्यक्त करें?",
                ],
                "distressed": [
                    "मुझे अफ़सोस है कि आप इतना मुश्किल समय झेल रहे हैं। आपकी भावनाएँ महत्वपूर्ण हैं।",
                    "आप अकेले नहीं हैं। मैं सुनने और सहारा देने के लिए यहाँ हूँ।",
                ],
                "panic": [
                    "आपके शब्दों में घबराहट दिख रही है। चलिए धीरे-धीरे साँस लें—अंदर… और बाहर।",
                    "पहले सुरक्षा और शांति पर ध्यान दें, फिर हम समस्या सुलझाएँगे।",
                ],
                "toxic_warning": [
                    "आपके संदेश में कुछ ऐसे शब्द हैं जो किसी को चोट पहुँचा सकते हैं। क्या आप इसे शांतिपूर्वक दोबारा लिखना चाहेंगे?",
                ],
                "threat_detected": [
                    "यह संदेश साइबर सुरक्षा के लिहाज़ से जोखिमभरा लग रहा है। मैं आपको सुरक्षित रहने के लिए मार्गदर्शन दे सकता/सकती हूँ।",
                ],
            }
        }
        
        # Peaceful rephrasing templates
        self.rephrasing_templates = {
            'aggressive': [
                ("I hate you", "I'm feeling very upset right now, and I'd like to understand why we're having this conflict."),
                ("You're stupid", "I disagree with your perspective, and I'd like to discuss this respectfully."),
                ("Shut up", "I'd appreciate some space to think, or could we continue this conversation later?"),
                ("I don't care", "This isn't a priority for me right now, but I respect that it matters to you."),
            ],
            'general': [
                "Consider expressing your feelings using 'I' statements instead of 'you' statements.",
                "Try focusing on the issue rather than attacking the person.",
                "Take a moment to breathe before responding.",
                "Ask yourself: 'Will this message promote understanding or create more conflict?'",
            ]
        }
    
    def generate(
        self,
        user_message: str,
        sentiment: Dict,
        toxicity: Dict,
        threat: Dict,
        *,
        language: str = "en",
        conflict_risk: Dict | None = None,
        peace_score: float | None = None,
        crisis: Dict | None = None,
        community_impact: Dict | None = None,
        nudges: Dict | None = None,
    ) -> Dict:
        """
        Generate contextual, empathetic response based on analysis results
        """
        # Determine primary context
        lang = (language or "en").lower()
        tset = self.i18n_templates.get(lang)

        def pick(key: str):
            if tset and key in tset:
                return random.choice(tset[key])
            return random.choice(self.templates.get(key, self.templates["general_help"]))

        if threat['is_threat']:
            context = 'threat_detected'
            base_response = pick('threat_detected')
            explanation = f"Cybersecurity concern detected: {', '.join(threat['reasons'])}"
            suggestions = threat.get('recommendations', [])
        
        elif toxicity['is_toxic']:
            context = 'toxic_warning'
            base_response = pick('toxic_warning')
            explanation = f"Toxicity detected ({toxicity['risk_level']} risk): {', '.join(toxicity['reasons'])}"
            suggestions = [
                "Take a moment to breathe before responding",
                "Express your feelings using 'I' statements",
                "Focus on the issue, not the person",
                "Consider if this message promotes peace or conflict"
            ]
        
        else:
            # Use sentiment to guide response
            sentiment_type = sentiment.get('sentiment', 'calm')
            context = sentiment_type
            base_response = pick(sentiment_type) if sentiment_type in ("calm", "stressed", "angry", "distressed", "panic") else pick("general_help")
            explanation = f"Detected emotional state: {sentiment['emotional_state']} (confidence: {sentiment['confidence']:.1%})"
            suggestions = []
        
        # Add cyber awareness if threat detected
        if threat['is_threat']:
            base_response += f" {threat.get('guidance', '')}"
        
        # Add peaceful suggestions if toxic
        if toxicity['is_toxic']:
            base_response += " Remember, peaceful communication helps resolve conflicts better."

        # Crisis mode overlay (non-medical)
        if crisis and crisis.get("active"):
            base_response += " If you can, let's prioritize safety right now."
            suggestions = suggestions + crisis.get("steps", []) + crisis.get("resources", [])
            explanation += " | Crisis Mode: " + "; ".join(crisis.get("reasons", []))

        # Add conflict / peace meta
        if conflict_risk and isinstance(conflict_risk, dict):
            explanation += f" | Conflict Risk: {conflict_risk.get('risk_band', 'n/a')} ({conflict_risk.get('conflict_risk_score', 'n/a')})"
        if peace_score is not None:
            explanation += f" | Digital Peace Score: {round(float(peace_score), 2)}"

        # Add nudges (rewrite preview)
        if nudges and nudges.get("rewrite_preview"):
            suggestions = suggestions + [f"Rewrite preview: “{nudges['rewrite_preview']}”"]

        # Community impact simulation (text-only PoC)
        if community_impact and community_impact.get("summary"):
            suggestions = suggestions + [community_impact["summary"]]
        
        return {
            "message": base_response,
            "explanation": explanation,
            "suggestions": suggestions,
            "context": context
        }
    
    def suggest_peaceful_rephrase(self, message: str) -> Dict:
        """
        Suggest peaceful rephrasing for aggressive messages
        """
        message_lower = message.lower()
        
        # Check for specific aggressive patterns
        for aggressive, peaceful in self.rephrasing_templates['aggressive']:
            if aggressive.lower() in message_lower:
                return {
                    "suggested": peaceful,
                    "reason": "This rephrasing expresses your feelings while maintaining respect and promoting understanding."
                }
        
        # General rephrasing guidance
        general_tip = random.choice(self.rephrasing_templates['general'])
        
        # Simple rephrasing attempt
        rephrased = message
        rephrased = rephrased.replace("you're wrong", "I see it differently")
        rephrased = rephrased.replace("you don't understand", "let me explain my perspective")
        rephrased = rephrased.replace("that's stupid", "I disagree with that approach")
        
        return {
            "suggested": rephrased if rephrased != message else f"{message} (Consider: {general_tip})",
            "reason": general_tip
        }
