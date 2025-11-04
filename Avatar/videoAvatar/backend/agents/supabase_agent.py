from typing import Dict, List, Optional, Any
from datetime import datetime
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

class SupabaseAgent:
    def __init__(self):
        self._supabase: Optional[Client] = None
    
    @property
    def supabase(self) -> Client:
        """Lazy initialization of Supabase client"""
        if self._supabase is None:
            supabase_url = os.getenv("SUPABASE_URL")
            supabase_key = os.getenv("SUPABASE_KEY")
            
            # Only initialize if we have valid credentials
            if supabase_url and supabase_key and supabase_url != "https://placeholder.supabase.co" and supabase_key != "placeholder_supabase_key":
                self._supabase = create_client(supabase_url, supabase_key)
            else:
                # Create a mock client for development
                self._supabase = None
                
        return self._supabase
    
    async def get_context(self, user_id: str, conversation_id: str) -> Dict[str, Any]:
        """Get user context and conversation history"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning empty context.")
                return {"user": {}, "messages": [], "knowledge": []}
                
            # Get user profile
            user_response = supabase.table("users").select("*").eq("id", user_id).execute()
            user_data = user_response.data[0] if user_response.data else {}
            
            # Get conversation history
            messages_response = supabase.table("messages").select("*").eq("conversation_id", conversation_id).order("timestamp").execute()
            messages = messages_response.data or []
            
            # Get knowledge base entries
            knowledge_response = supabase.table("knowledge_base").select("*").execute()
            knowledge = knowledge_response.data or []
            
            return {
                "user": user_data,
                "messages": messages,
                "knowledge": knowledge
            }
        except Exception as e:
            print(f"Error getting context: {e}")
            return {"user": {}, "messages": [], "knowledge": []}
    
    async def store_message(self, conversation_id: str, user_message: str, 
                         response_text: str, audio_url: str, video_url: str) -> Dict[str, Any]:
        """Store complete message exchange"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Cannot store message.")
                return {}

            # Store user message
            user_msg_response = supabase.table("messages").insert({
                "conversation_id": conversation_id,
                "sender": "user",
                "content": user_message,
                "timestamp": datetime.now().isoformat()
            }).execute()
            
            # Store avatar response
            avatar_msg_response = supabase.table("messages").insert({
                "conversation_id": conversation_id,
                "sender": "avatar",
                "content": response_text,
                "audio_url": audio_url,
                "video_url": video_url,
                "timestamp": datetime.now().isoformat()
            }).execute()
            
            # Store avatar generation record
            generation_response = supabase.table("avatar_generations").insert({
                "conversation_id": conversation_id,
                "text": response_text,
                "audio_url": audio_url,
                "video_url": video_url,
                "status": "completed",
                "timestamp": datetime.now().isoformat()
            }).execute()
            
            return {
                "user_message_id": user_msg_response.data[0]["id"],
                "avatar_message_id": avatar_msg_response.data[0]["id"],
                "generation_id": generation_response.data[0]["id"]
            }
        except Exception as e:
            print(f"Error storing message: {e}")
            return {}
    
    async def create_conversation(self, user_id: str, persona_id: str, replica_id: str) -> Dict[str, Any]:
        """Create a new conversation"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Cannot create conversation.")
                return {}

            response = supabase.table("conversations").insert({
                "user_id": user_id,
                "persona_id": persona_id,
                "replica_id": replica_id,
                "status": "active",
                "created_at": datetime.now().isoformat()
            }).execute()
            
            return {"conversation_id": response.data[0]["id"]}
        except Exception as e:
            print(f"Error creating conversation: {e}")
            return {}
    
    async def end_conversation(self, conversation_id: str) -> Dict[str, Any]:
        """End a conversation"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Cannot end conversation.")
                return {"success": False}

            response = supabase.table("conversations").update({
                "status": "ended",
                "ended_at": datetime.now().isoformat()
            }).eq("id", conversation_id).execute()
            
            return {"success": True}
        except Exception as e:
            print(f"Error ending conversation: {e}")
            return {"success": False}
    
    async def get_active_conversations_count(self) -> int:
        """Get count of active conversations"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Cannot get active conversations count.")
                return 0

            response = supabase.table("conversations").select("id").eq("status", "active").execute()
            return len(response.data or [])
        except Exception as e:
            print(f"Error getting active conversations count: {e}")
            return 0
    
    async def get_conversation_analytics(self) -> Dict[str, Any]:
        """Get conversation analytics"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Cannot get conversation analytics.")
                return {
                    "total_conversations": 0,
                    "average_duration": 0,
                    "average_satisfaction": 0
                }

            # Get total conversations
            total_response = supabase.table("conversations").select("id").execute()
            total_conversations = len(total_response.data or [])
            
            # Get average duration
            # This would need duration field in conversations table
            avg_duration = 0  # Placeholder
            
            # Get user satisfaction
            satisfaction_response = supabase.table("feedback").select("rating").execute()
            ratings = [item["rating"] for item in satisfaction_response.data or []]
            avg_satisfaction = sum(ratings) / len(ratings) if ratings else 0
            
            return {
                "total_conversations": total_conversations,
                "average_duration": avg_duration,
                "average_satisfaction": avg_satisfaction
            }
        except Exception as e:
            print(f"Error getting conversation analytics: {e}")
            return {
                "total_conversations": 0,
                "average_duration": 0,
                "average_satisfaction": 0
            }


