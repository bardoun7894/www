from typing import Dict, List, Optional, Any, Tuple
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

class ElevenLabsAgent:
    def __init__(self):
        self.api_key = os.getenv("ELEVENLABS_API_KEY")
        self.base_url = "https://api.elevenlabs.io/v1"
        self.voice_id = "pNInz6obpgDQGzWx0UC"  # Arabic voice ID
        self.model_id = "eleven_multilingual_v2"
    
    async def text_to_speech(self, text: str) -> Tuple[str, int]:
        """Convert Arabic text to speech"""
        try:
            headers = {
                "Accept": "audio/mpeg",
                "Content-Type": "application/json",
                "xi-api-key": self.api_key
            }
            
            data = {
                "text": text,
                "model_id": self.model_id,
                "voice_settings": {
                    "voice_id": self.voice_id,
                    "stability": 0.75,
                    "similarity_boost": 0.75,
                    "style": 0.5,
                    "use_speaker_boost": True
                }
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/text-to-speech",
                    headers=headers,
                    json=data,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    # Save audio to temporary file or cloud storage
                    audio_url = await self._save_audio(response.content)
                    
                    # Estimate tokens used (character count / 4)
                    tokens_used = len(text) // 4
                    
                    return audio_url, tokens_used
                else:
                    print(f"ElevenLabs API error: {response.status_code} - {response.text}")
                    return "", 0
                    
        except Exception as e:
            print(f"Error converting text to speech: {e}")
            return "", 0
    
    async def _save_audio(self, audio_content: bytes) -> str:
        """Save audio content to Supabase storage and return URL"""
        try:
            from agents.supabase_agent_adapted import SupabaseAgentAdapted
            import os
            
            # Initialize Supabase agent for storage
            supabase_agent = SupabaseAgentAdapted()
            
            # Generate unique filename
            import uuid
            filename = f"audio_{uuid.uuid4()}.mp3"
            
            # Save to temporary storage first
            temp_path = f"/tmp/{filename}"
            with open(temp_path, "wb") as f:
                f.write(audio_content)
            
            # Upload to Supabase storage
            storage_url = await supabase_agent.upload_file(
                file_path=temp_path,
                bucket=os.getenv("SUPABASE_STORAGE_BUCKET", "videoavatar-media"),
                folder="audio"
            )
            
            # Clean up temporary file
            os.remove(temp_path)
            
            return storage_url
            
        except Exception as e:
            print(f"Error saving audio to Supabase: {e}")
            return ""
    
    async def get_voices(self) -> List[Dict[str, Any]]:
        """Get available voices from ElevenLabs"""
        try:
            headers = {"xi-api-key": self.api_key}
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/voices",
                    headers=headers
                )
                
                if response.status_code == 200:
                    voices = response.json()
                    # Filter for Arabic voices
                    arabic_voices = [
                        voice for voice in voices 
                        if "arabic" in voice.get("language", "").lower()
                    ]
                    return arabic_voices
                else:
                    print(f"Error getting voices: {response.status_code}")
                    return []
                    
        except Exception as e:
            print(f"Error getting voices: {e}")
            return []
    
    async def get_current_balance(self) -> Dict[str, Any]:
        """Get current character balance from ElevenLabs"""
        try:
            headers = {"xi-api-key": self.api_key}
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/user",
                    headers=headers
                )
                
                if response.status_code == 200:
                    user_data = response.json()
                    return {
                        "balance": user_data.get("subscription", {}).get("character_count", 0),
                        "currency": "characters"
                    }
                else:
                    print(f"Error getting balance: {response.status_code}")
                    return {"balance": 0, "currency": "characters"}
                    
        except Exception as e:
            print(f"Error getting balance: {e}")
            return {"balance": 0, "currency": "characters"}


