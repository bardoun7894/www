from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class WorkflowStatusResponse(BaseModel):
    active_conversations: int
    agent_status: List[Dict[str, Any]]
    system_health: Dict[str, Any]

class TokenUsageResponse(BaseModel):
    current_balance: Dict[str, Any]
    usage_history: List[Dict[str, Any]]
    usage_by_agent: List[Dict[str, Any]]
    projections: Dict[str, Any]

class SystemIssuesResponse(BaseModel):
    error_rate: float
    errors_by_agent: List[Dict[str, Any]]
    response_times: List[Dict[str, Any]]

class AgentStatusResponse(BaseModel):
    name: str
    status: str
    response_time: int
    balance: Optional[str] = None
    currency: Optional[str] = None

class ConversationAnalyticsResponse(BaseModel):
    total_conversations: int
    average_duration: float
    average_satisfaction: float


