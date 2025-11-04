"use client"

import { useState, useRef, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { 
  Mic, 
  MicOff, 
  Video, 
  VideoOff, 
  Phone, 
  PhoneOff,
  MessageSquare,
  Settings
} from 'lucide-react';
import { 
  DisconnectButton, 
  VideoConference, 
  useLiveKitRoom, 
  useLocalParticipant,
  useTracks,
  RoomAudioRenderer
} from '@livekit/components-react';
import { Room, RoomEvent, RemoteTrack, RemoteTrackPublication, InternalRoomConnectOptions } from 'livekit-client';

export default function VideoCall() {
  const [isConnected, setIsConnected] = useState(false);
  const [isMuted, setIsMuted] = useState(false);
  const [isCameraOn, setIsCameraOn] = useState(true);
  const [callDuration, setCallDuration] = useState(0);
  const [showChat, setShowChat] = useState(false);
  const [messages, setMessages] = useState([
    { id: 1, sender: 'avatar', text: 'مرحباً! كيف يمكنني مساعدتك اليوم؟', timestamp: new Date() },
    { id: 2, sender: 'user', text: 'أريد أن أسأل عن...', timestamp: new Date() }
  ]);
  const [newMessage, setNewMessage] = useState('');
  const [conversationUrl, setConversationUrl] = useState('');
  const [token, setToken] = useState('');
  const [serverUrl, setServerUrl] = useState('');
  const videoRef = useRef<HTMLVideoElement>(null);
  const localVideoRef = useRef<HTMLVideoElement>(null);
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const audioChunksRef = useRef<Blob[]>([]);

  useEffect(() => {
    let interval: NodeJS.Timeout;
    if (isConnected) {
      interval = setInterval(() => {
        setCallDuration(prev => prev + 1);
      }, 1000);
    }
    return () => clearInterval(interval);
  }, [isConnected]);

  const formatTime = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  const toggleMute = () => {
    setIsMuted(!isMuted);
    // Implementation for muting/unmuting microphone
  };

  const toggleCamera = () => {
    setIsCameraOn(!isCameraOn);
    // Implementation for turning camera on/off
  };

  const startCall = async () => {
    try {
      // Request camera and microphone permissions
      const stream = await navigator.mediaDevices.getUserMedia({ 
        video: true, 
        audio: true 
      });
      
      if (localVideoRef.current) {
        localVideoRef.current.srcObject = stream;
      }
      
      // Set up media recorder for audio recording
      const audioStream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaRecorderRef.current = new MediaRecorder(audioStream);
      audioChunksRef.current = [];
      
      mediaRecorderRef.current.ondataavailable = (event) => {
        if (event.data.size > 0) {
          audioChunksRef.current.push(event.data);
        }
      };
      
      mediaRecorderRef.current.onstop = async () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
        const audioArrayBuffer = await audioBlob.arrayBuffer();
        const audioData = new Uint8Array(audioArrayBuffer);
        
        // Send audio to backend for processing
        await sendAudioToBackend(audioData);
      };
      
      // Connect to backend to start conversation
      const response = await fetch('/api/conversations', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ user_id: 'user123' }),
      });
      
      const data = await response.json();
      
      if (data.conversation_url) {
        setConversationUrl(data.conversation_url);
        
        // Use the WebRTC details returned from the backend
        if (data.webrtc_url && data.webrtc_token) {
          setServerUrl(data.webrtc_url);
          setToken(data.webrtc_token);
        } else {
          // Fallback to extracting from conversation URL if WebRTC details not provided
          // This would depend on how Tavus returns the connection details
          setServerUrl('wss://your-livekit-server.com');
          setToken('your-livekit-token');
        }
        
        setIsConnected(true);
      }
      
    } catch (error) {
      console.error('Error accessing media devices:', error);
    }
  };

  const endCall = async () => {
    setIsConnected(false);
    setCallDuration(0);
    
    // Stop media recorder if it's recording
    if (mediaRecorderRef.current && mediaRecorderRef.current.state === 'recording') {
      mediaRecorderRef.current.stop();
    }
    
    // End conversation on backend
    try {
      await fetch('/api/conversations/end', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ conversation_id: 'current_conversation_id' }),
      });
    } catch (error) {
      console.error('Error ending conversation:', error);
    }
  };

  const sendAudioToBackend = async (audioData: Uint8Array) => {
    try {
      const response = await fetch('/api/messages', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          user_id: 'user123',
          conversation_id: 'current_conversation_id',
          audio_data: Array.from(audioData), // Convert Uint8Array to regular array for JSON serialization
        }),
      });
      
      const data = await response.json();
      
      if (data.video) {
        // Update the avatar video with the new response
        if (videoRef.current) {
          videoRef.current.src = data.video;
        }
      }
      
      // Add the response to messages
      if (data.text) {
        setMessages(prev => [...prev, {
          id: prev.length + 1,
          sender: 'avatar',
          text: data.text,
          timestamp: new Date()
        }]);
      }
    } catch (error) {
      console.error('Error sending audio to backend:', error);
    }
  };

  const startRecording = () => {
    if (mediaRecorderRef.current && mediaRecorderRef.current.state !== 'recording') {
      audioChunksRef.current = [];
      mediaRecorderRef.current.start();
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && mediaRecorderRef.current.state === 'recording') {
      mediaRecorderRef.current.stop();
    }
  };

  const sendMessage = () => {
    if (newMessage.trim()) {
      setMessages([...messages, {
        id: messages.length + 1,
        sender: 'user',
        text: newMessage,
        timestamp: new Date()
      }]);
      setNewMessage('');
      // Implementation for sending message to backend
    }
  };

  // LiveKit room component
  const LiveKitRoomComponent = () => {
    const { room } = useLiveKitRoom({
      serverUrl,
      token,
      connectOptions: {
        autoConnect: true,
        audio: true,
        video: true,
      } as Partial<InternalRoomConnectOptions>
    });

    useEffect(() => {
      if (room) {
        room.on(RoomEvent.TrackSubscribed, (track: RemoteTrack, publication: RemoteTrackPublication, participant) => {
          // Handle track subscription
          if (track.kind === 'video') {
            // Attach video track to our video element
            if (videoRef.current) {
              track.attach(videoRef.current);
            }
          }
        });
      }
    }, [room]);

    return (
      <>
        <VideoConference />
        <RoomAudioRenderer />
      </>
    );
  };

  return (
    <div className="flex h-screen bg-gray-900">
      {/* Main Video Area */}
      <div className="flex-1 flex flex-col">
        {/* Video Display */}
        <div className="flex-1 relative bg-black">
          {/* Avatar Video */}
          {isConnected && serverUrl && token ? (
            <LiveKitRoomComponent />
          ) : (
            <video
              ref={videoRef}
              className="w-full h-full object-cover"
              autoPlay
              playsInline
            />
          )}
          
          {/* Local Video (Picture in Picture) */}
          {isCameraOn && (
            <div className="absolute bottom-4 right-4 w-48 h-36 bg-gray-800 rounded-lg overflow-hidden">
              <video
                ref={localVideoRef}
                className="w-full h-full object-cover"
                autoPlay
                playsInline
                muted
              />
            </div>
          )}
          
          {/* Connection Status */}
          <div className="absolute top-4 left-4">
            <Badge variant={isConnected ? "success" : "destructive"} className="text-white">
              {isConnected ? "Connected" : "Disconnected"}
            </Badge>
          </div>
          
          {/* Call Duration */}
          {isConnected && (
            <div className="absolute top-4 left-1/2 transform -translate-x-1/2">
              <Badge variant="secondary" className="text-white bg-black/50">
                {formatTime(callDuration)}
              </Badge>
            </div>
          )}
        </div>
        
        {/* Controls */}
        <div className="bg-gray-800 p-4">
          <div className="flex justify-center items-center space-x-4">
            {!isConnected ? (
              <Button 
                onClick={startCall}
                className="bg-blue-600 hover:bg-blue-700 rounded-full p-4"
              >
                <Phone className="h-6 w-6" />
              </Button>
            ) : (
              <>
                <Button
                  onClick={toggleMute}
                  variant={isMuted ? "destructive" : "secondary"}
                  className="rounded-full p-4"
                  onMouseDown={startRecording}
                  onMouseUp={stopRecording}
                  onTouchStart={startRecording}
                  onTouchEnd={stopRecording}
                >
                  {isMuted ? <MicOff className="h-6 w-6" /> : <Mic className="h-6 w-6" />}
                </Button>
                
                <Button
                  onClick={toggleCamera}
                  variant={isCameraOn ? "secondary" : "destructive"}
                  className="rounded-full p-4"
                >
                  {isCameraOn ? <Video className="h-6 w-6" /> : <VideoOff className="h-6 w-6" />}
                </Button>
                
                <Button
                  onClick={() => setShowChat(!showChat)}
                  variant="secondary"
                  className="rounded-full p-4"
                >
                  <MessageSquare className="h-6 w-6" />
                </Button>
                
                <Button
                  onClick={endCall}
                  variant="destructive"
                  className="rounded-full p-4"
                >
                  <PhoneOff className="h-6 w-6" />
                </Button>
              </>
            )}
          </div>
        </div>
      </div>
      
      {/* Chat Sidebar */}
      {showChat && (
        <div className="w-80 bg-gray-800 flex flex-col">
          <div className="p-4 border-b border-gray-700">
            <h3 className="text-white font-medium">Chat</h3>
          </div>
          
          <div className="flex-1 overflow-y-auto p-4 space-y-4">
            {messages.map((message) => (
              <div
                key={message.id}
                className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
              >
                <div
                  className={`max-w-xs px-4 py-2 rounded-lg ${
                    message.sender === 'user'
                      ? 'bg-blue-600 text-white'
                      : 'bg-gray-700 text-white'
                  }`}
                >
                  <p>{message.text}</p>
                  <p className="text-xs opacity-70 mt-1">
                    {message.timestamp.toLocaleTimeString()}
                  </p>
                </div>
              </div>
            ))}
          </div>
          
          <div className="p-4 border-t border-gray-700">
            <div className="flex space-x-2">
              <input
                type="text"
                value={newMessage}
                onChange={(e) => setNewMessage(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
                placeholder="Type a message..."
                className="flex-1 px-3 py-2 bg-gray-700 text-white rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <Button onClick={sendMessage} className="bg-blue-600 hover:bg-blue-700">
                Send
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}


