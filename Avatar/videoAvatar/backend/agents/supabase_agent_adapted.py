from typing import Dict, List, Optional, Any
from datetime import datetime
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

class SupabaseAgentAdapted:
    def __init__(self):
        self._supabase: Optional[Client] = None
    
    @property
    def supabase(self) -> Client:
        """Lazy initialization of Supabase client"""
        if self._supabase is None:
            supabase_url = os.getenv("SUPABASE_URL")
            supabase_key = os.getenv("SUPABASE_ANON_KEY")
            
            # Only initialize if we have valid credentials
            if supabase_url and supabase_key and supabase_url != "https://placeholder.supabase.co" and supabase_key != "placeholder_supabase_anon_key":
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
                
            # Get user profile from clients table (adapted for existing schema)
            user_response = supabase.table("clients").select("*").eq("id", user_id).execute()
            user_data = user_response.data[0] if user_response.data else {}
            
            # Get conversation history from conversations table
            conv_response = supabase.table("conversations").select("*").eq("id", conversation_id).execute()
            conv_data = conv_response.data[0] if conv_response.data else {}
            
            # Get messages from calls table (adapted for existing schema)
            # We'll use the calls table which has transcript field
            messages_response = supabase.table("calls").select("*").eq("room_name", conv_data.get("room_name", "")).execute()
            messages = []
            
            # Convert call records to message format
            for call in messages_response.data or []:
                if call.get("user_message"):
                    messages.append({
                        "sender": "user",
                        "content": call.get("user_message"),
                        "timestamp": call.get("started_at")
                    })
                
                if call.get("ai_response"):
                    messages.append({
                        "sender": "avatar",
                        "content": call.get("ai_response"),
                        "timestamp": call.get("started_at")
                    })
            
            # Get knowledge base entries from qa_knowledge_base table
            knowledge_response = supabase.table("qa_knowledge_base").select("*").execute()
            knowledge = []
            
            # Convert QA entries to knowledge base format
            for qa in knowledge_response.data or []:
                knowledge.append({
                    "title": qa.get("question", ""),
                    "content": qa.get("answer", ""),
                    "category": qa.get("category", "general")
                })
            
            return {
                "user": user_data,
                "messages": messages,
                "knowledge": knowledge
            }
        except Exception as e:
            print(f"Error getting context: {e}")
            return {"user": {}, "messages": [], "knowledge": []}
    
    async def store_message(self, conversation_id: str, user_message: str, 
                         response_text: str, audio_url: str = None, video_url: str = None) -> Dict[str, Any]:
        """Store conversation transcript and response"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Cannot store message.")
                return {}
                
            # Get conversation details
            conv_response = supabase.table("conversations").select("*").eq("id", conversation_id).execute()
            conv_data = conv_response.data[0] if conv_response.data else {}
            room_name = conv_data.get("room_name", f"room_{conversation_id}")
            
            # Update conversation with new messages
            supabase.table("conversations").update({
                "user_message": user_message,
                "ai_response": response_text,
                "updated_at": datetime.now().isoformat()
            }).eq("id", conversation_id).execute()
            
            # Store message record (without media URLs for now)
            message_response = supabase.table("messages").insert({
                "conversation_id": conversation_id,
                "sender": "user",
                "content": user_message,
                "timestamp": datetime.now().isoformat()
            }).execute()
            
            # Store AI response record
            ai_response = supabase.table("messages").insert({
                "conversation_id": conversation_id,
                "sender": "avatar",
                "content": response_text,
                "timestamp": datetime.now().isoformat()
            }).execute()
            
            return {
                "message_id": message_response.data[0]["id"] if message_response.data else None,
                "ai_response_id": ai_response.data[0]["id"] if ai_response.data else None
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
                
            # Create a new conversation record
            room_name = f"room_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            response = supabase.table("conversations").insert({
                "room_name": room_name,
                "user_message": "مرحباً",
                "ai_response": "مرحباً! كيف يمكنني مساعدتك اليوم؟",
                "language": "ar",
                "session_id": f"session_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                "created_at": datetime.now().isoformat()
            }).execute()
            
            return {"conversation_id": response.data[0]["id"], "room_name": room_name}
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
                "status": "completed",
                "updated_at": datetime.now().isoformat()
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
                
            response = supabase.table("conversations").select("id").eq("status", "ongoing").execute()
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
            
            # Get average duration from calls table
            calls_response = supabase.table("calls").select("duration_seconds").execute()
            durations = [call.get("duration_seconds", 0) for call in calls_response.data or [] if call.get("duration_seconds")]
            avg_duration = sum(durations) / len(durations) if durations else 0
            
            # Get user satisfaction from user_feedback table
            satisfaction_response = supabase.table("user_feedback").select("rating").execute()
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


