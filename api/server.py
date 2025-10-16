from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from core.namo_ai import NAMOAI
from core.enhanced_namo import NAMOEnhancedCore
from datetime import datetime
from typing import Dict

# Import Phase 5 Governance modules
from governance.ethical_agi_oversight import EthicalAGIGovernance, AIAgent

app = FastAPI(title="NAMO AI - The Living Ethical System", version="2.0")

# Instantiate core modules
namo = NAMOAI()
namo_enhanced = NAMOEnhancedCore()

# Instantiate Phase 5 Governance
# governance = EthicalAGIGovernance() # DEBUG: Instantiation moved into endpoints


# --- API Models ---

class InteractIn(BaseModel):
    message: str

class InteractionRequest(BaseModel):
    message: str
    context: Dict | None = None

class ActionEnforcementRequest(BaseModel):
    agent_id: str
    proposed_action: Dict


# --- API Endpoints ---

@app.get("/health")
async def health():
    return {"status": "ok", "service": "namo-genesis"}


@app.post("/namo/interact")
async def interact(data: InteractIn):
    return await namo.interact(data.message)


# --- Phase 5: Ethical AGI Governance Endpoints ---

@app.post("/governance/register_agent", tags=["Phase 5 - Governance"])
async def register_agent(agent: AIAgent):
    """Register a new AI Agent with the Ethical Governance Framework."""
    try:
        governance = EthicalAGIGovernance()
        registration_result = await governance.register_agi_agent(agent)
        return registration_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/governance/enforce_constraints", tags=["Phase 5 - Governance"])
async def enforce_constraints(request: ActionEnforcementRequest):
    """Enforce ethical constraints on a proposed action for a registered agent."""
    try:
        governance = EthicalAGIGovernance()
        enforcement_result = await governance.enforce_ethical_constraints(
            agent_id=request.agent_id,
            proposed_action=request.proposed_action
        )
        return enforcement_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --- Original Enhanced API Endpoints ---

@app.post("/cosmic/interact", tags=["Legacy Cosmic API"])
async def cosmic_interact(request: InteractionRequest):
    """Enhanced cosmic interaction endpoint"""
    try:
        result = await namo_enhanced.process_cosmic_interaction(
            request.message, 
            request.context or {}
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/cosmic/state", tags=["Legacy Cosmic API"])
async def get_cosmic_state():
    """Get current cosmic state"""
    return await namo_enhanced.get_cosmic_dashboard()

@app.post("/cosmic/evolution", tags=["Legacy Cosmic API"])
async def trigger_cosmic_evolution():
    """Trigger cosmic evolution process"""
    # Implementation for triggering evolutionary leaps
    return {"status": "cosmic_evolution_initiated", "timestamp": datetime.now().isoformat()}