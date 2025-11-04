from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, List, Optional, Any
from pydantic import BaseModel
from orchestrator import Orchestrator
from services.token_tracker import TokenTracker
from services.error_tracker import ErrorTracker
import os

router = APIRouter()

# Initialize services
orchestrator = Orchestrator()
token_tracker = TokenTracker()
error_tracker = ErrorTracker()

class ConversationCreateRequest(BaseModel):
    user_id: str

class ConversationEndRequest(BaseModel):
    conversation_id: str

@router.post("/create")
async def create_conversation(request: ConversationCreateRequest):
    """Create a new conversation"""
    try:
        result = await orchestrator.create_conversation(request.user_id)
        
        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating conversation: {str(e)}")

@router.delete("/{conversation_id}")
async def end_conversation(conversation_id: str):
    """End a conversation"""
    try:
        result = await orchestrator.end_conversation(conversation_id)
        
        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])
        
        return {"success": True}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error ending conversation: {str(e)}")

@router.get("/{conversation_id}/status")
async def get_conversation_status(conversation_id: str):
    """Get conversation status"""
    try:
        # This would query the database for conversation status
        # For now, return a placeholder
        return {
            "conversation_id": conversation_id,
            "status": "active",
            "duration": 120,  # seconds
            "messages_count": 5
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting conversation status: {str(e)}")

@router.get("/{conversation_id}/messages")
async def get_conversation_messages(conversation_id: str):
    """Get conversation messages"""
    try:
        # This would query the database for messages
        # For now, return placeholder data
        return {
            "conversation_id": conversation_id,
            "messages": [
                {
                    "id": 1,
                    "sender": "user",
                    "content": "مرحباً",
                    "timestamp": "2025-10-30T10:00:00Z"
                },
                {
                    "id": 2,
                    "sender": "avatar",
                    "content": "مرحباً! كيف يمكنني مساعدتك اليوم؟",
                    "timestamp": "2025-10-30T10:01:00Z"
                }
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting conversation messages: {str(e)}")


