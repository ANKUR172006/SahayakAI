"""
Emotional Escalation Prediction (PoC)

Predicts whether a conversation may escalate using *trends* across messages.
Outputs a Conflict Risk Score in [0, 1] plus human-readable reasons.
"""

from __future__ import annotations

from typing import Dict, List, Tuple


SENTIMENT_SEVERITY = {
    "calm": 0.0,
    "stressed": 0.35,
    "angry": 0.7,
    "distressed": 0.75,
    "panic": 0.95,
}


def _trend(values: List[float]) -> float:
    """Simple slope proxy (last - first) for short windows."""
    if len(values) < 2:
        return 0.0
    return values[-1] - values[0]


class ConflictPredictor:
    """
    Combines emotional trajectory + toxicity + cyber risk into a single score.
    This is intentionally simple, explainable, and local-only.
    """

    def score(
        self,
        *,
        sentiments: List[str],
        stress_scores: List[float],
        toxicity_scores: List[float],
        threat_scores: List[int],
    ) -> Dict:
        reasons: List[str] = []

        # Convert sentiments to severity
        sev = [SENTIMENT_SEVERITY.get(s, 0.2) for s in sentiments[-6:]]
        sev_trend = _trend(sev)
        stress_trend = _trend(stress_scores[-6:])

        recent_tox = max(toxicity_scores[-3:] or [0.0])
        recent_threat = max(threat_scores[-3:] or [0])

        base = 0.0
        base += max(sev[-1:] or [0.0]) * 0.45
        base += min(max(recent_tox, 0.0), 1.0) * 0.35
        base += (0.12 if recent_threat >= 3 else 0.06 if recent_threat > 0 else 0.0)
        base += max(0.0, sev_trend) * 0.2
        base += max(0.0, stress_trend) * 0.15

        # Clamp
        score = max(0.0, min(1.0, base))

        if sev_trend > 0.15:
            reasons.append("Your emotional tone is trending upward in intensity across recent messages.")
        if recent_tox >= 0.4:
            reasons.append("Recent wording shows signals of harmful or escalating language.")
        if recent_threat > 0:
            reasons.append("Cyber-risk indicators are present, which can increase conflict and stress.")
        if (sentiments[-1] if sentiments else "") in ("angry", "panic"):
            reasons.append("High-arousal emotional state detected (anger/panic).")

        # Risk band
        if score >= 0.75:
            band = "high"
        elif score >= 0.45:
            band = "medium"
        else:
            band = "low"

        return {
            "conflict_risk_score": round(score, 3),
            "risk_band": band,
            "reasons": reasons or ["Low conflict escalation signals in recent messages."],
        }

