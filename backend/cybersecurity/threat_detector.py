"""
Cyber Threat Detection Module
Detects phishing, scams, impersonation, suspicious links, and fraud
"""

import re
from typing import Dict, List

class ThreatDetector:
    """
    Detects cyber threats and provides immediate safety guidance
    Focuses on prevention and awareness
    """
    
    def __init__(self):
        # Phishing indicators
        self.phishing_keywords = [
            'verify your account', 'suspended', 'click here immediately',
            'urgent action required', 'confirm your identity', 'update payment',
            'your account will be closed', 'limited time offer', 'act now',
            'click below', 'verify now', 'account verification needed'
        ]
        
        # Scam indicators
        self.scam_keywords = [
            'you have won', 'claim your prize', 'free money', 'no fees',
            'guaranteed return', 'get rich quick', 'work from home',
            'make money fast', 'congratulations you won', 'claim now',
            'limited offer', 'exclusive deal', 'secret method'
        ]
        
        # Impersonation indicators
        self.impersonation_keywords = [
            'this is your bank', 'this is microsoft', 'this is amazon',
            'this is paypal', 'this is your service provider',
            'we detected suspicious activity', 'your account has been compromised'
        ]
        
        # Suspicious link patterns
        self.suspicious_link_patterns = [
            r'bit\.ly', r'tinyurl', r'short\.link', r'goo\.gl',
            r'http://[^/]+\.tk', r'http://[^/]+\.ml', r'http://[^/]+\.ga'
        ]
        
        # Fraud indicators
        self.fraud_keywords = [
            'send money', 'wire transfer', 'gift cards', 'cryptocurrency',
            'western union', 'moneygram', 'urgent payment', 'overdue payment',
            'tax refund', 'irs', 'social security', 'suspended ssn'
        ]

        # Blackmail / sextortion indicators (PoC-safe keyword match)
        self.blackmail_keywords = [
            'send bitcoin', 'pay in crypto', 'i will leak', 'i will publish',
            'nudes', 'sextortion', 'blackmail', 'expose you', 'share your photos',
            'i have your webcam', 'i recorded you'
        ]

        # Account takeover indicators
        self.account_takeover_keywords = [
            'your password was changed', 'unrecognized login', 'new login from',
            'account takeover', 'compromised account', 'reset your password',
            '2fa code', 'one-time password', 'otp', 'verification code'
        ]
        
        # Guidance messages
        self.guidance = {
            'phishing': "Never click on suspicious links or provide personal information. Legitimate organizations won't ask for sensitive data via email or message.",
            'scam': "If something sounds too good to be true, it probably is. Be cautious of unsolicited offers and requests for money.",
            'impersonation': "Always verify the identity of the person or organization contacting you. Contact them directly through official channels.",
            'suspicious_link': "Be cautious of shortened or suspicious links. Hover over links to see the actual destination before clicking.",
            'fraud': "Never send money or provide financial information to unknown parties. When in doubt, verify through official channels."
            ,
            'blackmail': "Do not pay. Preserve evidence (screenshots, messages). Block/report the account on the platform and consider contacting local cybercrime support.",
            'account_takeover': "Secure your account: reset your password from the official site, enable 2FA, review login activity, and notify the service provider immediately.",
        }
    
    def detect(self, text: str) -> Dict:
        """
        Detect cyber threats in the message
        Returns: dict with is_threat, threat_types, risk_level, and recommendations
        """
        text_lower = text.lower()
        threat_types = []
        risk_score = 0
        
        # Check for phishing
        phishing_matches = sum(1 for keyword in self.phishing_keywords if keyword in text_lower)
        if phishing_matches > 0:
            threat_types.append('phishing')
            risk_score += phishing_matches * 2
        
        # Check for scams
        scam_matches = sum(1 for keyword in self.scam_keywords if keyword in text_lower)
        if scam_matches > 0:
            threat_types.append('scam')
            risk_score += scam_matches * 2
        
        # Check for impersonation
        impersonation_matches = sum(1 for keyword in self.impersonation_keywords if keyword in text_lower)
        if impersonation_matches > 0:
            threat_types.append('impersonation')
            risk_score += impersonation_matches * 3
        
        # Check for suspicious links
        link_matches = sum(1 for pattern in self.suspicious_link_patterns if re.search(pattern, text_lower))
        if link_matches > 0:
            threat_types.append('suspicious_link')
            risk_score += link_matches * 2
        
        # Check for fraud
        fraud_matches = sum(1 for keyword in self.fraud_keywords if keyword in text_lower)
        if fraud_matches > 0:
            threat_types.append('fraud')
            risk_score += fraud_matches * 3

        # Check for blackmail / sextortion
        blackmail_matches = sum(1 for keyword in self.blackmail_keywords if keyword in text_lower)
        if blackmail_matches > 0:
            threat_types.append('blackmail')
            risk_score += blackmail_matches * 4

        # Check for account takeover signals
        ato_matches = sum(1 for keyword in self.account_takeover_keywords if keyword in text_lower)
        if ato_matches > 0:
            threat_types.append('account_takeover')
            risk_score += ato_matches * 3
        
        is_threat = len(threat_types) > 0
        
        # Determine risk level
        if risk_score >= 5:
            risk_level = "high"
        elif risk_score >= 2:
            risk_level = "medium"
        else:
            risk_level = "low"
        
        # Generate reasons
        reasons = []
        if 'phishing' in threat_types:
            reasons.append(f"Phishing indicators detected ({phishing_matches} matches)")
        if 'scam' in threat_types:
            reasons.append(f"Scam indicators detected ({scam_matches} matches)")
        if 'impersonation' in threat_types:
            reasons.append(f"Impersonation indicators detected ({impersonation_matches} matches)")
        if 'suspicious_link' in threat_types:
            reasons.append(f"Suspicious link patterns found ({link_matches} matches)")
        if 'fraud' in threat_types:
            reasons.append(f"Fraud indicators detected ({fraud_matches} matches)")
        if 'blackmail' in threat_types:
            reasons.append(f"Blackmail/extortion indicators detected ({blackmail_matches} matches)")
        if 'account_takeover' in threat_types:
            reasons.append(f"Account-takeover indicators detected ({ato_matches} matches)")
        
        # Generate recommendations
        recommendations = []
        for threat_type in threat_types:
            if threat_type in self.guidance:
                recommendations.append(self.guidance[threat_type])
        
        # Add general cyber safety tips
        if is_threat:
            recommendations.extend([
                "Verify the source through official channels",
                "Never share passwords or personal information",
                "Report suspicious activity to relevant authorities",
                "When in doubt, don't click or respond"
            ])
        
        # Generate guidance message
        guidance = ""
        if threat_types:
            primary_threat = threat_types[0]
            guidance = self.guidance.get(primary_threat, "Please exercise caution with this message.")
        
        return {
            "is_threat": is_threat,
            "threat_types": threat_types,
            "risk_level": risk_level,
            "risk_score": risk_score,
            "reasons": reasons if reasons else ["No cyber threats detected"],
            "recommendations": recommendations,
            "guidance": guidance
        }
