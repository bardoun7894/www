#!/usr/bin/env python3
"""
Add user extraction to agent.py
"""
import re

# Read current agent.py
with open('avatary/agent.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with "from conversation_logger import ConversationLogger"
for i, line in enumerate(lines):
    if 'from conversation_logger import ConversationLogger' in line:
        # Add users_manager import after it
        if 'from users_manager import UsersManager' not in ''.join(lines):
            lines.insert(i + 1, 'from users_manager import UsersManager\n')
        break

# Find the line with "conversation_logger = ConversationLogger()"
for i, line in enumerate(lines):
    if 'conversation_logger = ConversationLogger()' in line:
        # Add users_manager initialization after it
        if 'users_manager = UsersManager()' not in ''.join(lines):
            lines.insert(i + 1, 'users_manager = UsersManager()\n')
        break

# Add import re at the top if not present
for i, line in enumerate(lines):
    if line.startswith('import os'):
        if 'import re' not in ''.join(lines):
            lines.insert(i + 1, 'import re\n')
        break

# Write back
with open('avatary/agent.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("✅ Step 1: Added imports to agent.py")

# Now add the extract_user_info function after the imports section
with open('avatary/agent.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add helper function after the logger initialization
helper_function = '''

# Helper function to extract user info from text
def extract_user_info(text: str):
    """Extract name and phone from Arabic/English text"""
    info = {"name": None, "phone": None}
    
    # Phone patterns (various formats)
    phone_patterns = [
        r'\\+?\\d{10,15}',  # International format
        r'\\d{4,5}\\s?\\d{2}\\s?\\d{2}',  # Local format with spaces
        r'\\d{7,}',  # Simple digit sequence
    ]
    
    for pattern in phone_patterns:
        match = re.search(pattern, text)
        if match:
            info["phone"] = match.group(0).strip()
            break
    
    # Name patterns - look for Arabic names or "اسمي" patterns
    name_patterns = [
        r'اسمي\\s+([أ-ي\\s]+)',  # "My name is ..."
        r'أنا\\s+([أ-ي\\s]+)',    # "I am ..."
        r'([A-Z][a-z]+\\s+[A-Z][a-z]+)',  # English names
    ]
    
    for pattern in name_patterns:
        match = re.search(pattern, text)
        if match:
            info["name"] = match.group(1).strip()
            break
    
    return info
'''

# Find where to insert (after logger initialization)
if 'def extract_user_info' not in content:
    insert_pos = content.find('logger = logging.getLogger(__name__)')
    if insert_pos > 0:
        # Find the end of that line
        end_line = content.find('\n', insert_pos)
        content = content[:end_line+1] + helper_function + content[end_line+1:]

with open('avatary/agent.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Step 2: Added extract_user_info() helper function")
