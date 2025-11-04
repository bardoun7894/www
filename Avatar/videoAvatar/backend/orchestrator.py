from typing import Dict, List, Optional, Any, Tuple
import io
import os
from agents.supabase_agent_adapted import SupabaseAgentAdapted
from agents.llm_agent import LLMAgent
from agents.elevenlabs_agent import ElevenLabsAgent
from agents.tavus_agent import TavusAgent
from services.token_tracker import TokenTracker
from services.error_tracker import ErrorTracker
from dotenv import load_dotenv

load_dotenv()

class Orchestrator:
    def __init__(self):
        self.supabase_agent = SupabaseAgentAdapted()
        self.llm_agent = LLMAgent()
        self.elevenlabs_agent = ElevenLabsAgent()
        self.tavus_agent = TavusAgent()
        self.token_tracker = TokenTracker()
        self.error_tracker = ErrorTracker()
    
    async def process_message(self, user_id: str, conversation_id: str, audio_data: bytes) -> Dict[str, Any]:
        """
        Process user message following the exact sequence diagram:
        1. Get context from Supabase
        2. Transcribe audio to text
        3. Generate LLM response
        4. Convert to Arabic speech
        5. Generate avatar video
        6. Store in Supabase
        7. Return to frontend
        """
        try:
            # Step 1: Get context from Supabase
            context = await self.supabase_agent.get_context(user_id, conversation_id)
            if not context:
                await self.error_tracker.track_error("Orchestrator", "process_message", "Failed to get context from Supabase")
                return {
                    "error": "Failed to get conversation context",
                    "details": "Could not retrieve conversation history from database"
                }
            
            # Step 2: Transcribe audio to text
            transcript = await self._transcribe_audio(audio_data)
            if not transcript or transcript == "فشل تحويل الصوت إلى نص.":
                await self.error_tracker.track_error("Orchestrator", "process_message", "Failed to transcribe audio")
                return {
                    "error": "Failed to transcribe audio",
                    "details": "Could not convert speech to text"
                }
            
            # Step 3: Generate LLM response
            response_text, llm_tokens = await self.llm_agent.generate_response(transcript, context)
            if not response_text:
                await self.error_tracker.track_error("Orchestrator", "process_message", "Failed to generate LLM response")
                return {
                    "error": "Failed to generate response",
                    "details": "Could not generate AI response"
                }
            await self.token_tracker.track_token_usage("LLM", llm_tokens)
            
            # Step 4: Convert to Arabic speech
            audio_response, tts_tokens = await self.elevenlabs_agent.text_to_speech(response_text)
            if not audio_response:
                await self.error_tracker.track_error("Orchestrator", "process_message", "Failed to convert text to speech")
                return {
                    "error": "Failed to convert text to speech",
                    "details": "Could not generate audio response"
                }
            await self.token_tracker.track_token_usage("ElevenLabs", tts_tokens)
            
            # Step 5: Generate avatar video
            video_url, video_tokens = await self.tavus_agent.generate_video(response_text, audio_response)
            if not video_url:
                await self.error_tracker.track_error("Orchestrator", "process_message", "Failed to generate avatar video")
                return {
                    "error": "Failed to generate avatar video",
                    "details": "Could not generate video response"
                }
            await self.token_tracker.track_token_usage("Tavus", video_tokens)
            
            # Step 6: Store in Supabase
            storage_result = await self.supabase_agent.store_message(
                conversation_id, 
                transcript, 
                response_text, 
                None,  # Don't store audio URL for now
                None   # Don't store video URL for now
            )
            
            if not storage_result:
                await self.error_tracker.track_error("Orchestrator", "process_message", "Failed to store message in Supabase")
                # Continue even if storage fails, but log the error
            
            # Step 7: Return to frontend
            return {
                "success": True,
                "video": video_url,
                "audio": audio_response,
                "text": response_text,
                "transcript": transcript
            }
            
        except Exception as e:
            await self.error_tracker.track_error("Orchestrator", "process_message", str(e))
            return {
                "error": "Failed to process message",
                "details": str(e)
            }
    
    async def create_conversation(self, user_id: str) -> Dict[str, Any]:
        """
        Create a new conversation following the sequence:
        1. Create persona with ElevenLabs TTS
        2. Create CVI conversation with WebRTC details
        3. Store metadata in Supabase
        4. Return conversation URL and WebRTC details
        """
        try:
            # Step 1: Create persona with ElevenLabs TTS
            persona_name = f"Arabic Avatar {user_id}"
            voice_id = os.getenv("ELEVENLABS_VOICE_ID", "pNInz6obpgDQGzWx0UC")
            persona = await self.tavus_agent.create_persona(persona_name, voice_id)
            
            if not persona:
                raise Exception("Failed to create persona")
            
            # Step 2: Create CVI conversation with WebRTC details
            conversation = await self.tavus_agent.create_conversation(
                persona.get("persona_id"),
                os.getenv("TAVUS_REPLICA_ID", "default_replica")
            )
            
            if not conversation:
                raise Exception("Failed to create conversation")
            
            # Step 3: Store metadata in Supabase
            conversation_id = await self.supabase_agent.create_conversation(
                user_id,
                persona.get("persona_id"),
                os.getenv("TAVUS_REPLICA_ID", "default_replica")
            )
            
            # Step 4: Return conversation URL and WebRTC details
            return {
                "conversation_id": conversation_id.get("conversation_id"),
                "conversation_url": conversation.get("conversation_url"),
                "webrtc_url": conversation.get("webrtc_url"),
                "webrtc_token": conversation.get("webrtc_token"),
                "room_name": conversation.get("room_name"),
                "persona_id": persona.get("persona_id")
            }
            
        except Exception as e:
            await self.error_tracker.track_error("Orchestrator", "create_conversation", str(e))
            return {
                "error": "Failed to create conversation",
                "details": str(e)
            }
    
    async def end_conversation(self, conversation_id: str) -> Dict[str, Any]:
        """End a conversation and update status in Supabase"""
        try:
            result = await self.supabase_agent.end_conversation(conversation_id)
            return result
        except Exception as e:
            await self.error_tracker.track_error("Orchestrator", "end_conversation", str(e))
            return {
                "error": "Failed to end conversation",
                "details": str(e)
            }
    
    async def _transcribe_audio(self, audio_data: bytes) -> str:
        """Transcribe audio data to text using OpenAI Whisper"""
        try:
            import openai
            import io
            
            # Initialize OpenAI client
            client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            
            # Create a file-like object from the audio data
            audio_file = io.BytesIO(audio_data)
            audio_file.name = "audio.webm"  # Set a filename for the API
            
            # Transcribe the audio using Whisper
            transcription = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                language="ar",  # Specify Arabic language
                response_format="text"
            )
            
            return transcription
            
        except Exception as e:
            print(f"Error transcribing audio: {e}")
            return "فشل تحويل الصوت إلى نص."
    
    async def get_agent_status(self) -> List[Dict[str, Any]]:
        """Get status of all agents"""
        try:
            # Get balances from all agents
            llm_balance = await self.llm_agent.get_current_balance()
            elevenlabs_balance = await self.elevenlabs_agent.get_current_balance()
            tavus_balance = await self.tavus_agent.get_current_balance()
            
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
            await self.error_tracker.track_error("Orchestrator", "get_agent_status", str(e))
            return []
