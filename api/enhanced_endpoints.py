from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Dict, List, Optional
import asyncio

router = APIRouter()

class MultimodalRequest(BaseModel):
    text: Optional[str] = None
    audio: Optional[bytes] = None
    bio_signals: Optional[Dict] = None
    context: Optional[Dict] = None

class LearningRequest(BaseModel):
    interaction_id: str
    feedback: Dict
    improvement_suggestions: Optional[List[str]] = None

class WisdomRequest(BaseModel):
    query: str
    cultural_context: Dict
    depth_level: str = "standard"  # standard, deep, profound

@router.post("/multimodal/interact")
async def multimodal_interact(request: MultimodalRequest):
    """Enhanced interaction with multiple input modalities"""
    
    try:
        multimodal_processor = MultiModalProcessor()
        processed_inputs = await multimodal_processor.process_multimodal_input({
            'text': request.text,
            'audio': request.audio,
            'bio_signals': request.bio_signals
        })
        
        # Enhanced processing with multimodal understanding
        enhanced_response = await enhanced_namo.process_enhanced_interaction(
            processed_inputs, request.context or {}
        )
        
        return {
            "success": True,
            "enhanced_response": enhanced_response,
            "multimodal_insights": processed_inputs.get('fused_understanding', {}),
            "processing_level": "multimodal_enhanced"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/learning/feedback")
async def submit_feedback(request: LearningRequest, background_tasks: BackgroundTasks):
    """Submit feedback for continuous learning"""
    
    try:
        learning_engine = AdvancedLearningEngine()
        
        # Process feedback in background for real-time response
        background_tasks.add_task(
            learning_engine.process_feedback,
            request.interaction_id,
            request.feedback
        )
        
        return {
            "success": True,
            "message": "Feedback accepted for learning",
            "improvement_cycle": "started"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/wisdom/consult")
async def consult_global_wisdom(request: WisdomRequest):
    """Consult global wisdom traditions"""
    
    try:
        wisdom_integrator = GlobalWisdomIntegrator()
        wisdom_insights = await wisdom_integrator.consult_global_wisdom(
            request.query,
            request.cultural_context
        )
        
        return {
            "success": True,
            "wisdom_insights": wisdom_insights,
            "consultation_depth": request.depth_level,
            "sources_integrated": wisdom_insights['sources_consulted']
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/ethics/optimize")
async def optimize_ethical_framework(background_tasks: BackgroundTasks):
    """Trigger ethical framework self-optimization"""
    
    try:
        learning_engine = AdvancedLearningEngine()
        
        background_tasks.add_task(learning_engine.self_optimize_ethics)
        
        return {
            "success": True,
            "message": "Ethical optimization started",
            "optimization_targets": learning_engine.improvement_targets
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analytics/comprehensive")
async def get_comprehensive_analytics(timeframe: str = "7d"):
    """Get comprehensive system analytics"""
    
    analytics = {
        "performance_metrics": await get_performance_metrics(timeframe),
        "user_engagement": await get_user_engagement_metrics(timeframe),
        "ethical_analytics": await get_ethical_analytics(timeframe),
        "learning_progress": await get_learning_progress(timeframe),
        "system_health": await get_system_health_metrics()
    }
    
    return analytics
