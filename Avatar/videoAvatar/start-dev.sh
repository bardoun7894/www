#!/bin/bash

# VideoAvatar Development Startup Script
# This script starts both the frontend and backend in development mode

echo "Starting VideoAvatar development environment..."

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to kill processes on specific ports
kill_port() {
    local port=$1
    if lsof -Pi ":$port" -sTCP:LISTEN -t >/dev/null; then
        echo "Killing processes on port $port..."
        lsof -ti ":$port" | xargs kill -9
    fi
}

# Kill any existing processes on ports 3000 and 8000
kill_port 3000
kill_port 8000

# Start backend in background
echo "Starting backend..."
cd backend
nohup python -m uvicorn main:app --host 0.0.0.0 --port 8000 > backend.log 2>&1 &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Start frontend in background
echo "Starting frontend..."
cd frontend
nohup npm run dev > frontend.log 2>&1 &
FRONTEND_PID=$!

# Function to cleanup on exit
cleanup() {
    echo "Cleaning up..."
    
    # Kill the background processes
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID
    fi
    
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID
    fi
    
    echo "Development servers stopped."
    exit 0
}

# Set up trap to catch Ctrl+C
trap cleanup EXIT INT TERM

echo "Development servers started!"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo "Press Ctrl+C to stop both servers"

# Wait for processes to finish
wait

