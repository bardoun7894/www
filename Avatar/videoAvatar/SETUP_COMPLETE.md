# VideoAvatar System Setup Guide

## Current Status
✅ **Database connection is working** - We can successfully connect to your Supabase instance
✅ **Existing tables are detected** - We can see your call center tables (conversations, clients, etc.)
❌ **VideoAvatar tables are missing** - The users, messages, and other VideoAvatar-specific tables don't exist

## What We've Accomplished
1. **Created adapted Supabase agent** - Modified to work with your existing database schema
2. **Updated orchestrator** - To use the adapted agent instead of the original one
3. **Created SQL script** - To add missing VideoAvatar tables to your existing database
4. **Created test scripts** - To verify database connection and application functionality

## Next Steps to Complete Setup

### 1. Create Missing VideoAvatar Tables
Run this command in your Supabase dashboard SQL Editor:

```sql
-- Copy and paste the contents of add_videoavatar_tables.sql
-- This will create all missing tables: users, messages, avatar_generations, token_usage, errors, system_metrics, knowledge_base, feedback
```

### 2. Test the Application
After creating the tables, run:

```bash
cd /var/www/Avatar/videoAvatar/backend
python3 test_app.py
```

This should show:
- ✓ Database connection successful
- ✓ All VideoAvatar tables exist

### 3. Start the Application
Once tables are created, start both backend and frontend:

```bash
# Backend (terminal 1)
cd /var/www/Avatar/videoAvatar/backend
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000

# Frontend (terminal 2)
cd /var/www/Avatar/videoAvatar/frontend
npm run dev
```

### 4. Access the Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Troubleshooting

If you encounter issues:

1. **API Key Errors (401/403)**:
   - Check if you're using the correct key from your Supabase dashboard
   - Ensure the key has the right permissions (read, insert, etc.)
   - Try generating a new key if needed

2. **Table Not Found (PGRST205)**:
   - This means the table doesn't exist in the schema cache
   - Run the SQL script to create missing tables
   - Wait a few minutes for the schema cache to refresh

3. **Connection Issues**:
   - Check network connectivity
   - Verify Supabase project URL is correct
   - Check if your Supabase project is active

## System Architecture

The VideoAvatar system is now adapted to work with your existing call center database:

```
User → Frontend → FastAPI → Supabase (Get Context)
FastAPI → LLM Agent → FastAPI (Generate Response)
FastAPI → ElevenLabs Agent → FastAPI (TTS)
FastAPI → Tavus Agent → FastAPI (Generate Video)
FastAPI → Supabase (Store Data)
FastAPI → Frontend (Deliver Response)
```

## Key Features

- **Arabic-speaking avatar** with real-time video generation
- **Call center integration** - Works with your existing database structure
- **Token tracking** - Monitor usage across all AI services
- **Error monitoring** - Track and visualize system issues
- **Real-time dashboard** - WebSocket updates for live monitoring
- **Responsive design** - Works on desktop and mobile devices

