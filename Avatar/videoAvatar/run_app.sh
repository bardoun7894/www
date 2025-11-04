#!/bin/bash

# VideoAvatar Application Runner
# This script sets up the environment and runs the application

echo "🚀 Starting VideoAvatar Application"
echo "=================================="

# Check if .env file exists
if [ ! -f "backend/.env" ]; then
    echo "❌ .env file not found in backend directory."
    echo "Please run 'python backend/create_env.py' to create it first."
    exit 1
fi

# Check if frontend dependencies are installed
if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
fi

# Check if backend dependencies are installed
if [ ! -d "backend/venv" ]; then
    echo "🐍 Setting up backend virtual environment..."
    cd backend
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    cd ..
fi

# Start both backend and frontend
echo "🔧 Starting backend and frontend..."

# Function to cleanup background processes
cleanup() {
    echo "🛑 Stopping all processes..."
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
    exit
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Start backend
cd backend
source venv/bin/activate
python main.py &
BACKEND_PID=$!
cd ..

# Start frontend
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo "✅ Application started!"
echo "📊 Backend: http://localhost:8000"
echo "🖥️  Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both services"

# Wait for processes
wait $BACKEND_PID $FRONTEND_PID
