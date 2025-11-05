#!/usr/bin/env python3
"""
Update the user message handler to extract and save user info
"""
import os

agent_path = '/var/www/avatar /avatary/agent.py'

with open(agent_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace the user message handler
old_handler = '''                print("✅ تم حفظ رسالة المستخدم - User message saved!")
            except Exception as e:
                print(f"❌ خطأ في حفظ رسالة المستخدم - Error saving user message: {e}")'''

new_handler = '''                print("✅ تم حفظ رسالة المستخدم - User message saved!")
                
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
                print(f"❌ خطأ في حفظ رسالة المستخدم - Error saving user message: {e}")'''

content = content.replace(old_handler, new_handler)

with open(agent_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Step 3: Updated user message handler to extract and save user info")
