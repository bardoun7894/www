/**
 * LiveKit Token Generation API Route
 * POST /api/livekit-token
 */

import { NextRequest, NextResponse } from 'next/server';
import { generateToken } from '@/lib/livekit/token';
import { generateRoomName } from '@/lib/utils';

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const {
      roomName = generateRoomName(),
      participantName = 'Guest',
      participantIdentity,
      metadata,
    } = body;

    // Generate LiveKit access token
    const tokenData = await generateToken({
      roomName,
      participantName,
      participantIdentity,
      metadata,
    });

    // Return token and room info
    return NextResponse.json({
      success: true,
      data: {
        ...tokenData,
        serverUrl: process.env.NEXT_PUBLIC_LIVEKIT_URL,
      },
    });
  } catch (error) {
    console.error('Error generating LiveKit token:', error);

    return NextResponse.json(
      {
        success: false,
        error: error instanceof Error ? error.message : 'Failed to generate token',
      },
      { status: 500 }
    );
  }
}

// GET method for room creation without participant info
export async function GET(request: NextRequest) {
  try {
    const searchParams = request.nextUrl.searchParams;
    const roomName = searchParams.get('room') || generateRoomName();

    const tokenData = await generateToken({
      roomName,
      participantName: 'Guest',
    });

    return NextResponse.json({
      success: true,
      data: {
        ...tokenData,
        serverUrl: process.env.NEXT_PUBLIC_LIVEKIT_URL,
      },
    });
  } catch (error) {
    console.error('Error generating LiveKit token:', error);

    return NextResponse.json(
      {
        success: false,
        error: error instanceof Error ? error.message : 'Failed to generate token',
      },
      { status: 500 }
    );
  }
}
