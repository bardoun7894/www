#!/usr/bin/env python3
"""
Script to run SQL script using anon key
"""
import subprocess
import os

def run_sql_script():
    """Run SQL script to add VideoAvatar tables"""
    # Get environment variables
    with open('.env', 'r') as env_file:
        env_lines = env_file.readlines()
    
    supabase_url = None
    anon_key = None
    
    for line in env_lines:
        if line.startswith('SUPABASE_URL='):
            supabase_url = line.split('=', 1)[1].strip()
        elif line.startswith('SUPABASE_ANON_KEY='):
            anon_key = line.split('=', 1)[1].strip()
    
    if not supabase_url or not anon_key:
        print("Error: SUPABASE_URL or SUPABASE_ANON_KEY not found in .env")
        return False
    
    print(f"Running SQL script on {supabase_url}")
    
    # Read SQL script
    with open('add_videoavatar_tables.sql', 'r') as sql_file:
        sql_content = sql_file.read()
    
    # Run SQL script using curl
    result = subprocess.run([
        'curl', '-X', 'POST',
        f'{supabase_url}/rest/v1/rpc/endpoint',
        '-H', 'apikey: ' + anon_key,
        '-H', 'Authorization: Bearer ' + anon_key,
        '-H', 'Content-Type: application/json',
        '-d', sql_content
    ], capture_output=True, text=True)
    
    if result.returncode == 0:
        response = result.stdout
        print("✓ SQL script executed successfully")
        print("Response:", response)
        return True
    else:
        print(f"✗ Failed to execute SQL script")
        print("Error:", result.stderr)
        return False

if __name__ == "__main__":
    success = run_sql_script()
    
    if success:
        print("\n=== Next Steps ===")
        print("1. Verify tables were created:")
        print("   Go to Supabase dashboard > Table Editor")
        print("   Check if new tables exist")
        print("\n2. Test the application:")
        print("   cd /var/www/Avatar/videoAvatar/backend")
        print("   python3 test_app.py")
    else:
        print("\n=== Troubleshooting ===")
        print("1. Check if .env file has correct values")
        print("2. Verify Supabase project is active")


