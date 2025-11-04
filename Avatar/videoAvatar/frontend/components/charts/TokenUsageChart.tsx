"use client"

import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

interface TokenUsageData {
  date: string;
  tokens: number;
}

interface TokenUsageChartProps {
  data: TokenUsageData[];
  period?: string;
}

export function TokenUsageChart({ data, period = "week" }: TokenUsageChartProps) {
  const formatDate = (dateStr: string) => {
    const date = new Date(dateStr);
    if (period === "day") {
      return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
    } else if (period === "week" || period === "month") {
      return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    }
    return dateStr;
  };

  return (
    <ResponsiveContainer width="100%" height={300}>
      <LineChart data={data} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
        <XAxis 
          dataKey="date" 
          tickFormatter={formatDate}
          stroke="#6b7280"
        />
        <YAxis stroke="#6b7280" />
        <Tooltip 
          contentStyle={{ 
            backgroundColor: '#ffffff', 
            border: '1px solid #e5e7eb',
            borderRadius: '6px'
          }}
          labelFormatter={(value) => `Date: ${formatDate(value as string)}`}
          formatter={(value) => [`${value} tokens`, 'Usage']}
        />
        <Line 
          type="monotone" 
          dataKey="tokens" 
          stroke="#2563eb" 
          strokeWidth={2}
          dot={{ fill: '#2563eb', r: 4 }}
          activeDot={{ r: 6 }}
        />
      </LineChart>
    </ResponsiveContainer>
  );
}


