#!/bin/bash

# VideoAvatar Docker Setup Script
# This script helps configure and run the application with Docker

echo "🐳 VideoAvatar Docker Setup"
echo "=========================="

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "Visit: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    echo "Visit: https://docs.docker.com/compose/install/"
    exit 1
fi

# Check if .env file exists in backend
if [ ! -f "backend/.env" ]; then
    if [ -f ".docker.env" ]; then
        echo "📝 Copying Docker environment template..."
        cp .docker.env backend/.env
        echo "✅ Copied .docker.env to backend/.env"
        echo "⚠️  Please edit backend/.env with your actual API keys before continuing."
        echo "Press Enter to continue or Ctrl+C to exit..."
        read
    elif [ -f "backend/env.example" ]; then
        echo "📝 Copying environment template from env.example..."
        cp backend/env.example backend/.env
        echo "✅ Copied backend/env.example to backend/.env"
        echo "⚠️  Please edit backend/.env with your actual API keys before continuing."
        echo "Press Enter to continue or Ctrl+C to exit..."
        read
    else
        echo "❌ No environment template found. Please create backend/.env manually."
        exit 1
    fi
fi

# Create frontend .env.local if it doesn't exist
if [ ! -f "frontend/.env.local" ]; then
    echo "📝 Creating frontend .env.local file..."
    cat > frontend/.env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:9080
NEXT_PUBLIC_SUPABASE_URL=$(grep SUPABASE_URL backend/.env | cut -d '=' -f2)
NEXT_PUBLIC_SUPABASE_ANON_KEY=$(grep SUPABASE_KEY backend/.env | cut -d '=' -f2)
EOF
    echo "✅ Created frontend/.env.local"
fi

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p /tmp/videoavatar
mkdir -p ssl

# Create nginx configuration for production
if [ ! -f "nginx.conf" ]; then
    echo "📝 Creating nginx configuration..."
    cat > nginx.conf << EOF
events {
    worker_connections 1024;
}

http {
    upstream backend {
        server videoavatar-backend:8000;
    }

    upstream frontend {
        server videoavatar-frontend:3000;
    }

    server {
        listen 80;
        server_name localhost;

        location /api/ {
            proxy_pass http://backend;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
        }

        location / {
            proxy_pass http://frontend;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
        }
    }

    server {
        listen 443 ssl;
        server_name localhost;

        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;

        location /api/ {
            proxy_pass http://backend;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
        }

        location / {
            proxy_pass http://frontend;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
        }
    }
}
EOF
    echo "✅ Created nginx.conf"
fi

# Ask user which mode to run
echo ""
echo "🚀 Choose run mode:"
echo "1) Development (without nginx)"
echo "2) Production (with nginx reverse proxy)"
echo "3) Quick start (development mode by default)"
read -p "Enter choice (1, 2, or 3, default=3): " choice

# Set default to development mode if no input
if [ -z "$choice" ]; then
    choice="3"
fi

case $choice in
    1)
        echo "🔧 Starting in development mode..."
        docker-compose up --build
        ;;
    2)
        echo "🏭 Starting in production mode..."
        docker-compose --profile production up --build
        ;;
    3)
        echo "🚀 Quick starting in development mode..."
        docker-compose up --build -d
        ;;
    *)
        echo "❌ Invalid choice. Exiting."
        exit 1
        ;;
esac

echo ""
echo "✅ Application started!"
echo "📊 Backend: http://localhost:9080"
echo "🖥️  Frontend: http://localhost:3000"
if [ "$choice" = "2" ]; then
    echo "🌐 Production: http://localhost (port 80) or https://localhost (port 443)"
fi
echo ""
echo "To stop the application, run: docker-compose down"
