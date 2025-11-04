# VideoAvatar Deployment Guide

This guide provides step-by-step instructions for deploying the VideoAvatar system to production.

## Prerequisites

- Node.js 18+ and npm
- Python 3.8+ and pip
- Supabase account with project created
- API keys for OpenAI, ElevenLabs, and Tavus
- Domain name for frontend deployment
- Server for backend deployment

## Backend Deployment

### Option 1: VPS/Cloud Server

1. **Prepare Server**
   ```bash
   # Update system packages
   sudo apt update && sudo apt upgrade -y
   
   # Install Python and pip
   sudo apt install python3 python3-pip
   
   # Clone repository
   git clone https://github.com/your-username/videoavatar.git
   cd videoavatar/backend
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Create environment file
   cp .env.example .env
   # Edit .env with your actual API keys
   ```

2. **Configure Process Manager**
   ```bash
   # Create a systemd service file
   sudo nano /etc/systemd/videoavatar.service
   ```
   
   Content for videoavatar.service:
   ```ini
   [Unit]
   Description=VideoAvatar Backend API
   After=network.target
   
   [Service]
   Type=simple
   User=www-data
   WorkingDirectory=/path/to/videoavatar/backend
   ExecStart=/usr/bin/python3 -m uvicorn main:app --host 0.0.0.0 --port 8000
   Restart=always
   RestartSec=10
   
   [Install]
   WantedBy=multi-user.target
   ```
   
   # Enable and start the service
   sudo systemctl daemon-reload
   sudo systemctl enable videoavatar
   sudo systemctl start videoavatar
   ```

3. **Set up Reverse Proxy (Optional)**
   ```bash
   # Install Nginx
   sudo apt install nginx
   
   # Create Nginx configuration
   sudo nano /etc/nginx/sites-available/videoavatar
   ```
   
   Content for videoavatar:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-Proto $scheme;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection "upgrade";
       }
       
       location /ws {
           proxy_pass http://127.0.0.1:8000;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection "upgrade";
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-Proto $scheme;
       }
   }
   ```
   
   # Enable the site
   sudo ln -s /etc/nginx/sites-available/videoavatar /etc/nginx/sites-enabled/
   sudo systemctl restart nginx
   ```

### Option 2: Docker Deployment

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.9-slim
   
   WORKDIR /app
   
   # Install system dependencies
   RUN apt-get update && apt-get install -y \
       gcc \
       && rm -rf /var/lib/apt/lists/*
   
   # Copy requirements and install Python dependencies
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   
   # Copy application code
   COPY . .
   
   # Expose port
   EXPOSE 8000
   
   # Run the application
   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

2. **Create docker-compose.yml**
   ```yaml
   version: '3.8'
   
   services:
     videoavatar-backend:
       build: .
       ports:
         - "8000:8000"
       environment:
         - SUPABASE_URL=${SUPABASE_URL}
         - SUPABASE_KEY=${SUPABASE_KEY}
         - OPENAI_API_KEY=${OPENAI_API_KEY}
         - ELEVENLABS_API_KEY=${ELEVENLABS_API_KEY}
         - TAVUS_API_KEY=${TAVUS_API_KEY}
         - TAVUS_REPLICA_ID=${TAVUS_REPLICA_ID}
         - TAVUS_PERSONA_ID=${TAVUS_PERSONA_ID}
         - ELEVENLABS_VOICE_ID=${ELEVENLABS_VOICE_ID}
       restart: unless-stopped
   ```

3. **Deploy with Docker Compose**
   ```bash
   # Build and start the services
   docker-compose up -d --build
   ```

## Frontend Deployment

### Option 1: Vercel (Recommended)

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Deploy to Vercel**
   ```bash
   cd frontend
   vercel --prod
   ```

3. **Configure Environment Variables**
   In Vercel dashboard, add the following environment variables:
   - `NEXT_PUBLIC_API_URL`: Your backend API URL
   - `NEXT_PUBLIC_SUPABASE_URL`: Your Supabase URL
   - `NEXT_PUBLIC_SUPABASE_ANON_KEY`: Your Supabase anonymous key

### Option 2: Netlify

1. **Install Netlify CLI**
   ```bash
   npm i -g netlify-cli
   ```

2. **Deploy to Netlify**
   ```bash
   cd frontend
   netlify deploy --prod --dir=build
   ```

3. **Configure Redirects**
   In Netlify dashboard, add redirects for API calls:
   - `/api/*` to `YOUR_BACKEND_URL/api/*`

### Option 3: AWS S3 + CloudFront

1. **Build and Upload**
   ```bash
   cd frontend
   npm run build
   
   # Install AWS CLI
   pip install awscli
   
   # Upload to S3
   aws s3 sync ./build s3://your-bucket-name --delete
   ```

2. **Configure CloudFront**
   - Create a CloudFront distribution
   - Set origin to your S3 bucket
   - Configure cache behavior
   - Set up custom domain

## Environment Variables

### Production Environment Variables

Create a `.env.production` file for production:

```env
# Database
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_production_supabase_key

# AI Services
OPENAI_API_KEY=your_production_openai_key
ELEVENLABS_API_KEY=your_production_elevenlabs_key
TAVUS_API_KEY=your_production_tavus_api_key

# Tavus Configuration
TAVUS_REPLICA_ID=your_production_replica_id
TAVUS_PERSONA_ID=your_production_persona_id
ELEVENLABS_VOICE_ID=your_production_arabic_voice_id

# Frontend
NEXT_PUBLIC_API_URL=https://api.your-domain.com
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_production_supabase_anon_key
```

## Monitoring and Logging

### Backend Monitoring

1. **Application Monitoring**
   ```bash
   # Use process manager like PM2
   npm install -g pm2
   pm2 start ecosystem.config.js
   ```

2. **Log Management**
   ```bash
   # Configure log rotation
   sudo nano /etc/logrotate.d/videoavatar
   ```

3. **Health Checks**
   ```bash
   # Add health check endpoint
   # Monitor with tools like Prometheus + Grafana
   ```

### Frontend Monitoring

1. **Performance Monitoring**
   - Use Vercel Analytics
   - Set up Sentry for error tracking
   - Implement Core Web Vitals

2. **Error Tracking**
   - Configure error boundaries
   - Use error reporting services

## Security Considerations

1. **API Security**
   - Use HTTPS in production
   - Implement rate limiting
   - Validate all inputs
   - Use CORS properly
   - Keep API keys secure

2. **Database Security**
   - Enable RLS policies
   - Use connection pooling
   - Regularly update dependencies
   - Implement proper authentication

3. **Frontend Security**
   - Validate all user inputs
   - Sanitize all data
   - Use HTTPS for all API calls
   - Implement proper authentication

## Troubleshooting

### Common Issues

1. **WebSocket Connection Issues**
   - Check firewall settings
   - Verify SSL certificates
   - Check proxy configuration

2. **Database Connection Issues**
   - Verify connection string
   - Check network connectivity
   - Check Supabase status

3. **API Rate Limiting**
   - Check API key quotas
   - Implement proper error handling
   - Use exponential backoff for retries

## Scaling Considerations

1. **Horizontal Scaling**
   - Load balance with multiple backend instances
   - Use database read replicas
   - Implement caching with Redis

2. **Vertical Scaling**
   - Optimize database queries
   - Use CDN for static assets
   - Implement proper caching strategies

## Backup Strategy

1. **Database Backups**
   - Daily automated backups
   - Point-in-time recovery
   - Cross-region replication

2. **Application Backups**
   - Version control with Git
   - Container image backups
   - Configuration backups

## Maintenance

1. **Regular Updates**
   - Update dependencies regularly
   - Apply security patches
   - Monitor for vulnerabilities

2. **Performance Optimization**
   - Regular performance audits
   - Database query optimization
   - Code profiling and optimization

