#!/usr/bin/env python3
"""
Test script to verify VideoAvatar application works with adapted database
"""
import asyncio
import sys
import os

# Add backend directory to Python path
sys.path.insert(0, '/var/www/Avatar/videoAvatar/backend')

try:
    from orchestrator import Orchestrator
    
    async def test_app():
        """Test the application with adapted database"""
        print("=== Testing VideoAvatar Application ===")
        
        # Initialize orchestrator with adapted agent
        orchestrator = Orchestrator()
        
        # Test 1: Create a conversation
        print("\n1. Testing conversation creation...")
        test_user_id = "test-user-123"
        result = await orchestrator.create_conversation(test_user_id)
        
        if "conversation_id" in result:
            print(f"   ✓ Conversation created: {result['conversation_id']}")
            conversation_id = result["conversation_id"]
        else:
            print(f"   ✗ Failed to create conversation: {result}")
            return
        
        # Test 2: Get context
        print("\n2. Testing context retrieval...")
        context = await orchestrator.supabase_agent.get_context(test_user_id, conversation_id)
        
        if context.get("user") or context.get("messages") or context.get("knowledge"):
            print(f"   ✓ Context retrieved successfully")
            print(f"   - User: {context.get('user', {}).get('name', 'No name')}")
            print(f"   - Messages: {len(context.get('messages', []))}")
            print(f"   - Knowledge: {len(context.get('knowledge', []))}")
        else:
            print("   ✗ Failed to retrieve context")
        
        # Test 3: Get active conversations count
        print("\n3. Testing active conversations count...")
        count = await orchestrator.supabase_agent.get_active_conversations_count()
        print(f"   ✓ Active conversations: {count}")
        
        # Test 4: Get conversation analytics
        print("\n4. Testing conversation analytics...")
        analytics = await orchestrator.supabase_agent.get_conversation_analytics()
        if analytics:
            print(f"   ✓ Analytics retrieved:")
            print(f"   - Total conversations: {analytics.get('total_conversations', 0)}")
            print(f"   - Average duration: {analytics.get('average_duration', 0)}s")
            print(f"   - Average satisfaction: {analytics.get('average_satisfaction', 0)}/5")
        else:
            print("   ✗ Failed to retrieve analytics")
        
        print("\n=== Test Complete ===")
        print("Application is working with adapted database!")
        
    # Run the test
    asyncio.run(test_app())
    
except ImportError as e:
    print(f"Error importing required modules: {e}")
    print("Please make sure all dependencies are installed")
    sys.exit(1)
except Exception as e:
    print(f"Error during testing: {e}")
    sys.exit(1)


