import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { BarChart3, Video, MessageSquare, Users } from 'lucide-react';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-blue-100 flex items-center justify-center p-6">
      <div className="max-w-4xl w-full space-y-8">
        <div className="text-center space-y-4">
          <h1 className="text-4xl font-bold text-blue-900">VideoAvatar</h1>
          <p className="text-xl text-blue-700">
            Arabic Avatar Video Call System with Real-time Interaction
          </p>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <Card className="hover:shadow-lg transition-shadow">
            <CardHeader>
              <div className="flex items-center space-x-2">
                <BarChart3 className="h-8 w-8 text-blue-600" />
                <CardTitle>Dashboard</CardTitle>
              </div>
              <CardDescription>
                Monitor system performance, token usage, and agent status
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/dashboard">
                <Button className="w-full">Open Dashboard</Button>
              </Link>
            </CardContent>
          </Card>
          
          <Card className="hover:shadow-lg transition-shadow">
            <CardHeader>
              <div className="flex items-center space-x-2">
                <Video className="h-8 w-8 text-blue-600" />
                <CardTitle>Video Call</CardTitle>
              </div>
              <CardDescription>
                Start a conversation with the Arabic avatar
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/video-call">
                <Button className="w-full">Start Video Call</Button>
              </Link>
            </CardContent>
          </Card>
          
          <Card className="hover:shadow-lg transition-shadow">
            <CardHeader>
              <div className="flex items-center space-x-2">
                <MessageSquare className="h-8 w-8 text-blue-600" />
                <CardTitle>Conversations</CardTitle>
              </div>
              <CardDescription>
                View and manage conversation history
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/conversations">
                <Button variant="outline" className="w-full">View Conversations</Button>
              </Link>
            </CardContent>
          </Card>
          
          <Card className="hover:shadow-lg transition-shadow">
            <CardHeader>
              <div className="flex items-center space-x-2">
                <Users className="h-8 w-8 text-blue-600" />
                <CardTitle>Agents</CardTitle>
              </div>
              <CardDescription>
                Configure and manage system agents
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Link href="/agents">
                <Button variant="outline" className="w-full">Manage Agents</Button>
              </Link>
            </CardContent>
          </Card>
        </div>
        
        <div className="text-center text-blue-700">
          <p>
            Powered by FastAPI, Next.js, Tavus, ElevenLabs, and Supabase
          </p>
        </div>
      </div>
    </div>
  );
}


