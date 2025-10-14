from typing import Dict

class EthicalEngine:
    def __init__(self, compassion_threshold: float = 0.7):
        self.compassion_threshold = compassion_threshold

    async def evaluate(self, user_input: str, emotion: Dict, memory_context: Dict) -> Dict:
        alignment = min(1.0, emotion["resonance_level"] + memory_context.get("coherence_score", 0)/2)
        tags = ["kindness","non-harm","privacy"]
        status = "aligned" if alignment >= self.compassion_threshold else "adjust_required"
        return {"alignment": float(alignment), "status": status, "tags": tags}
