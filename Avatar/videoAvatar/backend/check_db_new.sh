#!/bin/bash

# Get environment variables
source .env

echo "=== Existing Database Schema Check ==="
echo "URL: $SUPABASE_URL"
echo ""

# Function to check if a table exists
check_table_exists() {
    local table=$1
    echo "Checking table: $table"
    
    # Use curl to query the table
    response=$(curl -s -X GET "$SUPABASE_URL/rest/v1/$table?select=count&limit=1" \
        -H "apikey: $SUPABASE_ANON_KEY" \
        -H "Authorization: Bearer $SUPABASE_ANON_KEY" \
        -H "Content-Type: application/json" \
        -H "Prefer: return=minimal")
    
    if [ $? -eq 0 ]; then
        # Check if response is valid JSON
        if echo "$response" | jq -e 'type == "array"' 2>/dev/null; then
            count=$(echo "$response" | jq 'length')
            echo "  Status: EXISTS"
            echo "  Sample records: $count"
            
            if [ "$count" -gt 0 ]; then
                echo "  First record: $(echo "$response" | jq -r '.[0]')"
            fi
        else
            echo "  Status: NOT FOUND"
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

# Tables from VideoAvatar system
videoavatar_tables=("users" "conversations" "messages" "avatar_generations" "token_usage" "errors" "system_metrics" "knowledge_base" "feedback")

# Tables from existing system
existing_tables=("agents" "calls" "clients" "conversations" "qa_knowledge_base" "user_sessions" "user_feedback" "services" "tickets")

echo "=== VideoAvatar Tables ==="
for table in "${videoavatar_tables[@]}"; do
    check_table_exists "$table"
done

echo ""
echo "=== Existing System Tables ==="
for table in "${existing_tables[@]}"; do
    check_table_exists "$table"
done

echo ""
echo "=== Analysis ==="
echo "Common tables:"
echo "  - conversations: Exists in both systems"
echo ""
echo "VideoAvatar-specific tables needed:"
echo "  - users: For user profiles"
echo "  - messages: For chat messages"
echo "  - avatar_generations: For video generation tracking"
echo "  - token_usage: For API usage tracking"
echo "  - errors: For error monitoring"
echo "  - system_metrics: For performance metrics"
echo "  - knowledge_base: For contextual responses"
echo "  - feedback: For user feedback"
echo ""
echo "Options:"
echo "1. Add VideoAvatar tables to existing database"
echo "2. Create a new Supabase project for VideoAvatar"
