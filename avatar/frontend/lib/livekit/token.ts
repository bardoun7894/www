/**
 * LiveKit Token Generation Utility
 * Server-side only - uses API secret
 */

import { AccessToken } from 'livekit-server-sdk';
import { LiveKitToken } from '@/types/livekit.types';

export interface GenerateTokenOptions {
  roomName: string;
  participantName?: string;
  participantIdentity?: string;
  metadata?: string;
}

/**
 * Generate a LiveKit access token for a participant
 */
export async function generateToken(options: GenerateTokenOptions): Promise<LiveKitToken> {
  const {
    roomName,
    participantName = 'Guest',
    participantIdentity = `participant_${Date.now()}`,
    metadata,
  } = options;

  const apiKey = process.env.LIVEKIT_API_KEY;
  const apiSecret = process.env.LIVEKIT_API_SECRET;

  if (!apiKey || !apiSecret) {
    throw new Error('LiveKit API credentials are not configured');
  }

  const at = new AccessToken(apiKey, apiSecret, {
    identity: participantIdentity,
    name: participantName,
    metadata,
  });

  at.addGrant({
    room: roomName,
    roomJoin: true,
    canPublish: true,
    canSubscribe: true,
    canPublishData: true,
  });

  const token = await at.toJwt();

  return {
    token,
    roomName,
    participantIdentity,
    participantName,
  };
}
