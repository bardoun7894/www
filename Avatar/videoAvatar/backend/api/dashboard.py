from fastapi import APIRouter, HTTPException, Query
from typing import Dict, List, Optional, Any
from services.token_tracker import TokenTracker
from services.error_tracker import ErrorTracker
from agents.supabase_agent import SupabaseAgent
from agents.llm_agent import LLMAgent
from agents.elevenlabs_agent import ElevenLabsAgent
from agents.tavus_agent import TavusAgent

router = APIRouter()

# Initialize services
token_tracker = TokenTracker()
error_tracker = ErrorTracker()
supabase_agent = SupabaseAgent()
llm_agent = LLMAgent()
elevenlabs_agent = ElevenLabsAgent()
tavus_agent = TavusAgent()

@router.get("/workflow/status")
async def get_workflow_status():
    """Get current workflow status and metrics"""
    try:
        # Get active conversations count
        active_conversations = await supabase_agent.get_active_conversations_count()
        
        # Get agent status
        agent_status = await get_all_agent_status()
        
        # Get system health metrics
        system_health = await error_tracker.get_system_health_metrics()
        
        return {
            "active_conversations": active_conversations,
            "agent_status": agent_status,
            "system_health": system_health
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting workflow status: {str(e)}")

@router.get("/tokens/usage")
async def get_token_usage(period: str = Query("week", description="Period: day, week, month")):
    """Get token usage statistics"""
    try:
        # Get current balance
        current_balance = await token_tracker.get_current_balance()
        
        # Get usage history
        usage_history = await token_tracker.get_token_usage_history(period)
        
        # Get usage by agent
        usage_by_agent = await token_tracker.get_token_usage_by_agent(period)
        
        # Get usage projections
        projections = await token_tracker.get_usage_projections()
        
        return {
            "current_balance": current_balance,
            "usage_history": usage_history,
            "usage_by_agent": usage_by_agent,
            "projections": projections
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting token usage: {str(e)}")

@router.get("/issues/errors")
async def get_system_issues(period: str = Query("day", description="Period: day, week, month")):
    """Get system issues and error rates"""
    try:
        # Get error rate
        error_rate = await error_tracker.get_error_rate(period)
        
        # Get errors by agent
        errors_by_agent = await error_tracker.get_errors_by_agent(period)
        
        # Get response times
        response_times = await error_tracker.get_response_times(period)
        
        return {
            "error_rate": error_rate,
            "errors_by_agent": errors_by_agent,
            "response_times": response_times
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting system issues: {str(e)}")

@router.get("/agents/status")
async def get_agents_status():
    """Get status of all agents"""
    try:
        return await get_all_agent_status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting agent status: {str(e)}")

@router.get("/conversations/analytics")
async def get_conversation_analytics():
    """Get conversation analytics"""
    try:
        return await supabase_agent.get_conversation_analytics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting conversation analytics: {str(e)}")

async def get_all_agent_status() -> List[Dict[str, Any]]:
    """Get status of all agents"""
    try:
        # Get balances from all agents
        llm_balance = await llm_agent.get_current_balance()
        elevenlabs_balance = await elevenlabs_agent.get_current_balance()
        tavus_balance = await tavus_agent.get_current_balance()
        
        # Determine status based on balance
        llm_status = "active" if llm_balance["balance"] > 0 else "inactive"
        elevenlabs_status = "active" if elevenlabs_balance["balance"] > 0 else "inactive"
        tavus_status = "active" if tavus_balance["balance"] > 0 else "inactive"
        
        # Supabase is always active if connection is working
        supabase_status = "active"
        
        # Mock response times (in production, these would be measured)
        return [
            {
                "name": "LLM Agent",
                "status": llm_status,
                "response_time": 120,
                "balance": llm_balance["balance"],
                "currency": llm_balance["currency"]
            },
            {
                "name": "ElevenLabs Agent",
                "status": elevenlabs_status,
                "response_time": 250,
                "balance": elevenlabs_balance["balance"],
                "currency": elevenlabs_balance["currency"]
            },
            {
                "name": "Tavus Agent",
                "status": tavus_status,
                "response_time": 450,
                "balance": tavus_balance["balance"],
                "currency": tavus_balance["currency"]
            },
            {
                "name": "Supabase Agent",
                "status": supabase_status,
                "response_time": 80,
                "balance": "N/A",
                "currency": "N/A"
            }
        ]
    except Exception as e:
        print(f"Error getting agent status: {e}")
        return []


