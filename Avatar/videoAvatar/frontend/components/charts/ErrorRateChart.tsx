"use client"

import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

interface ErrorData {
  agent: string;
  errors: number;
  requests: number;
  errorRate: number;
}

interface ErrorRateChartProps {
  data: ErrorData[];
}

export function ErrorRateChart({ data }: ErrorRateChartProps) {
  return (
    <ResponsiveContainer width="100%" height={300}>
      <BarChart data={data} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
        <XAxis 
          dataKey="agent" 
          stroke="#6b7280"
        />
        <YAxis 
          stroke="#6b7280"
          label={{ value: 'Error Rate (%)', angle: -90, position: 'insideLeft' }}
        />
        <Tooltip 
          contentStyle={{ 
            backgroundColor: '#ffffff', 
            border: '1px solid #e5e7eb',
            borderRadius: '6px'
          }}
          formatter={(value, name) => {
            if (name === 'errorRate') {
              return [`${value}%`, 'Error Rate'];
            }
            return [value, name];
          }}
        />
        <Bar 
          dataKey="errorRate" 
          fill="#ef4444" 
          radius={[4, 4, 0, 0]}
        />
      </BarChart>
    </ResponsiveContainer>
  );
}


