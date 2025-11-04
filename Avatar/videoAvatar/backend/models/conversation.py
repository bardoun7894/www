from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class ConversationCreateRequest(BaseModel):
    user_id: str

class ConversationCreateResponse(BaseModel):
    conversation_id: str
    conversation_url: str
    persona_id: str
    success: bool
    message: Optional[str] = None

class ConversationEndRequest(BaseModel):
    conversation_id: str

class ConversationEndResponse(BaseModel):
    success: bool
    message: Optional[str] = None

class ConversationStatusResponse(BaseModel):
    conversation_id: str
    status: str
    duration: int
    messages_count: int
    created_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None

class MessageResponse(BaseModel):
    id: int
    sender: str
    content: str
    timestamp: datetime
    audio_url: Optional[str] = None
    video_url: Optional[str] = None

class ConversationMessagesResponse(BaseModel):
    conversation_id: str
    messages: List[MessageResponse]

