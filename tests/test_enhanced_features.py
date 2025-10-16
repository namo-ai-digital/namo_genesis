import asyncio
import pytest
from core.enhanced_main import EnhancedNAMO

class TestEnhancedNAMO:
    @pytest.fixture
    async def enhanced_namo(self):
        return EnhancedNAMO()
    
    @pytest.mark.asyncio
    async def test_multimodal_processing(self, enhanced_namo):
        """Test multimodal input processing"""
        
        result = await enhanced_namo.process_enhanced_interaction({
            'text': 'I need help',
            'bio_signals': {'heart_rate': 85, 'stress_level': 0.7}
        }, {})
        
        assert result['success'] == True
        assert 'enhanced_response' in result
    
    @pytest.mark.asyncio 
    async def test_global_wisdom_integration(self, enhanced_namo):
        """Test global wisdom consultation"""
        
        wisdom_result = await enhanced_namo.wisdom_integrator.consult_global_wisdom(
            "How to find inner peace?",
            {'cultural_background': 'buddhist'}
        )
        
        assert wisdom_result['success'] == True
        assert wisdom_result['sources_consulted'] > 0
    
    @pytest.mark.asyncio
    async def test_continuous_learning(self, enhanced_namo):
        """Test continuous learning capabilities"""
        
        feedback_result = await enhanced_namo.learning_engine.process_feedback(
            "test_interaction_1",
            {'rating': 5, 'comments': 'excellent compassion'}
        )
        
        assert feedback_result is not None

# Run comprehensive tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
