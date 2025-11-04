from fastapi import APIRouter, HTTPException, File, Form
from typing import Dict, List, Optional, Any
from pydantic import BaseModel
from orchestrator import Orchestrator
from services.token_tracker import TokenTracker
from services.error_tracker import ErrorTracker

router = APIRouter()

# Initialize services
orchestrator = Orchestrator()
token_tracker = TokenTracker()
error_tracker = ErrorTracker()

class MessageRequest(BaseModel):
    user_id: str
    conversation_id: str

@router.post("/send")
async def send_message(
    user_id: str = Form(...),
    conversation_id: str = Form(...),
    audio: bytes = File(...)
):
    """Process user message and generate avatar response"""
    try:
        result = await orchestrator.process_message(
            user_id, 
            conversation_id, 
            audio
        )
        
        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing message: {str(e)}")

@router.get("/{conversation_id}/history")
async def get_message_history(conversation_id: str):
    """Get message history for a conversation"""
    try:
        # This would query the database for message history
        # For now, return placeholder data
        return {
            "conversation_id": conversation_id,
            "messages": [
                {
                    "id": 1,
                    "sender": "user",
                    "content": "أريد أن أسأل عن...",
                    "timestamp": "2025-10-30T10:00:00Z"
                },
                {
                    "id": 2,
                    "sender": "avatar",
                    "content": "بالتأكيد، يمكنني مساعدتك في هذا الموضوع...",
                    "timestamp": "2025-10-30T10:01:00Z",
                    "audio_url": "https://storage.example.com/audio_1.mp3",
                    "video_url": "https://storage.example.com/video_1.mp4"
                }
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting message history: {str(e)}")


