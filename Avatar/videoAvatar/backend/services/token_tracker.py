from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

class TokenTracker:
    def __init__(self):
        self._supabase: Optional[Client] = None
    
    @property
    def supabase(self) -> Client:
        """Lazy initialization of Supabase client"""
        if self._supabase is None:
            supabase_url = os.getenv("SUPABASE_URL")
            supabase_key = os.getenv("SUPABASE_KEY")
            
            # Only initialize if we have valid credentials
            if supabase_url and supabase_key and supabase_url != "https://placeholder.supabase.co" and supabase_key != "placeholder_supabase_key":
                self._supabase = create_client(supabase_url, supabase_key)
            else:
                # Create a mock client for development
                self._supabase = None
                
        return self._supabase
    
    async def track_token_usage(self, agent: str, tokens_used: int):
        """Track token usage for a specific agent"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Skipping token tracking.")
                return
                
            await supabase.table("token_usage").insert({
                "agent": agent,
                "tokens_used": tokens_used,
                "timestamp": datetime.now().isoformat()
            }).execute()
        except Exception as e:
            print(f"Error tracking token usage: {e}")
    
    async def get_current_balance(self) -> Dict[str, Any]:
        """Get current token balance from all providers"""
        try:
            # This would require API calls to each provider
            # For now, return placeholder values
            return {
                "llm": 100000,  # OpenAI tokens
                "elevenlabs": 50000,  # Characters
                "tavus": 1000,  # Credits
                "total": 151000
            }
        except Exception as e:
            print(f"Error getting current balance: {e}")
            return {
                "llm": 0,
                "elevenlabs": 0,
                "tavus": 0,
                "total": 0
            }
    
    async def get_token_usage_history(self, period: str = "week") -> List[Dict[str, Any]]:
        """Get token usage history for a period"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning empty usage history.")
                return []
                
            # Calculate date range based on period
            end_date = datetime.now()
            if period == "day":
                start_date = end_date - timedelta(days=1)
            elif period == "week":
                start_date = end_date - timedelta(days=7)
            elif period == "month":
                start_date = end_date - timedelta(days=30)
            else:
                start_date = end_date - timedelta(days=7)  # Default to week
            
            # Query token usage from database
            response = supabase.table("token_usage").select("*").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            
            usage_data = response.data or []
            
            # Group by date
            daily_usage = {}
            for entry in usage_data:
                date = entry["timestamp"][:10]  # Extract date part
                if date not in daily_usage:
                    daily_usage[date] = 0
                daily_usage[date] += entry["tokens_used"]
            
            # Convert to list format for chart
            result = []
            for date, tokens in daily_usage.items():
                result.append({"date": date, "tokens": tokens})
            
            # Sort by date
            result.sort(key=lambda x: x["date"])
            
            return result
            
        except Exception as e:
            print(f"Error getting token usage history: {e}")
            return []
    
    async def get_token_usage_by_agent(self, period: str = "week") -> List[Dict[str, Any]]:
        """Get token usage broken down by agent"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning empty agent usage.")
                return []
                
            # Calculate date range based on period
            end_date = datetime.now()
            if period == "day":
                start_date = end_date - timedelta(days=1)
            elif period == "week":
                start_date = end_date - timedelta(days=7)
            elif period == "month":
                start_date = end_date - timedelta(days=30)
            else:
                start_date = end_date - timedelta(days=7)  # Default to week
            
            # Query token usage from database
            response = supabase.table("token_usage").select("*").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            
            usage_data = response.data or []
            
            # Group by agent
            agent_usage = {}
            for entry in usage_data:
                agent = entry["agent"]
                if agent not in agent_usage:
                    agent_usage[agent] = 0
                agent_usage[agent] += entry["tokens_used"]
            
            # Convert to list format
            result = []
            for agent, tokens in agent_usage.items():
                result.append({"agent": agent, "tokens": tokens})
            
            return result
            
        except Exception as e:
            print(f"Error getting token usage by agent: {e}")
            return []
    
    async def get_usage_projections(self, days: int = 30) -> Dict[str, Any]:
        """Get usage projections based on historical data"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning default projections.")
                return {
                    "daily_average": 0,
                    "projected_usage": 0,
                    "days_remaining": 0,
                    "projection_period": days
                }
                
            # Get last 7 days of usage
            end_date = datetime.now()
            start_date = end_date - timedelta(days=7)
            
            response = supabase.table("token_usage").select("*").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            
            usage_data = response.data or []
            
            # Calculate daily average
            total_usage = sum(entry["tokens_used"] for entry in usage_data)
            daily_average = total_usage / 7 if usage_data else 0
            
            # Project for specified number of days
            projected_usage = daily_average * days
            
            # Get current balance
            current_balance = await self.get_current_balance()
            
            # Calculate days remaining
            days_remaining = 0
            if daily_average > 0:
                days_remaining = current_balance["total"] / daily_average
            
            return {
                "daily_average": daily_average,
                "projected_usage": projected_usage,
                "days_remaining": days_remaining,
                "projection_period": days
            }
            
        except Exception as e:
            print(f"Error getting usage projections: {e}")
            return {
                "daily_average": 0,
                "projected_usage": 0,
                "days_remaining": 0,
                "projection_period": days
            }


