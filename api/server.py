from fastapi import FastAPI
from pydantic import BaseModel
from core.namo_ai import NAMOAI

app = FastAPI(title="NAMO AI - The Living Ethical System", version="2.0")
namo = NAMOAI()

class InteractIn(BaseModel):
    message: str

@app.get("/health")
async def health():
    return {"status": "ok", "service": "namo-genesis"}

@app.post("/namo/interact")
async def interact(data: InteractIn):
    return await namo.interact(data.message)
