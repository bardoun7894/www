import subprocess
import json

# Direct API test
supabase_url = "https://uzzejiaxyvuhcfcvjyiv.supabase.co"
anon_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InV6emVqaWF4eXZ1aGNmY3ZqeWl2Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjA2NjUxOTEsImV4cCI6MjA3NjI0MTE5MX0.dnHU1HpwXsI5f7i-75K2qA9rnnzYpfjA6TqVfm3vOP0"

print("=== Testing Database Connection ===")
print(f"URL: {supabase_url}")
print(f"Key: {anon_key[:10]}...")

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
