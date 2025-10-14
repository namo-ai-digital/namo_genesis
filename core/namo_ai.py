from typing import Dict
from core.emotional_mirror import EmotionalMirror
from core.memory_nexus import MemoryNexus
from core.ethical_engine import EthicalEngine
from core.reasoning_core import ReasoningCore

class NAMOAI:
    def __init__(self):
        self.mirror = EmotionalMirror()
        self.memory = MemoryNexus()
        self.ethics = EthicalEngine()
        self.reasoning = ReasoningCore()

    async def interact(self, message: str, user_state: Dict = {}) -> Dict:
        emotion = await self.mirror.analyze(message)
        memory_ctx = await self.memory.recall(message, emotion)
        ethics = await self.ethics.evaluate(message, emotion, memory_ctx)
        response = await self.reasoning.generate(message, emotion, memory_ctx, ethics)
        await self.memory.store(message, response, emotion, ethics)
        return {
            "input": message,
            "response": response,
            "emotion": emotion,
            "ethics": ethics,
            "memory_summary": memory_ctx
        }
