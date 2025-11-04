from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class MessageRequest(BaseModel):
    user_id: str
    conversation_id: str

class MessageResponse(BaseModel):
    video: str
    audio: str
    text: str
    success: bool
    message: Optional[str] = None

class MessageHistoryResponse(BaseModel):
    conversation_id: str
    messages: List[Dict[str, Any]]


