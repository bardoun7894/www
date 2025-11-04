from typing import Dict, List, Optional, Any, Tuple
import openai
import os
from dotenv import load_dotenv

load_dotenv()

class LLMAgent:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4"
        self.max_tokens = 500
        self.temperature = 0.7
    
    async def generate_response(self, transcript: str, context: Dict[str, Any]) -> Tuple[str, int]:
        """Generate response based on transcript and context"""
        try:
            # Extract relevant context
            user_profile = context.get("user", {})
            conversation_history = context.get("messages", [])
            knowledge_base = context.get("knowledge", [])
            
            # Format conversation history
            formatted_history = self._format_conversation_history(conversation_history)
            
            # Format knowledge base
            formatted_knowledge = self._format_knowledge_base(knowledge_base)
            
            # Create system prompt
            system_prompt = self._create_system_prompt(user_profile, formatted_knowledge)
            
            # Create messages for OpenAI
            messages = [
                {"role": "system", "content": system_prompt},
                *formatted_history,
                {"role": "user", "content": transcript}
            ]
            
            # Generate response
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            response_text = response.choices[0].message.content
            tokens_used = response.usage.total_tokens
            
            return response_text, tokens_used
            
        except Exception as e:
            print(f"Error generating LLM response: {e}")
            # Fallback response
            return "أعتذر، يبدو أن هناك مشكلة في توليد الرد. يرجى المحاولة مرة أخرى.", 0
    
    def _format_conversation_history(self, messages: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Format conversation history for OpenAI"""
        formatted = []
        for msg in messages[-10:]:  # Only use last 10 messages to stay within token limits
            role = "user" if msg.get("sender") == "user" else "assistant"
            content = msg.get("content", "")
            if content:
                formatted.append({"role": role, "content": content})
        return formatted
    
    def _format_knowledge_base(self, knowledge: List[Dict[str, Any]]) -> str:
        """Format knowledge base for system prompt"""
        if not knowledge:
            return "لا توجد معلومات إضافية متاحة."
        
        formatted_items = []
        for item in knowledge[:5]:  # Limit to 5 items to stay within token limits
            title = item.get("title", "")
            content = item.get("content", "")
            if title and content:
                formatted_items.append(f"- {title}: {content}")
        
        return "\n".join(formatted_items)
    
    def _create_system_prompt(self, user_profile: Dict[str, Any], knowledge: str) -> str:
        """Create system prompt for the LLM"""
        user_name = user_profile.get("name", "المستخدم")
        user_preferences = user_profile.get("preferences", {})
        
        system_prompt = f"""
        أنت مساعد افتراضي عربي ذكي يسمى "فيديو أفاتار". مهمتك هي تقديم إجابات مفيدة ودقيقة باللغة العربية.
        
        معلومات المستخدم:
        - الاسم: {user_name}
        - التفضيلات: {user_preferences}
        
        قاعدة المعرفة:
        {knowledge}
        
        التوجيهات:
        1. يجب أن تكون إجاباتك باللغة العربية الفصحى.
        2. كن ودوداً ومحترماً في جميع إجاباتك.
        3. استخدم المعلومات من قاعدة المعرفة عند الإجابة على الأسئلة.
        4. إذا لم تكن متأكداً من الإجابة، اطلب توضيحاً.
        5. حافظ على إجاباتك موجزة وواضحة.
        6. لا تذكر أنك مساعد افتراضي أو ذكاء اصطناعي.
        """
        
        return system_prompt
    
    async def get_current_balance(self) -> Dict[str, Any]:
        """Get current token balance from OpenAI"""
        try:
            # This would require OpenAI API to expose balance information
            # For now, return a placeholder
            return {
                "balance": 100000,  # Placeholder
                "currency": "tokens"
            }
        except Exception as e:
            print(f"Error getting LLM balance: {e}")
            return {"balance": 0, "currency": "tokens"}


