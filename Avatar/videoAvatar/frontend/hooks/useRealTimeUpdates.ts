import { useState, useEffect, useRef } from 'react';

interface DashboardData {
  active_conversations: number;
  current_balance: {
    llm: number;
    elevenlabs: number;
    tavus: number;
    total: number;
  };
  system_health: {
    overall: string;
    total_errors: number;
    average_response_time: number;
    uptime: number;
  };
  error_rate: number;
  errors_by_agent: Array<{
    agent: string;
    errors: number;
    requests: number;
    errorRate: number;
  }>;
}

interface WebSocketMessage {
  type: 'initial' | 'update';
  data: any;
  timestamp: number;
}

export function useRealTimeUpdates() {
  const [dashboardData, setDashboardData] = useState<DashboardData | null>(null);
  const [isConnected, setIsConnected] = useState(false);
  const ws = useRef<WebSocket | null>(null);

  useEffect(() => {
    // Create WebSocket connection
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${protocol}//${window.location.host}/ws/dashboard`;
    
    const socket = new WebSocket(wsUrl);
    ws.current = socket;

    socket.onopen = () => {
      console.log('WebSocket connected');
      setIsConnected(true);
    };

    socket.onmessage = (event) => {
      try {
        const message: WebSocketMessage = JSON.parse(event.data);
        
        if (message.type === 'initial') {
          // Set initial data
          setDashboardData(message.data);
        } else if (message.type === 'update') {
          // Update existing data
          setDashboardData(prevData => {
            if (!prevData) return message.data;
            
            // Merge updates with existing data
            return {
              ...prevData,
              ...message.data
            };
          });
        }
      } catch (error) {
        console.error('Error parsing WebSocket message:', error);
      }
    };

    socket.onclose = () => {
      console.log('WebSocket disconnected');
      setIsConnected(false);
      
      // Try to reconnect after 3 seconds
      setTimeout(() => {
        console.log('Attempting to reconnect...');
        // Reconnect by creating a new WebSocket
        const newSocket = new WebSocket(wsUrl);
        ws.current = newSocket;
      }, 3000);
    };

    socket.onerror = (error) => {
      console.error('WebSocket error:', error);
      setIsConnected(false);
    };

    // Cleanup on unmount
    return () => {
      if (socket.readyState === WebSocket.OPEN) {
        socket.close();
      }
    };
  }, []);

  return { dashboardData, isConnected };
}


