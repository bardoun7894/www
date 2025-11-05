#!/usr/bin/env python3
"""
Update agent.py to add user extraction and saving
"""

# Read current agent.py
with open('avatary/agent.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add import for users_manager
old_imports = """import os
import logging
from prompts import AGENT_INSTRUCTIONS
from local_mcp_server import get_local_tools, call_tool
from conversation_logger import ConversationLogger

load_dotenv()

# Initialize conversation logger
conversation_logger = ConversationLogger()"""

new_imports = """import os
import logging
import re
from prompts import AGENT_INSTRUCTIONS
from local_mcp_server import get_local_tools, call_tool
from conversation_logger import ConversationLogger
from users_manager import UsersManager

load_dotenv()

# Initialize conversation logger and users manager
conversation_logger = ConversationLogger()
users_manager = UsersManager()

# Helper function to extract user info from text
def extract_user_info(text: str):
    """Extract name and phone from Arabic/English text"""
    info = {"name": None, "phone": None}

    # Phone patterns (various formats)
    phone_patterns = [
        r'\+?\d{10,15}',  # International format
        r'\d{4,5}\s?\d{2}\s?\d{2}',  # Local format with spaces
        r'\d{7,}',  # Simple digit sequence
    ]

    for pattern in phone_patterns:
        match = re.search(pattern, text)
        if match:
            info["phone"] = match.group(0).strip()
            break

    # Name patterns - look for Arabic names or "اسمي" patterns
    name_patterns = [
        r'اسمي\s+([أ-ي\s]+)',  # "My name is ..."
        r'أنا\s+([أ-ي\s]+)',    # "I am ..."
        r'([A-Z][a-z]+\s+[A-Z][a-z]+)',  # English names
    ]

    for pattern in name_patterns:
        match = re.search(pattern, text)
        if match:
            info["name"] = match.group(1).strip()
            break

    return info"""

content = content.replace(old_imports, new_imports)

# Add user extraction to user message handler
old_user_handler = """    @session.on("user_speech_committed")
    def on_user_message(msg: llm.ChatMessage):
        """Save user message to database"""
        if msg.content:
            print(f"\\n💾 حفظ رسالة المستخدم - Saving user message...")
            try:
                conversation_logger.save_message(
                    conversation_id=conversation_id,
                    role="user",
                    content=msg.content,
                    room_name=ctx.room.name,
                    metadata={"language": "ar"}
                )
                print("✅ تم حفظ رسالة المستخدم - User message saved!")
            except Exception as e:
                print(f"❌ خطأ في حفظ رسالة المستخدم - Error saving user message: {e}")"""

new_user_handler = """    @session.on("user_speech_committed")
    def on_user_message(msg: llm.ChatMessage):
        """Save user message to database and extract user info"""
        if msg.content:
            print(f"\\n💾 حفظ رسالة المستخدم - Saving user message...")
            try:
                # Save message
                conversation_logger.save_message(
                    conversation_id=conversation_id,
                    role="user",
                    content=msg.content,
                    room_name=ctx.room.name,
                    metadata={"language": "ar"}
                )
                print("✅ تم حفظ رسالة المستخدم - User message saved!")

                # Try to extract user info (name/phone)
                user_info = extract_user_info(msg.content)
                if user_info["name"] and user_info["phone"]:
                    print(f"👤 اكتشاف معلومات المستخدم - Detected user info: {user_info['name']} - {user_info['phone']}")
                    try:
                        users_manager.save_user(
                            name=user_info["name"],
                            phone=user_info["phone"]
                        )
                        print("✅ تم حفظ المستخدم - User saved to database!")
                    except Exception as e:
                        print(f"⚠️ خطأ في حفظ المستخدم - Error saving user: {e}")
                elif user_info["name"] or user_info["phone"]:
                    print(f"ℹ️ معلومات جزئية - Partial info: name={user_info['name']}, phone={user_info['phone']}")

            except Exception as e:
                print(f"❌ خطأ في حفظ رسالة المستخدم - Error saving user message: {e}")"""

content = content.replace(old_user_handler, new_user_handler)

# Write updated content
with open('avatary/agent.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Updated agent.py with user extraction!")
print("   - Added users_manager import")
print("   - Added extract_user_info() helper function")
print("   - Added user extraction to message handler")
