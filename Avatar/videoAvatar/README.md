# VideoAvatar - Arabic Avatar Video Call System

A modern Arabic avatar video call system with real-time interaction, built with Next.js, FastAPI, Tavus, ElevenLabs, and Supabase.

## Features

- **Real-time Video Calls**: Interactive conversations with Arabic-speaking avatar
- **Dashboard**: Monitor system performance, token usage, and agent status
- **Agent Workflow**: Complete sequence from user input to avatar response
- **Token Tracking**: Monitor usage across all AI services
- **Error Monitoring**: Track and visualize system issues
- **Responsive Design**: Works on desktop and mobile devices

## Architecture

The system follows this sequence:

```
User → Frontend → FastAPI → Supabase (Get Context)
FastAPI → LLM Agent → FastAPI (Generate Response)
FastAPI → ElevenLabs Agent → FastAPI (TTS)
FastAPI → Tavus Agent → FastAPI (Generate Video)
FastAPI → Supabase (Store Data)
FastAPI → Frontend (Deliver Response)
```

## Technology Stack

### Frontend
- **Next.js 14.0.3** with TypeScript
- **TailwindCSS** for styling with blue theme
- **shadcn/ui** components for UI
- **Recharts** for data visualization
- **LiveKit** for WebRTC communication
- **React Query** for state management

### Backend
- **FastAPI 0.104.1** with Python
- **Pydantic** for data validation
- **Supabase** for database
- **OpenAI** for LLM
- **ElevenLabs** for Arabic TTS
- **Tavus** for avatar generation
- **WebSockets** for real-time updates

## Quick Start

### Prerequisites

- Node.js 18+ and npm
- Python 3.8+ and pip
- API keys for OpenAI, ElevenLabs, Tavus, and Supabase
- Docker and Docker Compose (for containerized setup)

### Option 1: Docker Setup (Recommended)

1. Clone repository
```bash
git clone https://github.com/your-username/videoavatar.git
cd videoavatar
```

2. Set up environment variables
```bash
# Run the interactive setup script
python backend/create_env.py
```

3. Run with Docker
```bash
# Run the Docker setup script
./docker-setup.sh
```

4. Access the application
- Frontend: http://localhost:3000
- Backend API: http://localhost:9080
- API Documentation: http://localhost:9080/docs

### Option 2: One-Command Native Setup

1. Clone repository
```bash
git clone https://github.com/your-username/videoavatar.git
cd videoavatar
```

2. Set up environment variables
```bash
# Run the interactive setup script
python backend/create_env.py
```

3. Run application
```bash
# This script will set up everything and start both services
./run_app.sh
```

4. Access the application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Option 3: Manual Setup (Advanced)

If you prefer to set up manually:

1. Set up backend
```bash
cd backend
pip install -r requirements.txt
cp env.example .env
# Edit .env with your API keys
```

2. Set up database
```bash
# Create a new Supabase project
# Run SQL script from docs/database_schema.sql
```

3. Set up frontend
```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with your API URL
```

4. Run development servers
```bash
# Backend (terminal 1)
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000

# Frontend (terminal 2)
cd frontend
npm run dev
```

## Project Structure

```
videoAvatar/
├── frontend/                 # Next.js application
│   ├── components/
│   │   ├── ui/          # shadcn/ui components
│   │   ├── charts/       # Chart components
│   │   ├── dashboard/    # Dashboard components
│   │   └── video-call/   # Video call components
│   ├── pages/               # Next.js pages
│   ├── hooks/               # Custom React hooks
│   ├── lib/                 # Utility functions
│   └── styles/             # Global styles
├── backend/                  # FastAPI application
│   ├── agents/              # Agent classes
│   ├── api/                 # API endpoints
│   ├── models/              # Pydantic models
│   ├── services/            # Business logic
│   └── main.py             # FastAPI app
└── docs/                    # Documentation
    ├── database_schema.sql   # Database schema
    └── database_README.md   # Database documentation
```

## API Documentation

### Dashboard Endpoints

- `GET /api/dashboard/workflow/status` - Get workflow status and metrics
- `GET /api/dashboard/tokens/usage` - Get token usage statistics
- `GET /api/dashboard/issues/errors` - Get system issues and error rates
- `GET /api/dashboard/agents/status` - Get status of all agents
- `GET /api/dashboard/conversations/analytics` - Get conversation analytics

### Conversation Endpoints

- `POST /api/conversation/create` - Create a new conversation
- `DELETE /api/conversation/{id}` - End a conversation
- `GET /api/conversation/{id}/status` - Get conversation status
- `GET /api/conversation/{id}/messages` - Get conversation messages

### Message Endpoints

- `POST /api/message/send` - Process user message and generate avatar response
- `GET /api/message/{conversation_id}/history` - Get message history

### WebSocket Endpoints

- `WS /ws/dashboard` - Real-time dashboard updates

## Database Schema

### Tables

- `users` - User profiles and preferences
- `conversations` - Session metadata
- `messages` - User and avatar messages
- `avatar_generations` - Avatar video generation records
- `token_usage` - Token usage tracking
- `errors` - System error tracking
- `system_metrics` - Performance metrics
- `knowledge_base` - Content for contextual responses
- `feedback` - User feedback for quality improvement

For detailed database documentation, see [docs/database_README.md](docs/database_README.md).

## Development Workflow

1. **Start the backend** with `python -m uvicorn main:app --reload`
2. **Start the frontend** with `npm run dev`
3. **Access the dashboard** at `http://localhost:3000/dashboard`
4. **Start a video call** from the dashboard
5. **Monitor token usage** and system health in real-time

## Deployment

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm run build
# Deploy the .next folder to your hosting service
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.