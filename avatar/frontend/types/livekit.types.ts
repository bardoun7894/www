/**
 * LiveKit Type Definitions
 */

export interface LiveKitToken {
  token: string;
  roomName: string;
  participantIdentity: string;
  participantName?: string;
}

export interface CreateRoomRequest {
  roomName?: string;
  participantName?: string;
  metadata?: Record<string, any>;
}

export interface CreateRoomResponse {
  token: string;
  roomName: string;
  participantIdentity: string;
  serverUrl: string;
}

export interface RoomParticipant {
  identity: string;
  name?: string;
  isSpeaking: boolean;
  isMuted: boolean;
  isCameraEnabled: boolean;
}

export interface ChatMessage {
  id: string;
  senderId: string;
  senderName: string;
  content: string;
  timestamp: number;
  role: 'user' | 'assistant';
}

export type ConnectionState = 'connecting' | 'connected' | 'disconnected' | 'reconnecting';
export type CallStatus = 'idle' | 'connecting' | 'connected' | 'speaking' | 'listening' | 'ended';
