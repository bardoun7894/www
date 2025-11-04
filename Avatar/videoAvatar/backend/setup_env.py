#!/usr/bin/env python3
"""
Setup script for VideoAvatar environment configuration.
This script helps users set up their environment variables properly.
"""

import os
import sys
from pathlib import Path

def create_env_file():
    """Create a .env file from the example template."""
    env_example_path = Path(__file__).parent / "env.example"
    env_path = Path(__file__).parent / ".env"
    
    if env_path.exists():
        print("⚠️  .env file already exists. Do you want to overwrite it? (y/n)")
        response = input().strip().lower()
        if response != 'y':
            print("Setup cancelled.")
            return
    
    if not env_example_path.exists():
        print("❌ env.example file not found. Please ensure it exists in the backend directory.")
        return
    
    # Copy the example file to .env
    with open(env_example_path, 'r') as example_file:
        content = example_file.read()
    
    with open(env_path, 'w') as env_file:
        env_file.write(content)
    
    print(f"✅ Created .env file at {env_path}")
    print("\n📝 Please edit the .env file and add your API keys:")
    print("   - SUPABASE_URL and SUPABASE_KEY")
    print("   - OPENAI_API_KEY")
    print("   - ELEVENLABS_API_KEY")
    print("   - TAVUS_API_KEY")
    print("   - LIVEKIT_URL, LIVEKIT_API_KEY, and LIVEKIT_API_SECRET")
    print("\n🔑 You can get these keys from:")
    print("   - Supabase: https://supabase.com/dashboard")
    print("   - OpenAI: https://platform.openai.com/api-keys")
    print("   - ElevenLabs: https://elevenlabs.io/app/settings/api-keys")
    print("   - Tavus: https://app.tavus.io/developer/api-keys")
    print("   - LiveKit: https://cloud.livekit.io/")

def check_env_vars():
    """Check if required environment variables are set."""
    env_path = Path(__file__).parent / ".env"
    
    if not env_path.exists():
        print("❌ .env file not found. Please run setup first.")
        return False
    
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv(env_path)
    
    required_vars = [
        "SUPABASE_URL",
        "SUPABASE_KEY",
        "OPENAI_API_KEY",
        "ELEVENLABS_API_KEY",
        "TAVUS_API_KEY",
        "LIVEKIT_URL",
        "LIVEKIT_API_KEY",
        "LIVEKIT_API_SECRET"
    ]
    
    missing_vars = []
    placeholder_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if not value:
            missing_vars.append(var)
        elif value.startswith("your_") or value == "wss://your-livekit-server.com":
            placeholder_vars.append(var)
    
    if missing_vars:
        print("❌ Missing environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        return False
    
    if placeholder_vars:
        print("⚠️  Environment variables with placeholder values:")
        for var in placeholder_vars:
            print(f"   - {var}")
        print("\nPlease update these with your actual API keys.")
        return False
    
    print("✅ All environment variables are properly configured!")
    return True

def main():
    """Main setup function."""
    print("🚀 VideoAvatar Environment Setup")
    print("=" * 40)
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "check":
            check_env_vars()
        elif sys.argv[1] == "create":
            create_env_file()
        else:
            print("Usage: python setup_env.py [create|check]")
    else:
        # Default behavior: create and check
        create_env_file()
        print("\n" + "=" * 40)
        check_env_vars()

if __name__ == "__main__":
    main()
