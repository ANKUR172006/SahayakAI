"""
Peace Nudging Engine (Behavioral AI, PoC)

- Suggests calmer word replacements
- Adds a micro-pause recommendation for high-risk messages
- Uses positive psychology prompts (self-reflection, gratitude, needs-based framing)
"""

from __future__ import annotations

import re
from typing import Dict, List, Tuple


REPLACEMENTS: List[Tuple[str, str]] = [
    (r"\bhate\b", "strongly dislike"),
    (r"\bstupid\b", "misinformed"),
    (r"\bidiot\b", "person"),
    (r"\bshut up\b", "please pause for a moment"),
    (r"\byou always\b", "it often feels like"),
    (r"\byou never\b", "it feels like"),
    (r"\bfurious\b", "very upset"),
    (r"\bkill yourself\b", "please seek support right now"),
]


def _apply_replacements(text: str) -> Tuple[str, List[Dict]]:
    suggestions = []
    new_text = text
    for pattern, repl in REPLACEMENTS:
        if re.search(pattern, new_text, flags=re.IGNORECASE):
            before = new_text
            new_text = re.sub(pattern, repl, new_text, flags=re.IGNORECASE)
            suggestions.append(
                {
                    "type": "replacement",
                    "pattern": pattern,
                    "suggested": repl,
                    "example_rewrite": new_text,
                }
            )
    return new_text, suggestions


class PeaceNudgingEngine:
    def nudge(self, message: str, *, conflict_risk_score: float, toxicity_score: float) -> Dict:
        rewritten, replacements = _apply_replacements(message)

        nudges: List[Dict] = []
        nudges.extend(replacements)

        if conflict_risk_score >= 0.75 or toxicity_score >= 0.7:
            nudges.append(
                {
                    "type": "micro_pause",
                    "seconds": 5,
                    "prompt": "Try a 5‑second pause. Ask: “What outcome do I want — understanding or winning?”",
                }
            )
        elif conflict_risk_score >= 0.45:
            nudges.append(
                {
                    "type": "reflection",
                    "prompt": "Try an 'I‑statement': “I feel ___ when ___ because ___. I need ___.”",
                }
            )
        else:
            nudges.append(
                {
                    "type": "positive_psychology",
                    "prompt": "If possible, add one respectful line (e.g., “I hear you” / “Thanks for explaining”).",
                }
            )

        return {
            "rewrite_preview": rewritten if rewritten != message else None,
            "nudges": nudges,
        }

