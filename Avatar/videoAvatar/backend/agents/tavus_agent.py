from typing import Dict, List, Optional, Any, Tuple
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

class TavusAgent:
    def __init__(self):
        self.api_key = os.getenv("TAVUS_API_KEY")
        self.base_url = "https://tavusapi.com/v2"
        self.replica_id = os.getenv("TAVUS_REPLICA_ID", "default_replica")
        self.persona_id = os.getenv("TAVUS_PERSONA_ID", "default_persona")
    
    async def create_persona(self, name: str, voice_id: str) -> Dict[str, Any]:
        """Create a new persona with ElevenLabs voice"""
        try:
            headers = {
                "Content-Type": "application/json",
                "x-api-key": self.api_key
            }
            
            data = {
                "name": name,
                "voice_id": voice_id,
                "greeting": "مرحباً! أنا هنا لمساعدتك.",
                "description": "مساعد افتراضي عربي",
                "language": "arabic"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/personas",
                    headers=headers,
                    json=data,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    persona_data = response.json()
                    self.persona_id = persona_data.get("persona_id")
                    return persona_data
                else:
                    print(f"Tavus API error: {response.status_code} - {response.text}")
                    return {}
                    
        except Exception as e:
            print(f"Error creating persona: {e}")
            return {}
    
    async def create_conversation(self, persona_id: str = None, replica_id: str = None) -> Dict[str, Any]:
        """Create a new conversation and return WebRTC connection details"""
        try:
            headers = {
                "Content-Type": "application/json",
                "x-api-key": self.api_key
            }
            
            data = {
                "replica_id": replica_id or self.replica_id,
                "persona_id": persona_id or self.persona_id,
                "conversation_name": f"Arabic Conversation {os.urandom(4).hex()}",
                "callback_url": "https://your-domain.com/api/tavus/webhook"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/conversations",
                    headers=headers,
                    json=data,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    conversation_data = response.json()
                    conversation_id = conversation_data.get("conversation_id")
                    
                    # Get the WebRTC connection details for this conversation
                    webrtc_details = await self._get_webrtc_details(conversation_id)
                    
                    return {
                        "conversation_id": conversation_id,
                        "conversation_url": conversation_data.get("conversation_url"),
                        "webrtc_url": webrtc_details.get("webrtc_url"),
                        "webrtc_token": webrtc_details.get("webrtc_token"),
                        "room_name": webrtc_details.get("room_name")
                    }
                else:
                    print(f"Tavus API error: {response.status_code} - {response.text}")
                    return {}
                    
        except Exception as e:
            print(f"Error creating conversation: {e}")
            return {}
    
    async def _get_webrtc_details(self, conversation_id: str) -> Dict[str, Any]:
        """Get WebRTC connection details for a conversation"""
        try:
            headers = {
                "Content-Type": "application/json",
                "x-api-key": self.api_key
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/conversations/{conversation_id}/webrtc",
                    headers=headers,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    webrtc_data = response.json()
                    return {
                        "webrtc_url": webrtc_data.get("webrtc_url"),
                        "webrtc_token": webrtc_data.get("webrtc_token"),
                        "room_name": webrtc_data.get("room_name")
                    }
                else:
                    print(f"Error getting WebRTC details: {response.status_code} - {response.text}")
                    return {}
                    
        except Exception as e:
            print(f"Error getting WebRTC details: {e}")
            return {}
    
    async def generate_video(self, text: str, audio_url: str) -> Tuple[str, int]:
        """Generate avatar video with synchronized audio"""
        try:
            headers = {
                "Content-Type": "application/json",
                "x-api-key": self.api_key
            }
            
            data = {
                "replica_id": self.replica_id,
                "persona_id": self.persona_id,
                "script": text,
                "audio_url": audio_url,
                "callback_url": "https://your-domain.com/api/tavus/webhook"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/videos",
                    headers=headers,
                    json=data,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    video_data = response.json()
                    generation_id = video_data.get("generation_id")
                    
                    # Poll for completion
                    video_url = await self._poll_video_completion(generation_id)
                    
                    # Estimate tokens used (character count / 4)
                    tokens_used = len(text) // 4
                    
                    return video_url, tokens_used
                else:
                    print(f"Tavus API error: {response.status_code} - {response.text}")
                    return "", 0
                    
        except Exception as e:
            print(f"Error generating video: {e}")
            return "", 0
    
    async def _poll_video_completion(self, generation_id: str, max_attempts: int = 30) -> str:
        """Poll for video generation completion"""
        try:
            headers = {"x-api-key": self.api_key}
            
            async with httpx.AsyncClient() as client:
                for attempt in range(max_attempts):
                    response = await client.get(
                        f"{self.base_url}/videos/{generation_id}",
                        headers=headers
                    )
                    
                    if response.status_code == 200:
                        video_data = response.json()
                        status = video_data.get("status")
                        
                        if status == "completed":
                            return video_data.get("video_url")
                        elif status == "failed":
                            print(f"Video generation failed: {video_data.get('error')}")
                            return ""
                    
                    # Wait 2 seconds before next poll
                    import asyncio
                    await asyncio.sleep(2)
                
                print("Video generation timed out")
                return ""
                
        except Exception as e:
            print(f"Error polling video completion: {e}")
            return ""
    
    async def get_current_balance(self) -> Dict[str, Any]:
        """Get current credit balance from Tavus"""
        try:
            headers = {"x-api-key": self.api_key}
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/usage",
                    headers=headers
                )
                
                if response.status_code == 200:
                    usage_data = response.json()
                    return {
                        "balance": usage_data.get("credits_remaining", 0),
                        "currency": "credits"
                    }
                else:
                    print(f"Error getting balance: {response.status_code}")
                    return {"balance": 0, "currency": "credits"}
                    
        except Exception as e:
            print(f"Error getting balance: {e}")
            return {"balance": 0, "currency": "credits"}


