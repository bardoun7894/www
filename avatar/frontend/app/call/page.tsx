'use client';

import { useEffect, useState, Suspense } from 'react';
import { useSearchParams } from 'next/navigation';
import { LiveKitRoom, VideoConference, RoomAudioRenderer } from '@livekit/components-react';
import { motion } from 'framer-motion';
import { GlassCard } from '@/components/ui';
import { Loader2 } from 'lucide-react';

function CallPageContent() {
  const searchParams = useSearchParams();
  const roomName = searchParams.get('room') || 'default-room';

  const [token, setToken] = useState<string>('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string>('');

  useEffect(() => {
    async function getToken() {
      try {
        const response = await fetch(`/api/livekit-token?room=${roomName}`);
        const data = await response.json();

        if (data.success) {
          setToken(data.data.token);
        } else {
          setError(data.error || 'Failed to get token');
        }
      } catch (err) {
        setError('Failed to connect to server');
        console.error(err);
      } finally {
        setLoading(false);
      }
    }

    getToken();
  }, [roomName]);

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center p-4">
        <motion.div
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
        >
          <GlassCard variant="elevated" padding="lg" className="text-center">
            <Loader2 className="w-12 h-12 animate-spin mx-auto mb-4 text-blue-600" />
            <h2 className="text-2xl font-semibold mb-2" style={{ color: 'var(--galileo-text-primary)' }}>
              Connecting to room...
            </h2>
            <p className="text-sm" style={{ color: 'var(--galileo-text-secondary)' }}>
              Room: {roomName}
            </p>
          </GlassCard>
        </motion.div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex min-h-screen items-center justify-center p-4">
        <motion.div
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
        >
          <GlassCard variant="elevated" padding="lg" className="text-center">
            <div className="w-16 h-16 rounded-full bg-red-100 flex items-center justify-center mx-auto mb-4">
              <span className="text-3xl">⚠️</span>
            </div>
            <h2 className="text-2xl font-semibold mb-2 text-red-600">
              Connection Error
            </h2>
            <p className="text-sm mb-4" style={{ color: 'var(--galileo-text-secondary)' }}>
              {error}
            </p>
            <button
              onClick={() => window.location.href = '/'}
              className="galileo-btn-depth px-6 py-3"
            >
              Back to Home
            </button>
          </GlassCard>
        </motion.div>
      </div>
    );
  }

  return (
    <div className="h-screen w-full relative">
      <LiveKitRoom
        serverUrl={process.env.NEXT_PUBLIC_LIVEKIT_URL!}
        token={token}
        connect={true}
        video={true}
        audio={true}
        className="h-full w-full"
      >
        <VideoConference />
        <RoomAudioRenderer />
      </LiveKitRoom>
    </div>
  );
}

export default function CallPage() {
  return (
    <Suspense fallback={
      <div className="flex min-h-screen items-center justify-center">
        <Loader2 className="w-12 h-12 animate-spin text-blue-600" />
      </div>
    }>
      <CallPageContent />
    </Suspense>
  );
}
