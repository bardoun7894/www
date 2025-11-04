# VideoAvatar Setup Guide

This guide will help you set up the VideoAvatar Arabic Avatar Video Call System from scratch.

## Prerequisites

- Node.js 18+ and npm
- Python 3.8+ and pip
- API keys for OpenAI, ElevenLabs, Tavus, and Supabase
- Git

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/videoavatar.git
cd videoavatar
```

## 2. Backend Setup

### 2.1 Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2.2 Configure Environment Variables

Create a `.env` file in the backend directory:

```env
# Database
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key

# AI Services
OPENAI_API_KEY=your_openai_api_key
ELEVENLABS_API_KEY=your_elevenlabs_api_key
TAVUS_API_KEY=your_tavus_api_key

# Tavus Configuration
TAVUS_REPLICA_ID=your_replica_id
TAVUS_PERSONA_ID=your_persona_id
ELEVENLABS_VOICE_ID=your_arabic_voice_id

# JWT Configuration
SECRET_KEY=your_secret_key_for_jwt
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 2.3 Database Setup

1. Create a new Supabase project
2. Go to the SQL Editor in the Supabase dashboard
3. Copy and paste the contents of `docs/database_schema.sql`
4. Run the SQL script to create all tables and policies

### 2.4 Run the Backend

```bash
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

## 3. Frontend Setup

### 3.1 Install Dependencies

```bash
cd frontend
npm install
```

### 3.2 Configure Environment Variables

Create a `.env.local` file in the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

### 3.3 Run the Frontend

```bash
cd frontend
npm run dev
```

## 4. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## 5. System Architecture

The VideoAvatar system follows this sequence:

```
User → Frontend → FastAPI → Supabase (Get Context)
FastAPI → LLM Agent → FastAPI (Generate Response)
FastAPI → ElevenLabs Agent → FastAPI (TTS)
FastAPI → Tavus Agent → FastAPI (Generate Video)
FastAPI → Supabase (Store Data)
FastAPI → Frontend (Deliver Response)
```

## 6. Key Features

- **Real-time Video Calls**: Interactive conversations with Arabic-speaking avatar
- **Dashboard**: Monitor system performance, token usage, and agent status
- **Agent Workflow**: Complete sequence from user input to avatar response
- **Token Tracking**: Monitor usage across all AI services
- **Error Monitoring**: Track and visualize system issues
- **Responsive Design**: Works on desktop and mobile devices

## 7. Troubleshooting

### Common Issues

1. **Backend won't start**
   - Check if all dependencies are installed
   - Verify environment variables are set correctly
   - Check if port 8000 is available

2. **Frontend can't connect to backend**
   - Verify NEXT_PUBLIC_API_URL in .env.local
   - Check if backend is running on the correct port
   - Check CORS settings in main.py

3. **Database connection errors**
   - Verify Supabase URL and key in .env
   - Check if database schema is properly set up
   - Verify RLS policies are correctly configured

4. **API service errors**
   - Check if API keys are valid and have sufficient credits
   - Verify service endpoints are correct
   - Check error logs in the dashboard

### Debug Mode

To enable debug mode, set the following environment variables:

```env
DEBUG=true
LOG_LEVEL=debug
```

## 8. Production Deployment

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

### Environment Variables for Production

Make sure to update all environment variables for production:

- Use production Supabase URL and key
- Use production API keys for all services
- Update frontend URLs to point to production backend

## 9. Monitoring and Maintenance

- Monitor token usage through the dashboard
- Check error rates regularly
- Update knowledge base content as needed
- Backup database regularly
- Update API keys when they expire

## 10. Support

For support:

1. Check the troubleshooting section above
2. Review error logs in the dashboard
3. Check API service status pages
4. Create an issue in the GitHub repository

## 11. Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 12. License

This project is licensed under the MIT License.


