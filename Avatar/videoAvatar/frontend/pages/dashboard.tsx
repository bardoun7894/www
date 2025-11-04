"use client"

import { useState, useEffect } from 'react';
import { Sidebar } from '@/components/ui/sidebar';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { TokenUsageChart } from '@/components/charts/TokenUsageChart';
import { ErrorRateChart } from '@/components/charts/ErrorRateChart';
import { useRealTimeUpdates } from '@/hooks/useRealTimeUpdates';
import { Activity, Users, DollarSign, AlertTriangle } from 'lucide-react';

export default function Dashboard() {
  const { dashboardData, isConnected } = useRealTimeUpdates();
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (dashboardData) {
      setLoading(false);
    }
  }, [dashboardData]);

  if (loading || !dashboardData) {
    return (
      <div className="flex h-screen bg-gray-50">
        <Sidebar />
        <main className="flex-1 flex items-center justify-center">
          <div className="text-center">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
            <p className="mt-4 text-gray-600">Loading dashboard...</p>
            <p className="mt-2 text-sm text-gray-500">
              Connection status: {isConnected ? 'Connected' : 'Connecting...'}
            </p>
          </div>
        </main>
      </div>
    );
  }

  return (
    <div className="flex h-screen bg-gray-50">
      <Sidebar />
      <main className="flex-1 p-6 space-y-6 overflow-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {/* Active Conversations Card */}
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Active Conversations</CardTitle>
              <Activity className="h-4 w-4 text-blue-600" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{dashboardData.active_conversations}</div>
              <p className="text-xs text-gray-500">
                +2 from last hour
              </p>
            </CardContent>
          </Card>
          
          {/* Token Balance Card */}
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Token Balance</CardTitle>
              <DollarSign className="h-4 w-4 text-blue-600" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{dashboardData.current_balance.total}</div>
              <p className="text-xs text-gray-500">
                LLM: {dashboardData.current_balance.llm} | 
                ElevenLabs: {dashboardData.current_balance.elevenlabs} | 
                Tavus: {dashboardData.current_balance.tavus}
              </p>
            </CardContent>
          </Card>
          
          {/* System Health Card */}
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">System Health</CardTitle>
              <Users className="h-4 w-4 text-blue-600" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">
                {dashboardData.system_health.overall}
              </div>
              <p className="text-xs text-gray-500">
                Uptime: {dashboardData.system_health.uptime}%
              </p>
            </CardContent>
          </Card>
          
          {/* Error Rate Card */}
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Error Rate</CardTitle>
              <AlertTriangle className="h-4 w-4 text-blue-600" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{dashboardData.error_rate}%</div>
              <p className="text-xs text-gray-500">
                {dashboardData.system_health.total_errors} errors today
              </p>
            </CardContent>
          </Card>
        </div>
        
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Token Usage Chart */}
          <Card>
            <CardHeader>
              <CardTitle>Token Usage</CardTitle>
              <CardDescription>
                Daily token consumption across all agents
              </CardDescription>
            </CardHeader>
            <CardContent>
              <TokenUsageChart data={[]} />
            </CardContent>
          </Card>
          
          {/* Error Rate Chart */}
          <Card>
            <CardHeader>
              <CardTitle>System Issues</CardTitle>
              <CardDescription>
                Error rate by agent
              </CardDescription>
            </CardHeader>
            <CardContent>
              <ErrorRateChart data={dashboardData.errors_by_agent} />
            </CardContent>
          </Card>
        </div>
        
        {/* Agent Status Table */}
        <Card>
          <CardHeader>
            <CardTitle>Agent Status</CardTitle>
            <CardDescription>
              Current status of all system agents
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <div className="w-3 h-3 rounded-full bg-green-500"></div>
                  <span className="font-medium">LLM Agent</span>
                </div>
                <div className="flex items-center space-x-2">
                  <Badge variant="success">Active</Badge>
                  <span className="text-sm text-gray-500">120ms</span>
                </div>
              </div>
              
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <div className="w-3 h-3 rounded-full bg-green-500"></div>
                  <span className="font-medium">ElevenLabs Agent</span>
                </div>
                <div className="flex items-center space-x-2">
                  <Badge variant="success">Active</Badge>
                  <span className="text-sm text-gray-500">250ms</span>
                </div>
              </div>
              
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <div className="w-3 h-3 rounded-full bg-green-500"></div>
                  <span className="font-medium">Tavus Agent</span>
                </div>
                <div className="flex items-center space-x-2">
                  <Badge variant="success">Active</Badge>
                  <span className="text-sm text-gray-500">450ms</span>
                </div>
              </div>
              
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <div className="w-3 h-3 rounded-full bg-green-500"></div>
                  <span className="font-medium">Supabase Agent</span>
                </div>
                <div className="flex items-center space-x-2">
                  <Badge variant="success">Active</Badge>
                  <span className="text-sm text-gray-500">80ms</span>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>
      </main>
    </div>
  );
}
