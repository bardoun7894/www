#!/usr/bin/env python3
"""
Simple script to check Supabase database tables and data
"""
import os
import sys

# Add the backend directory to Python path
sys.path.insert(0, '/var/www/Avatar/videoAvatar/backend')

try:
    from supabase import create_client
    
    # Get environment variables directly
    supabase_url = os.environ.get('SUPABASE_URL')
    supabase_key = os.environ.get('SUPABASE_KEY')
    
    if not supabase_url or not supabase_key:
        print("Error: SUPABASE_URL or SUPABASE_KEY environment variables not set")
        print("Please update your .env file with actual Supabase credentials")
        sys.exit(1)
    
    # Initialize Supabase client
    supabase = create_client(supabase_url, supabase_key)
    
    # List of tables to check
    tables = [
        "users",
        "conversations", 
        "messages",
        "avatar_generations",
        "token_usage",
        "errors",
        "system_metrics",
        "knowledge_base",
        "feedback"
    ]
    
    print("=== Supabase Database Check ===\n")
    print(f"Connected to: {supabase_url}\n")
    
    # Check each table
    for table in tables:
        print(f"Table: {table}")
        try:
            # Get count of records
            response = supabase.table(table).select("*").limit(5).execute()
            count = len(response.data) if response.data else 0
            
            print(f"  Status: Connected")
            print(f"  Sample records: {count}")
            
            # Show sample data if available
            if response.data and count > 0:
                first_record = response.data[0]
                if table == "knowledge_base":
                    print(f"  First record: {first_record.get('title', 'No title')}")
                elif table == "users":
                    print(f"  First record: {first_record.get('name', 'No name')} ({first_record.get('email', 'No email')})")
                elif table == "conversations":
                    print(f"  First record: Status={first_record.get('status', 'No status')}")
                elif table == "messages":
                    print(f"  First record: {first_record.get('sender', 'No sender')} - {first_record.get('content', 'No content')[:50]}...")
                else:
                    print(f"  First record keys: {list(first_record.keys())}")
            
        except Exception as e:
            print(f"  Status: Error - {str(e)}")
        
        print()
    
    print("=== Summary ===")
    print("To properly set up your database:")
    print("1. Create a new Supabase project")
    print("2. Go to SQL Editor in Supabase dashboard")
    print("3. Copy and paste contents of docs/database_schema.sql")
    print("4. Run the SQL script to create all tables and policies")
    print("5. Update your .env file with actual Supabase URL and API key")
    
except ImportError as e:
    print(f"Error importing required modules: {e}")
    print("Please install required dependencies with: pip install -r requirements.txt")


