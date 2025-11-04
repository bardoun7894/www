import os
import json
import urllib.request
import urllib.parse

# Get environment variables
supabase_url = os.environ.get('SUPABASE_URL')
anon_key = os.environ.get('SUPABASE_ANON_KEY')

if not supabase_url or not anon_key:
    print('Error: SUPABASE_URL or SUPABASE_ANON_KEY not found in environment')
    exit(1)

print('=== Testing Database Connection ===')
print('URL:', supabase_url)

# Test if we can connect to users table
try:
    # Create URL with parameters
    params = urllib.parse.urlencode({'select': 'count', 'limit': '1'})
    url = f'{supabase_url}/rest/v1/users?{params}'
    
    # Create request
    req = urllib.request.Request(url)
    req.add_header('apikey', anon_key)
    req.add_header('Authorization', f'Bearer {anon_key}')
    req.add_header('Content-Type', 'application/json')
    req.add_header('Prefer', 'return=minimal')
    
    # Make request
    with urllib.request.urlopen(req) as response:
        data = response.read().decode('utf-8')
        
        # Parse JSON response
        response_data = json.loads(data)
        
        if 'error' in response_data:
            print('✗ Database error:', response_data['message'])
        else:
            count = response_data[0]['count'] if response_data and len(response_data) > 0 else 0
            if count > 0:
                print('✓ Users table exists with', count, 'records')
            else:
                print('✓ Users table exists but is empty')
except Exception as e:
    print('✗ Connection failed:', str(e))
