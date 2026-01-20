"""
Crisis Mode (PoC)

Activated when:
- panic/distressed detected with high confidence, OR
- severe toxicity / self-harm language patterns, OR
- cyber blackmail/extortion signals

Non-medical, grounding-oriented guidance + help resources suggestions (generic).
"""

from __future__ import annotations

from typing import Dict, List


class CrisisMode:
    def evaluate(self, *, sentiment: str, sentiment_conf: float, toxicity_score: float, threat_types: List[str]) -> Dict:
        active = False
        reasons: List[str] = []

        if sentiment in ("panic", "distressed") and sentiment_conf >= 0.65:
            active = True
            reasons.append("High distress/panic signals detected.")

        if toxicity_score >= 0.85:
            active = True
            reasons.append("High-risk harmful language signals detected.")

        if any(t in ("blackmail", "account_takeover") for t in threat_types):
            active = True
            reasons.append("High-severity cyber threat signals detected.")

        if not active:
            return {"active": False, "reasons": [], "steps": [], "resources": []}

        steps = [
            "Pause. Take 3 slow breaths (in 4 seconds, out 6 seconds).",
            "Grounding: name 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste.",
            "If you feel unsafe, reach out to a trusted person nearby right now.",
        ]

        # Non-medical, generic resources note (kept PoC-safe and location-agnostic)
        resources = [
            "If you’re in immediate danger, contact your local emergency number.",
            "If you can, reach out to a trusted friend/family member or a local mental health professional.",
            "For cyber extortion/blackmail: do not pay; preserve evidence; report on the platform; consider contacting local cybercrime support.",
        ]

        return {"active": True, "reasons": reasons, "steps": steps, "resources": resources}

