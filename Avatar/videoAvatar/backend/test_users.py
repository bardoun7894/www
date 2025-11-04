import subprocess
import json
import os

# Get environment variables
supabase_url = os.environ.get('SUPABASE_URL')
anon_key = os.environ.get('SUPABASE_ANON_KEY')

if not supabase_url or not anon_key:
    print('Error: SUPABASE_URL or SUPABASE_ANON_KEY not found in environment')
    exit(1)

print('=== Testing Database Connection ===')
print(f'URL: {supabase_url}')

# Test if we can connect to users table
result = subprocess.run([
    'curl', '-s', '-X', 'GET',
    f'{supabase_url}/rest/v1/users?select=count&limit=1',
    '-H', f'apikey: {anon_key}',
    '-H', f'Authorization: Bearer {anon_key}',
    '-H', 'Content-Type: application/json',
    '-H', 'Prefer: return=minimal'
], capture_output=True, text=True)

if result.returncode == 0:
    response = json.loads(result.stdout)
    if 'error' in response:
        print(f'✗ Database error: {response["message"]}')
    else:
        count = response[0]['count'] if response and len(response) > 0 else 0
        if count > 0:
            print(f'✓ Users table exists with {count} records')
        else:
            print('✓ Users table exists but is empty')
else:
    print(f'✗ Connection failed with code {result.returncode}')
    print(f'Error output: {result.stderr}')
