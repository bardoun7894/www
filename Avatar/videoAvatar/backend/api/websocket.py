from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, List, Optional, Any
import json
import asyncio
from services.token_tracker import TokenTracker
from services.error_tracker import ErrorTracker
from agents.supabase_agent import SupabaseAgent

router = APIRouter()

# Initialize services
token_tracker = TokenTracker()
error_tracker = ErrorTracker()
supabase_agent = SupabaseAgent()

# Store active connections
active_connections: List[WebSocket] = []

@router.websocket("/dashboard")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time dashboard updates"""
    await websocket.accept()
    active_connections.append(websocket)
    
    try:
        # Send initial data
        await send_initial_data(websocket)
        
        # Keep connection alive and send updates
        while True:
            # Wait for a message from client (could be used for subscriptions)
            try:
                data = await asyncio.wait_for(websocket.receive_text(), timeout=1.0)
                # Process client message if needed
                # For now, just keep connection alive
            except asyncio.TimeoutError:
                # Send periodic updates
                await send_periodic_update(websocket)
                continue
            except WebSocketDisconnect:
                break
                
    except WebSocketDisconnect:
        pass
    finally:
        # Remove connection when disconnected
        if websocket in active_connections:
            active_connections.remove(websocket)

async def send_initial_data(websocket: WebSocket):
    """Send initial data to new connection"""
    try:
        # Get current data
        active_conversations = await supabase_agent.get_active_conversations_count()
        current_balance = await token_tracker.get_current_balance()
        system_health = await error_tracker.get_system_health_metrics()
        
        # Send initial data
        initial_data = {
            "type": "initial",
            "data": {
                "active_conversations": active_conversations,
                "current_balance": current_balance,
                "system_health": system_health
            }
        }
        
        await websocket.send_text(json.dumps(initial_data))
    except Exception as e:
        print(f"Error sending initial data: {e}")

async def send_periodic_update(websocket: WebSocket):
    """Send periodic updates to connected clients"""
    try:
        # Get updated data
        error_rate = await error_tracker.get_error_rate("hour")
        errors_by_agent = await error_tracker.get_errors_by_agent("hour")
        
        # Send update
        update_data = {
            "type": "update",
            "data": {
                "error_rate": error_rate,
                "errors_by_agent": errors_by_agent,
                "timestamp": asyncio.get_event_loop().time()
            }
        }
        
        await websocket.send_text(json.dumps(update_data))
    except Exception as e:
        print(f"Error sending periodic update: {e}")

async def broadcast_to_all(message: Dict[str, Any]):
    """Broadcast message to all connected clients"""
    if not active_connections:
        return
        
    message_str = json.dumps(message)
    
    # Send to all active connections
    for connection in active_connections.copy():
        try:
            await connection.send_text(message_str)
        except Exception as e:
            print(f"Error broadcasting to client: {e}")
            # Remove failed connection
            if connection in active_connections:
                active_connections.remove(connection)

# Function to be called by other parts of the application
async def notify_dashboard_update(update_type: str, data: Dict[str, Any]):
    """Notify all dashboard clients of an update"""
    message = {
        "type": update_type,
        "data": data,
        "timestamp": asyncio.get_event_loop().time()
    }
    
    await broadcast_to_all(message)


