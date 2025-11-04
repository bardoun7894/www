// API client for dashboard data

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export async function getWorkflowStatus() {
  const response = await fetch(`${API_BASE_URL}/api/dashboard/workflow/status`);
  if (!response.ok) {
    throw new Error('Failed to fetch workflow status');
  }
  return response.json();
}

export async function getTokenUsage(period: string = 'week') {
  const response = await fetch(`${API_BASE_URL}/api/dashboard/tokens/usage?period=${period}`);
  if (!response.ok) {
    throw new Error('Failed to fetch token usage');
  }
  return response.json();
}

export async function getSystemIssues() {
  const response = await fetch(`${API_BASE_URL}/api/dashboard/issues/errors`);
  if (!response.ok) {
    throw new Error('Failed to fetch system issues');
  }
  return response.json();
}

export async function getAgentStatus() {
  const response = await fetch(`${API_BASE_URL}/api/dashboard/agents/status`);
  if (!response.ok) {
    throw new Error('Failed to fetch agent status');
  }
  return response.json();
}

export async function getConversationAnalytics() {
  const response = await fetch(`${API_BASE_URL}/api/dashboard/conversations/analytics`);
  if (!response.ok) {
    throw new Error('Failed to fetch conversation analytics');
  }
  return response.json();
}


