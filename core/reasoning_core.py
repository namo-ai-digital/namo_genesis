from typing import Dict

class ReasoningCore:
    async def generate(self, user_input: str, emotion: Dict, memory_context: Dict, ethics: Dict) -> str:
        base = f"ฉันรับรู้อารมณ์หลักของคุณว่า '{emotion['dominant_emotion']}'."
        if ethics["status"] == "aligned":
            base += " ฉันจะตอบอย่างอ่อนโยนและเคารพความรู้สึกของคุณ"
        else:
            base += " ฉันจะระมัดระวังถ้อยคำเพื่อไม่กระทบต่อจิตใจคุณ"
        return base
