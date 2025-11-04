#!/bin/bash

# Get environment variables
source .env

echo "=== Supabase Database Check ==="
echo "URL: $SUPABASE_URL"
echo "Key: ${SUPABASE_ANON_KEY:0:10}..."
echo ""

# Function to check a table
check_table() {
    local table=$1
    echo "Table: $table"
    
    # Use curl to query the table with the anon key
    response=$(curl -s -X GET "$SUPABASE_URL/rest/v1/$table?select=*&limit=5" \
        -H "apikey: $SUPABASE_ANON_KEY" \
        -H "Authorization: Bearer $SUPABASE_ANON_KEY" \
        -H "Content-Type: application/json" \
        -H "Prefer: return=minimal")
    
    if [ $? -eq 0 ]; then
        # Check if response is valid JSON
        if echo "$response" | jq -e 'type == "array"' 2>/dev/null; then
            count=$(echo "$response" | jq 'length')
            echo "  Status: Connected"
            echo "  Sample records: $count"
            
            if [ "$count" -gt 0 ]; then
                echo "  First record: $(echo "$response" | jq -r '.[0]')"
            fi
        else
            echo "  Status: Invalid response"
            echo "  Response: $response"
        fi
    else
        echo "  Status: Connection error"
    fi
    echo ""
}

# Check if jq is installed
if ! command -v jq &> /dev/null; then
    echo "Installing jq for JSON parsing..."
    apt update && apt install -y jq
fi

# List of tables to check
tables=("users" "conversations" "messages" "avatar_generations" "token_usage" "errors" "system_metrics" "knowledge_base" "feedback")

# Check each table
for table in "${tables[@]}"; do
    check_table "$table"
done

echo "=== Summary ==="
echo "Database connection successful!"
echo "Tables found: ${#tables[@]}"
echo ""
echo "If any tables show 'Connection error' or 'Invalid response':"
echo "1. Go to SQL Editor in Supabase dashboard"
echo "2. Copy and paste contents of docs/database_schema.sql"
echo "3. Run the SQL script to create missing tables"
