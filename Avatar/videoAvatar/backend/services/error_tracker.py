from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

class ErrorTracker:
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
    
    async def track_error(self, agent: str, error_type: str, error_message: str):
        """Track errors for monitoring"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Skipping error tracking.")
                return
                
            await supabase.table("errors").insert({
                "agent": agent,
                "error_type": error_type,
                "error_message": error_message,
                "timestamp": datetime.now().isoformat()
            }).execute()
        except Exception as e:
            print(f"Error tracking error: {e}")
    
    async def get_error_rate(self, period: str = "day") -> float:
        """Calculate error rate for a period"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning default error rate.")
                return 0.0
                
            # Calculate date range based on period
            end_date = datetime.now()
            if period == "day":
                start_date = end_date - timedelta(days=1)
            elif period == "week":
                start_date = end_date - timedelta(days=7)
            elif period == "month":
                start_date = end_date - timedelta(days=30)
            else:
                start_date = end_date - timedelta(days=1)  # Default to day
            
            # Get error count
            errors_response = supabase.table("errors").select("id").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            error_count = len(errors_response.data or [])
            
            # Get total requests (this would need to be tracked separately)
            # For now, use a placeholder
            total_requests = 1000  # Placeholder
            
            # Calculate error rate
            error_rate = (error_count / total_requests) * 100 if total_requests > 0 else 0
            
            return round(error_rate, 2)
            
        except Exception as e:
            print(f"Error calculating error rate: {e}")
            return 0.0
    
    async def get_errors_by_agent(self, period: str = "day") -> List[Dict[str, Any]]:
        """Get errors broken down by agent"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning empty agent errors.")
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
                start_date = end_date - timedelta(days=1)  # Default to day
            
            # Get errors from database
            response = supabase.table("errors").select("*").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            
            errors_data = response.data or []
            
            # Group by agent
            agent_errors = {}
            for error in errors_data:
                agent = error["agent"]
                if agent not in agent_errors:
                    agent_errors[agent] = {"errors": 0, "requests": 100}  # Placeholder requests
                agent_errors[agent]["errors"] += 1
            
            # Calculate error rate for each agent
            result = []
            for agent, data in agent_errors.items():
                error_rate = (data["errors"] / data["requests"]) * 100 if data["requests"] > 0 else 0
                result.append({
                    "agent": agent,
                    "errors": data["errors"],
                    "requests": data["requests"],
                    "errorRate": round(error_rate, 2)
                })
            
            return result
            
        except Exception as e:
            print(f"Error getting errors by agent: {e}")
            return []
    
    async def get_response_times(self, period: str = "day") -> List[Dict[str, Any]]:
        """Get response times by agent"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning empty response times.")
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
                start_date = end_date - timedelta(days=1)  # Default to day
            
            # Get system metrics from database
            response = supabase.table("system_metrics").select("*").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            
            metrics_data = response.data or []
            
            # Group by agent and calculate average response time
            agent_times = {}
            for metric in metrics_data:
                if metric["metric_name"].endswith("_response_time"):
                    agent = metric["metric_name"].replace("_response_time", "")
                    if agent not in agent_times:
                        agent_times[agent] = []
                    agent_times[agent].append(metric["metric_value"])
            
            # Calculate average response time for each agent
            result = []
            for agent, times in agent_times.items():
                avg_time = sum(times) / len(times) if times else 0
                result.append({
                    "agent": agent,
                    "response_time": round(avg_time, 2)
                })
            
            return result
            
        except Exception as e:
            print(f"Error getting response times: {e}")
            return []
    
    async def get_system_health_metrics(self) -> Dict[str, Any]:
        """Get overall system health metrics"""
        try:
            supabase = self.supabase
            if supabase is None:
                print("Supabase not configured. Returning default health metrics.")
                return {
                    "overall": "Unknown",
                    "total_errors": 0,
                    "average_response_time": 0,
                    "uptime": 0
                }
                
            # Get recent errors
            end_date = datetime.now()
            start_date = end_date - timedelta(hours=24)
            
            errors_response = supabase.table("errors").select("*").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            
            errors_data = errors_response.data or []
            
            # Get recent system metrics
            metrics_response = supabase.table("system_metrics").select("*").gte(
                "timestamp", start_date.isoformat()
            ).lte("timestamp", end_date.isoformat()).execute()
            
            metrics_data = metrics_response.data or []
            
            # Calculate health metrics
            total_errors = len(errors_data)
            
            # Calculate average response time
            response_times = [m["metric_value"] for m in metrics_data if m["metric_name"].endswith("_response_time")]
            avg_response_time = sum(response_times) / len(response_times) if response_times else 0
            
            # Determine overall health status
            if total_errors == 0:
                overall_status = "Excellent"
            elif total_errors < 5:
                overall_status = "Good"
            elif total_errors < 20:
                overall_status = "Fair"
            else:
                overall_status = "Poor"
            
            return {
                "overall": overall_status,
                "total_errors": total_errors,
                "average_response_time": round(avg_response_time, 2),
                "uptime": 100 - (total_errors * 0.1)  # Placeholder calculation
            }
            
        except Exception as e:
            print(f"Error getting system health metrics: {e}")
            return {
                "overall": "Unknown",
                "total_errors": 0,
                "average_response_time": 0,
                "uptime": 0
            }


