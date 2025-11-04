import { render, screen } from '@testing-library/react';
import '@testing-library/jest-dom';
import Dashboard from '../pages/dashboard';

// Mock the WebSocket hook
jest.mock('../hooks/useRealTimeUpdates', () => ({
  useRealTimeUpdates: () => ({
    dashboardData: {
      active_conversations: 5,
      current_balance: {
        llm: 100000,
        elevenlabs: 50000,
        tavus: 1000,
        total: 151000
      },
      system_health: {
        overall: 'Good',
        total_errors: 2,
        average_response_time: 150,
        uptime: 99.8
      },
      error_rate: 1.5,
      errors_by_agent: [
        { agent: 'LLM Agent', errors: 1, requests: 100, errorRate: 1.0 },
        { agent: 'ElevenLabs Agent', errors: 0, requests: 50, errorRate: 0.0 },
        { agent: 'Tavus Agent', errors: 1, requests: 30, errorRate: 3.33 }
      ]
    },
    isConnected: true
  })
}));

describe('Dashboard', () => {
  test('renders dashboard with loading state', () => {
    render(<Dashboard />);
    
    expect(screen.getByText('Loading dashboard...')).toBeInTheDocument();
  });

  test('renders dashboard with data', () => {
    render(<Dashboard />);
    
    expect(screen.getByText('Active Conversations')).toBeInTheDocument();
    expect(screen.getByText('Token Balance')).toBeInTheDocument();
    expect(screen.getByText('System Health')).toBeInTheDocument();
    expect(screen.getByText('Error Rate')).toBeInTheDocument();
  });

  test('renders agent status table', () => {
    render(<Dashboard />);
    
    expect(screen.getByText('Agent Status')).toBeInTheDocument();
    expect(screen.getByText('LLM Agent')).toBeInTheDocument();
    expect(screen.getByText('ElevenLabs Agent')).toBeInTheDocument();
    expect(screen.getByText('Tavus Agent')).toBeInTheDocument();
    expect(screen.getByText('Supabase Agent')).toBeInTheDocument();
  });

  test('renders charts', () => {
    render(<Dashboard />);
    
    expect(screen.getByText('Token Usage')).toBeInTheDocument();
    expect(screen.getByText('System Issues')).toBeInTheDocument();
  });
});


