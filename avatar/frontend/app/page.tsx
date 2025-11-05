'use client';

import { motion } from 'framer-motion';
import { GlassButton, GlassCard } from '@/components/ui';
import { Video, Phone, Sparkles } from 'lucide-react';
import { useRouter } from 'next/navigation';
import { generateRoomName } from '@/lib/utils';

export default function Home() {
  const router = useRouter();

  const handleStartCall = () => {
    const roomName = generateRoomName();
    router.push(`/call?room=${roomName}`);
  };

  return (
    <div className="flex min-h-screen items-center justify-center p-4">
      <motion.div
        className="w-full max-w-4xl"
        initial={{ opacity: 0, scale: 0.9 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.5 }}
      >
        <GlassCard variant="elevated" padding="lg" className="text-center">
          {/* Logo/Icon */}
          <motion.div
            className="mx-auto mb-8 w-24 h-24 rounded-full galileo-glass-frosted flex items-center justify-center"
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
          >
            <Sparkles className="w-12 h-12 text-blue-600" />
          </motion.div>

          {/* Title */}
          <motion.h1
            className="text-5xl md:text-6xl font-bold mb-4"
            style={{ color: 'var(--galileo-text-primary)' }}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
          >
            AI Video Avatar
          </motion.h1>

          {/* Subtitle */}
          <motion.p
            className="text-xl md:text-2xl mb-8"
            style={{ color: 'var(--galileo-text-secondary)' }}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
          >
            Experience the future of communication
          </motion.p>

          {/* Description */}
          <motion.p
            className="text-base md:text-lg mb-12 max-w-2xl mx-auto"
            style={{ color: 'var(--galileo-text-tertiary)' }}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.5 }}
          >
            Connect with our AI-powered video avatar for professional voice and video calls.
            Powered by LiveKit with real-time communication and glassmorphic design.
          </motion.p>

          {/* CTA Buttons */}
          <motion.div
            className="flex flex-col sm:flex-row gap-4 justify-center items-center"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6 }}
          >
            <GlassButton
              variant="gradient"
              size="xl"
              onClick={handleStartCall}
              icon={<Video className="w-6 h-6" />}
              iconPosition="left"
              className="w-full sm:w-auto min-w-[250px]"
            >
              Start Video Call
            </GlassButton>

            <GlassButton
              variant="depth"
              size="xl"
              onClick={handleStartCall}
              icon={<Phone className="w-6 h-6" />}
              iconPosition="left"
              className="w-full sm:w-auto min-w-[250px]"
            >
              Voice Call Only
            </GlassButton>
          </motion.div>

          {/* Features */}
          <motion.div
            className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-6"
            initial={{ opacity: 0, y: 40 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.8 }}
          >
            {[
              {
                icon: <Video className="w-8 h-8 text-blue-600" />,
                title: 'HD Video Quality',
                description: 'Crystal clear video powered by LiveKit',
              },
              {
                icon: <Sparkles className="w-8 h-8 text-purple-600" />,
                title: 'AI Powered',
                description: 'Smart avatar with natural conversation',
              },
              {
                icon: <Phone className="w-8 h-8 text-green-600" />,
                title: 'Real-time',
                description: 'Low latency voice communication',
              },
            ].map((feature, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.8 + index * 0.1 }}
              >
                <GlassCard variant="subtle" padding="md" hoverable>
                  <div className="mb-4">{feature.icon}</div>
                  <h3 className="text-lg font-semibold mb-2" style={{ color: 'var(--galileo-text-primary)' }}>
                    {feature.title}
                  </h3>
                  <p className="text-sm" style={{ color: 'var(--galileo-text-secondary)' }}>
                    {feature.description}
                  </p>
                </GlassCard>
              </motion.div>
            ))}
          </motion.div>
        </GlassCard>

        {/* Footer Note */}
        <motion.p
          className="text-center mt-8 text-sm"
          style={{ color: 'var(--galileo-text-tertiary)' }}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.2 }}
        >
          Powered by Next.js 14, LiveKit, Supabase & Framer Motion
        </motion.p>
      </motion.div>
    </div>
  );
}
