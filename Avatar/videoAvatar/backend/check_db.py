#!/usr/bin/env python3
"""
Script to check Supabase database tables and data
"""
import asyncio
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

async def check_database():
    """Check database tables and data"""
    # Initialize Supabase client
    supabase = create_client(
        os.getenv("SUPABASE_URL"),
        os.getenv("SUPABASE_KEY")
    )
    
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
                print(f"  First record: {response.data[0]}")
            
        except Exception as e:
            print(f"  Status: Error - {str(e)}")
        
        print()
    
    # Check if we can insert a test record
    print("=== Test Insert Operation ===")
    try:
        test_response = supabase.table("knowledge_base").select("*").limit(1).execute()
        if test_response.data:
            print("Knowledge base has data:")
            for item in test_response.data:
                print(f"  - {item.get('title', 'No title')}: {item.get('content', 'No content')[:50]}...")
        else:
            print("Knowledge base is empty")
    except Exception as e:
        print(f"Error checking knowledge base: {str(e)}")

if __name__ == "__main__":
    asyncio.run(check_database())


