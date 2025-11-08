# Transcript Saving Integration Guide

## Overview
This document describes the complete transcript saving system that persists video call conversations to the database in real-time.

## Architecture

The transcript saving system consists of three main components:

### 1. Backend API (save_transcript_api.py)
**Location**: `/var/www/avatar/avatary/save_transcript_api.py`

Provides REST API endpoints for saving transcripts:

#### Endpoints:
- **POST** `/api/save-message/{conversation_id}/{room_name}`
  - Save a single message to database
  - Request body:
    ```json
    {
      "role": "user" | "assistant",
      "content": "message text",
      "metadata": {
        "userName": "Guest",
        "timestamp": "2025-11-08T10:30:00"
      }
    }
    ```
  - Response: `{ "success": true, "message_id": "uuid", "timestamp": "..." }`

- **POST** `/api/save-messages/{conversation_id}/{room_name}`
  - Save multiple messages at once
  - Request body:
    ```json
    {
      "messages": [
        { "role": "user", "content": "text" },
        { "role": "assistant", "content": "text" }
      ],
      "user_phone": "+966..."
    }
    ```
  - Response: `{ "success": true, "saved_count": 2, "failed_count": 0, "message_ids": [...] }`

- **POST** `/api/end-conversation/{conversation_id}`
  - Mark conversation as ended and save metadata
  - Request body:
    ```json
    {
      "duration_seconds": 300,
      "summary": "Video call with Guest"
    }
    ```
  - Response: `{ "success": true, "message_count": 5, "duration_seconds": 300 }`

### 2. Frontend Integration (VideoCallInterface.tsx)
**Location**: `frontend/components/VideoCallInterface.tsx`

Handles transcript capturing and saving with the following key functions:

#### State Management
```typescript
// Refs for tracking conversation
const conversationIdRef = useRef<string>('');
const startTimeRef = useRef<number>(0);

// Refs for message deduplication
const lastFinalTranscriptRef = useRef<string>('');
const transcriptBatchRef = useRef<Map<string, string>>(new Map());

// State for UI display
const [transcripts, setTranscripts] = useState<TranscriptMessage[]>([]);
const [roomName, setRoomName] = useState<string | null>(null);
```

#### Key Functions

**`saveMessageToDatabase(role, content)`**
- Called whenever a final transcript is received
- Sends message to `/api/save-message` endpoint
- Includes conversation_id, room_name, role, and metadata
- Non-blocking: errors are logged but don't affect UI

**`endConversation()`**
- Called when component unmounts (user leaves call)
- Calculates call duration
- Sends to `/api/end-conversation` endpoint
- Includes message count and summary

**`handleTranscript(transcript)`**
- Processes incoming transcript data from LiveKit
- Differentiates between partial and final transcripts
- For FINAL transcripts:
  1. Validates it's not a duplicate
  2. Calls `saveMessageToDatabase()` to persist
  3. Replaces partial message in UI state
- For PARTIAL transcripts:
  1. Updates existing message in-place
  2. Prevents array growth from incremental updates

#### Integration Flow
```
LiveKit Transcript → handleTranscript()
                      ├─ PARTIAL: Update UI message
                      └─ FINAL:
                          ├─ saveMessageToDatabase() → API
                          └─ Update UI message

Component Unmount → endConversation() → API
```

### 3. Database Schema

Messages are stored in the existing database with:

```sql
CREATE TABLE messages (
    id INTEGER PRIMARY KEY,
    conversation_id TEXT,           -- room-{timestamp}
    room_name TEXT,                 -- LiveKit room name
    user_phone TEXT,                -- Optional user identifier
    role TEXT,                      -- "user" | "assistant"
    content TEXT,                   -- Message text
    metadata TEXT,                  -- JSON metadata
    created_at TIMESTAMP,           -- When message was saved
    last_seen TIMESTAMP             -- Last update time
)
```

## Implementation Details

### Initialization (Lines 44-92)
```typescript
useEffect(() => {
  const initializeConnection = async () => {
    // ... setup LiveKit connection ...

    // Initialize conversation tracking
    conversationIdRef.current = data.roomName;
    startTimeRef.current = Date.now();
  };

  initializeConnection();

  // Cleanup on unmount - end conversation
  return () => {
    endConversation();
  };
}, [endConversation]);
```

### Message Saving (Lines 122-156)
```typescript
const saveMessageToDatabase = useCallback(
  async (role: 'user' | 'assistant', content: string) => {
    if (!conversationIdRef.current || !roomName) return;

    try {
      const response = await fetch(
        `/api/save-message/${conversationIdRef.current}/${roomName}`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            role,
            content,
            metadata: {
              userName,
              timestamp: new Date().toISOString(),
            },
          }),
        }
      );

      if (response.ok) {
        const data = await response.json();
        console.log(`💾 Message saved to database: ${data.message_id}`);
      }
    } catch (error) {
      console.error('Error saving message to database:', error);
    }
  },
  [roomName, userName]
);
```

