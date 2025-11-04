#!/usr/bin/env python3
"""
Script to create .env file with actual credentials.
This script will prompt for each required environment variable.
"""

import os
from pathlib import Path

def create_env_file():
    """Create a .env file by prompting for credentials."""
    env_path = Path(__file__).parent / ".env"
    
    # Check if .env already exists
    if env_path.exists():
        print("⚠️  .env file already exists. Do you want to overwrite it? (y/n)")
        response = input().strip().lower()
        if response != 'y':
            print("Setup cancelled.")
            return
    
    # Define required environment variables with descriptions
    env_vars = {
        "SUPABASE_URL": "Your Supabase project URL",
        "SUPABASE_KEY": "Your Supabase anon/public key",
        "SUPABASE_SERVICE_KEY": "Your Supabase service role key",
        "OPENAI_API_KEY": "Your OpenAI API key",
        "ELEVENLABS_API_KEY": "Your ElevenLabs API key",
        "ELEVENLABS_VOICE_ID": "pNInz6obpgDQGzWx0UC",
        "TAVUS_API_KEY": "Your Tavus API key",
        "TAVUS_REPLICA_ID": "Your Tavus replica ID",
        "TAVUS_PERSONA_ID": "Your Tavus persona ID",
        "LIVEKIT_URL": "wss://your-livekit-server.com",
        "LIVEKIT_API_KEY": "Your LiveKit API key",
        "LIVEKIT_API_SECRET": "Your LiveKit API secret",
        "APP_NAME": "VideoAvatar",
        "APP_VERSION": "1.0.0",
        "DEBUG": "false",
        "LOG_LEVEL": "info",
        "ALLOWED_ORIGINS": "http://localhost:3000,https://your-domain.com",
        "WS_HEARTBEAT_INTERVAL": "30",
        "WS_MAX_CONNECTIONS": "1000",
        "STORAGE_TYPE": "local",
        "STORAGE_PATH": "/tmp/videoavatar",
        "JWT_SECRET": "your_jwt_secret",
        "JWT_ALGORITHM": "HS256",
        "JWT_EXPIRE_MINUTES": "30",
        "RATE_LIMIT_PER_MINUTE": "60",
        "RATE_LIMIT_BURST": "10"
    }
    
    # Collect values for each environment variable
    env_content = []
    print("🔧 Please enter your environment variables:")
    print("=" * 50)
    
    for var, default in env_vars.items():
        if var in ["ELEVENLABS_VOICE_ID", "APP_NAME", "APP_VERSION", "DEBUG", "LOG_LEVEL", 
                  "ALLOWED_ORIGINS", "WS_HEARTBEAT_INTERVAL", "WS_MAX_CONNECTIONS", 
                  "STORAGE_TYPE", "STORAGE_PATH", "JWT_ALGORITHM", "JWT_EXPIRE_MINUTES",
                  "RATE_LIMIT_PER_MINUTE", "RATE_LIMIT_BURST"]:
            # For non-sensitive variables, use default
            value = default
        else:
            # For sensitive variables, prompt for input
            value = input(f"{var} ({default}): ").strip()
            if not value:
                value = default
        
        env_content.append(f"{var}={value}")
    
    # Write to .env file
    with open(env_path, 'w') as f:
        f.write('\n'.join(env_content))
    
    print(f"\n✅ .env file created at {env_path}")
    print("\n🚀 You can now start the application with:")
    print("   python main.py")

if __name__ == "__main__":
    create_env_file()
