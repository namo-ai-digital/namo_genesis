#!/usr/bin/env python3
import asyncio
import uvicorn
from core.enhanced_main import EnhancedNAMO
from api.enhanced_endpoints import router as enhanced_router
from monitoring.advanced_analytics import AdvancedAnalytics

async def start_enhanced_system():
    """Start the enhanced NAMO system with all capabilities"""
    
    # Initialize enhanced NAMO
    enhanced_namo = EnhancedNAMO()
    
    # Start continuous learning cycle
    asyncio.create_task(enhanced_namo.start_continuous_learning_cycle())
    
    # Start analytics monitoring
    analytics = AdvancedAnalytics()
    asyncio.create_task(analytics.track_comprehensive_metrics())
    
    print("🚀 Enhanced NAMO 2.0 System Fully Operational!")
    print("📊 Advanced analytics running...")
    print("🧠 Continuous learning activated...")
    print("🌍 Global wisdom integration ready...")

if __name__ == "__main__":
    # Start enhanced API server
    uvicorn.run(
        "api.enhanced_endpoints:router",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
