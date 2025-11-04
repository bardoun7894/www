#!/usr/bin/env python3
"""
Test script to verify database connection using service_role key
"""
import asyncio
import os
import sys
import json
import subprocess

async def test_db_connection():
    """Test database connection using curl"""
    # Get environment variables directly from .env file
    with open('.env', 'r') as env_file:
        env_lines = env_file.readlines()
    
    supabase_url = None
    service_role_key = None
    
    for line in env_lines:
        if line.startswith('SUPABASE_URL='):
            supabase_url = line.split('=', 1)[1].strip()
        elif line.startswith('SUPABASE_SERVICE_ROLE_KEY='):
            service_role_key = line.split('=', 1)[1].strip()
    
    if not supabase_url or not service_role_key:
        print("Error: SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY environment variables not set")
        return False
    
    print("=== Testing Database Connection ===")
    print(f"URL: {supabase_url}")
    print(f"Key: {service_role_key[:10]}...")
    
    # Test basic connection with curl
    try:
        # Test if we can connect to conversations table
        result = subprocess.run([
            'curl', '-s', '-X', 'GET',
            f'{supabase_url}/rest/v1/conversations?select=count&limit=1',
            '-H', f'apikey: {service_role_key}',
            '-H', 'Authorization: Bearer ' + service_role_key,
            '-H', 'Content-Type: application/json',
            '-H', 'Prefer: return=minimal'
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            response = json.loads(result.stdout)
            if 'error' in response:
                print(f"✗ Database error: {response['message']}")
                return False
            else:
                count = response[0]['count'] if response and len(response) > 0 else 0
                print(f"✓ Database connection successful!")
                print(f"✓ Found {count} conversations")
                return True
        else:
            print(f"✗ Connection failed with code {result.returncode}")
            print(f"Error output: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_db_connection())
    
    if success:
        print("\n=== Database Setup Status ===")
        print("✓ Database is accessible and working")
        print("\nNext steps:")
        print("1. Run the SQL script to add VideoAvatar tables:")
        print("   Go to Supabase dashboard > SQL Editor")
        print("   Copy contents of add_videoavatar_tables.sql")
        print("   Run the script to create missing tables")
        print("\n2. Test the application:")
        print("   cd /var/www/Avatar/videoAvatar/backend")
        print("   python3 test_app.py")
    else:
        print("\n=== Database Setup Status ===")
        print("✗ Database connection failed")
        print("\nTroubleshooting:")
        print("1. Check if .env file exists and has correct values")
        print("2. Verify Supabase project is active")
        print("3. Check network connectivity")


