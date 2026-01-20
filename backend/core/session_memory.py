"""
Ethical, in-session conversation memory (no persistence).

Stores only minimal, non-identifying signals needed for trend analysis:
- last N sentiments / stress levels
- last N toxicity / threat risk levels
- peace score history
- conflict risk history

IMPORTANT: This is RAM-only. Restarting the backend clears everything.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class SessionState:
    session_id: str
    created_at: float = field(default_factory=lambda: time.time())
    last_seen_at: float = field(default_factory=lambda: time.time())

    # Rolling signals (store small windows only)
    sentiments: List[str] = field(default_factory=list)
    stress_scores: List[float] = field(default_factory=list)
    toxicity_scores: List[float] = field(default_factory=list)
    threat_scores: List[int] = field(default_factory=list)

    conflict_risk_scores: List[float] = field(default_factory=list)
    peace_scores: List[float] = field(default_factory=list)

    language: str = "en"

    def touch(self) -> None:
        self.last_seen_at = time.time()

    def push(self, *, max_len: int = 12, **signals) -> None:
        """
        Append signals and keep only the last max_len entries per list.
        Supported signals keys:
          sentiment, stress_score, toxicity_score, threat_score, conflict_risk_score, peace_score
        """
        mapping = {
            "sentiment": ("sentiments", str),
            "stress_score": ("stress_scores", float),
            "toxicity_score": ("toxicity_scores", float),
            "threat_score": ("threat_scores", int),
            "conflict_risk_score": ("conflict_risk_scores", float),
            "peace_score": ("peace_scores", float),
        }
        for key, value in signals.items():
            if key not in mapping or value is None:
                continue
            attr, caster = mapping[key]
            lst = getattr(self, attr)
            lst.append(caster(value))
            if len(lst) > max_len:
                del lst[: len(lst) - max_len]


class InMemorySessionStore:
    """
    Very small in-memory session store for PoC.
    Not thread-safe across processes; OK for a PoC demo.
    """

    def __init__(self):
        self._sessions: Dict[str, SessionState] = {}

    def get(self, session_id: str) -> SessionState:
        if session_id not in self._sessions:
            self._sessions[session_id] = SessionState(session_id=session_id)
        state = self._sessions[session_id]
        state.touch()
        return state

    def set_language(self, session_id: str, language: str) -> None:
        st = self.get(session_id)
        st.language = language or "en"