### Final Transcript Handling (Lines 165-185)
```typescript
if (isFinal) {
  // Check for duplicates
  const lastFinal = transcriptBatchRef.current.get(`${messageKey}-final`) || '';
  if (lastFinal === itemText) {
    console.log(`⏭️ Already added this final message`);
    return;
  }

  // Mark as added
  transcriptBatchRef.current.set(`${messageKey}-final`, itemText);

  // SAVE TO DATABASE
  saveMessageToDatabase(itemSpeaker, itemText);

  // Update UI
  setTranscripts((prev) => {
    // ... replace partial with final ...
  });
}
```

## Conversation Lifecycle

### 1. Connection Start
- User opens video call interface
- `conversationIdRef.current` = room name (e.g., "room-1730994600000")
- `startTimeRef.current` = connection timestamp

### 2. Message Exchange
- User/Assistant speak
- LiveKit captures transcripts
- For each FINAL transcript:
  - Frontend stores in local state (UI display)
  - **Frontend calls API to save to database**
  - Console logs: "💾 Message saved to database: {uuid}"

### 3. Conversation End
- User leaves or closes interface
- Component unmounts
- `endConversation()` is called:
  ```
  Duration = Date.now() - startTimeRef.current
  POST /api/end-conversation/{roomName}
    {
      duration_seconds: X,
      summary: "Video call with {userName}"
    }
  ```
- Database records conversation completion

## Error Handling

### Save Failures
- Non-blocking: errors logged to console
- UI continues to display transcripts
- User experience unaffected
- Console output: `❌ Failed to save message: {error}`

### Network Issues
- Errors caught and logged
- System continues functioning
- Transcripts stay in UI state

### API Downtime
- Requests timeout after default fetch timeout
- Logged as warnings
- No blocking of user interaction

## Debugging

### Enable Logging
The system uses `console.log` and `console.error` for debugging:

```javascript
// Message saved successfully
💾 Message saved to database: {message_id}

// Message send failed
Failed to save message: {error message}

// Conversation ended
✅ Conversation ended: {message_count} messages saved

// Partial transcript
📝 Partial {speaker}: {text...}

// Final transcript
✅ Final {speaker}: {text...}
```

### Monitor in Browser Console
1. Open browser DevTools (F12)
2. Go to Console tab
3. Look for "💾" emoji for successful saves
4. Look for "❌" for any failures

## Performance Considerations

### Non-Blocking Saves
- `saveMessageToDatabase()` is async
- Doesn't block transcript display
- No UI freezing during API calls

### Deduplication
- `transcriptBatchRef` tracks added transcripts
- Prevents duplicate messages in database
- Tracks partial vs final state

### Message Batching
- Individual messages saved as received
- Batch endpoint available for bulk operations
- Can be used for syncing offline messages

## Integration Checklist

- [x] Frontend initialized with conversation tracking
- [x] `handleTranscript()` calls save on final transcripts
- [x] `saveMessageToDatabase()` sends to API
- [x] `endConversation()` marks completion
- [x] Cleanup effect removes resource leaks
- [x] Error handling prevents UI breaks
- [x] Metadata included with each message

## Testing

### Manual Test Steps
1. Open video call interface
2. Speak to the avatar
3. Check browser console for "💾" messages
4. End call
5. Check database for saved messages:
   ```bash
   sqlite3 avatary/data/insightface.db
   SELECT COUNT(*) FROM messages WHERE conversation_id = 'room-{timestamp}';
   ```

### Expected Console Output
```
🔌 Initializing LiveKit connection...
📡 LiveKit URL: ...
🏠 Room: room-1730994600000
👤 User: Guest

📝 Partial user: Hello...
📝 Partial user: Hello there...
✅ Final user: Hello there, how are you?
💾 Message saved to database: 12345-uuid

📝 Partial assistant: I'm doing...
✅ Final assistant: I'm doing great! How can I help?
💾 Message saved to database: 12346-uuid

[User leaves call]
✅ Conversation ended: 2 messages saved
```

## Known Limitations

1. **Offline Saving**: Messages not saved if network unavailable during call
   - Future: Queue messages for later sync

2. **Browser Storage**: No local backup if API fails
   - Future: IndexedDB fallback

3. **Real-time Sync**: Saves are per-message
   - Future: Batch multiple messages per API call

## Future Enhancements

1. Local IndexedDB queue for offline support
2. Batch message saving (e.g., every 5 messages)
3. Transcript search and retrieval API
4. Analytics on conversation patterns
5. Export to PDF/CSV formats
6. Sentiment analysis on saved messages

## Related Files

- Frontend: [VideoCallInterface.tsx](frontend/components/VideoCallInterface.tsx)
- Backend: `/var/www/avatar/avatary/save_transcript_api.py` (in previous session)
- Database: `/var/www/avatar/avatary/avatary/data/insightface.db`
- Chat Display: [ChatPanel.tsx](frontend/components/ChatPanel.tsx)

## Support

For issues or questions:
1. Check browser console for error messages
2. Verify API endpoint is running
3. Check database connectivity
4. Review logs in `avatary/data/` directory
