from typing import Dict, List
from datetime import datetime

class MemoryNexus:
    def __init__(self):
        self.storage: List[Dict] = []

    async def recall(self, query: str, emotion: Dict) -> Dict:
        if not self.storage:
            return {"related_memories": [], "coherence_score": 0.0}
        related = [m for m in self.storage if m["emotion"] == emotion["dominant_emotion"]]
        score = len(related) / max(len(self.storage), 1)
        return {"related_memories": related, "coherence_score": float(score)}

    async def store(self, input_text: str, output_text: str, emotion: Dict, ethics: Dict):
        self.storage.append({
            "timestamp": datetime.utcnow().isoformat(),
            "input": input_text,
            "output": output_text,
            "emotion": emotion["dominant_emotion"],
            "ethics": ethics["alignment"],
            "ethical_tags": ethics["tags"]
        })
