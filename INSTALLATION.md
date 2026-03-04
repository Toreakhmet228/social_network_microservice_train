# Installation & Deployment Guide

## 📋 Table of Contents

1. [System Requirements](#system-requirements)
2. [Development Setup](#development-setup)
3. [Docker Setup](#docker-setup)
4. [Configuration](#configuration)
5. [Troubleshooting](#troubleshooting)
6. [Production Deployment](#production-deployment)

---

## System Requirements

### Minimum Requirements
- CPU: 2 cores
- RAM: 4GB
- Storage: 10GB
- OS: macOS, Linux, or Windows (with WSL2)

### Software Requirements
- Docker: 20.10+
- Docker Compose: 2.0+
- Git: 2.0+
- Node.js: 18+ (optional, for local frontend development)
- Python: 3.11+ (optional, for local backend development)

### Network Requirements
- Ports available: 5173, 8000, 8001, 8002, 5432
- Internet connection for downloading images
- Email service credentials (SMTP)

---

## Development Setup

### Option A: Full Docker Setup (Recommended for beginners)

#### Step 1: Clone Repository
```bash
cd /Users/salamat/Desktop/python_test
```

#### Step 2: Create Environment File
```bash
cp .env.example .env.dev
```

Edit `.env.dev` with your settings:
```env
POSTGRES_USER=salamat
POSTGRES_PASSWORD=salamat123
POSTGRES_DB=discord_db
SECRET_KEY=change-me-to-random-32-char-string
```

#### Step 3: Build and Run
```bash
# Build images
docker-compose build

# Start services
docker-compose up

# Services will be available at:
# Frontend: http://localhost:5173
# API: http://localhost:8000
# Chat: http://localhost:8001
# Video: http://localhost:8002
```

### Option B: Local Development Setup

#### Backend Setup

```bash
# Navigate to auth service
cd backend/auth-micorserivices

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Update config.py to use local PostgreSQL
# DATABASE_URL=postgresql://localhost/discord_db

# Run server
python main.py
```

#### Frontend Setup

```bash
# Navigate to frontend
cd frontend/salamat_project

# Install dependencies
npm install

# Start development server
npm run dev

# Frontend will be available at http://localhost:5173
```

#### Database Setup

```bash
# Install PostgreSQL
# macOS
brew install postgresql

# Linux (Ubuntu)
sudo apt-get install postgresql postgresql-contrib

# Start PostgreSQL
brew services start postgresql  # macOS
sudo service postgresql start   # Linux

# Create database
createdb discord_db

# Connect to database
psql -U postgres discord_db
```

---

## Docker Setup

### Understanding the Architecture

```
┌──────────────────────────────────────┐
│       Docker Compose Network         │
├──────────────────────────────────────┤
│  Frontend (Port 5173)                │
│  Auth Service (Port 8000)            │
│  Chat Service (Port 8001)            │
│  Video Service (Port 8002)           │
│  PostgreSQL Database (Port 5432)     │
└──────────────────────────────────────┘
```

### Docker Compose File Structure

The `docker-compose.yml` defines:

1. **Database Service (PostgreSQL)**
   - Image: postgres:15
   - Volume: postgres_data
   - Environment: Database credentials

2. **Auth Service**
   - Build: ./backend/auth-micorserivices
   - Depends on: Database
   - Health check: /test endpoint

3. **Chat Service**
   - Build: ./backend/chat-microservices
   - Depends on: Database

4. **Video Service**
   - Build: ./backend/video-microservices
   - Depends on: Database

5. **Frontend Service**
   - Build: ./frontend/salamat_project
   - Depends on: Auth Service

### Useful Docker Commands

```bash
# Build all services
docker-compose build

# Build specific service
docker-compose build auth-service

# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f auth-service

# Stop services
docker-compose down

# Remove volumes (WARNING: Deletes database)
docker-compose down -v

# Restart service
docker-compose restart auth-service

# Execute command in running container
docker-compose exec auth-service bash

# View resource usage
docker-compose stats
```

---

## Configuration

### Environment Variables

Create `.env.dev` in the project root:

```env
# ===== DATABASE =====
POSTGRES_USER=salamat
POSTGRES_PASSWORD=salamat123
POSTGRES_DB=discord_db
POSTGRES_PORT=5432
DATABASE_URL=postgresql://salamat:salamat123@db:5432/discord_db

# ===== AUTHENTICATION =====
SECRET_KEY=your-32-character-random-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ===== GOOGLE OAUTH =====
CLIENT_GOOGLE_ID=your-google-client-id-here.apps.googleusercontent.com
CLIENT_GOOGLE_SECRET=your-google-client-secret-here
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/callback

# ===== EMAIL SERVICE =====
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password-here
```

### Generate Secret Key

```bash
# Using Python
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Using OpenSSL
openssl rand -base64 32
```

### Configure Google OAuth

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable Google+ API
4. Create OAuth 2.0 credential (Web Application)
5. Add authorized redirect URI: `http://localhost:8000/auth/callback`
6. Copy Client ID and Secret to `.env.dev`

### Configure Email Service

#### Gmail Setup
1. Enable 2-Factor Authentication
2. Generate App Password
3. Use App Password in SMTP_PASSWORD

#### Other Providers
- Mailgun
- SendGrid
- AWS SES
- Your company SMTP server

---

## First Run Checklist

- [ ] Docker and Docker Compose installed
- [ ] .env.dev file created with configuration
- [ ] All ports (5173, 8000, 8001, 8002, 5432) available
- [ ] `docker-compose up` completed successfully
- [ ] Database migrations completed
- [ ] Frontend accessible at http://localhost:5173
- [ ] API docs accessible at http://localhost:8000/docs
- [ ] Test registration/login functionality

---

## Troubleshooting

### Port Already in Use

```bash
# Find what's using the port
lsof -i :5173

# Kill the process
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Database Connection Refused

```bash
# Ensure database container is running
docker-compose ps

# Check database logs
docker-compose logs db

# Wait for database
sleep 10 && docker-compose restart auth-service
```

### Services Starting but Unhealthy

```bash
# Check logs
docker-compose logs auth-service

# Rebuild containers
docker-compose down
docker-compose build --no-cache
docker-compose up
```

### Frontend not connecting to API

```bash
# Check API is running
curl http://localhost:8000/test

# Check CORS configuration in backend
# Ensure allow_origins="*" in app.py

# Check frontend API URL matches backend
# frontend/src/api.ts should use http://localhost:8000
```

### WebSocket Connection Issues

```bash
# Test WebSocket endpoint
curl -i -N -H "Connection: Upgrade" \
  http://localhost:8000/messages/ws/1

# Check firewall allows WebSocket
# Ensure CORS headers are correct
```

---

## Production Deployment

### Pre-Deployment Checklist

- [ ] Environment variables secured
- [ ] Database backed up
- [ ] SSL certificates ready
- [ ] Domain name configured
- [ ] Email service production credentials
- [ ] Monitoring and logging set up
- [ ] Security audit completed

### Deployment Options

#### Option 1: VPS with Docker Compose

```bash
# 1. SSH into server
ssh user@your-server.com

# 2. Clone repository
git clone <repo-url>

# 3. Configure environment
nano .env.prod

# 4. Start services
docker-compose -f docker-compose.prod.yml up -d

# 5. Setup SSL (Let's Encrypt)
certbot certonly --standalone -d your-domain.com
```

#### Option 2: Kubernetes

```bash
# 1. Create Kubernetes manifests
kubectl apply -f k8s/

# 2. Configure ingress
kubectl apply -f k8s/ingress.yml

# 3. Setup SSL
kubectl apply -f k8s/ssl.yml

# 4. Monitor
kubectl logs -f deployment/auth-service
```

#### Option 3: Cloud Platform

**AWS Elastic Container Service (ECS)**
- Container registry: ECR
- Load balancer: ALB
- Database: RDS PostgreSQL

**Google Cloud Run**
- Containerized services
- Auto-scaling
- Managed database

**DigitalOcean App Platform**
- Simple deployment
- Git-based deployments
- Built-in monitoring

### SSL/TLS Configuration

```bash
# Using Let's Encrypt
sudo certbot certonly --standalone -d yourdomain.com

# Update docker-compose.prod.yml
volumes:
  - /etc/letsencrypt:/etc/letsencrypt:ro

# Configure nginx/traefik for SSL termination
```

### Backup Strategy

```bash
# Database backup
docker-compose exec db pg_dump -U salamat discord_db > backup.sql

# Automated backup script
0 2 * * * docker-compose exec db pg_dump -U salamat discord_db > /backups/discord_$(date +\%Y\%m\%d).sql

# Restore from backup
docker-compose exec db psql -U salamat discord_db < backup.sql
```

### Monitoring Setup

```bash
# Add to docker-compose.yml
prometheus:
  image: prom/prometheus
  
grafana:
  image: grafana/grafana

# Configure alerting
email_alerts: true
slack_alerts: true
```

---

## Performance Optimization

### Database Optimization

```sql
-- Create indexes
CREATE INDEX idx_user_email ON users(email);
CREATE INDEX idx_msg_conversation ON messages(conversation_id);
CREATE INDEX idx_msg_created ON messages(created_at DESC);

-- Analyze query performance
EXPLAIN ANALYZE SELECT * FROM messages WHERE conversation_id = 1;
```

### Caching Strategy

```python
# Add Redis caching
REDIS_URL = "redis://redis:6379"

# Cache user profiles for 5 minutes
@cache.cached(timeout=300)
def get_user_profile(user_id):
    return db.query(User).get(user_id)
```

### Load Balancing

```yaml
# Using nginx
upstream discord_api {
    server auth-service-1:8000;
    server auth-service-2:8000;
    server auth-service-3:8000;
}
```

---

## Maintenance

### Regular Tasks

- [ ] Monitor disk space
- [ ] Review logs for errors
- [ ] Update dependencies monthly
- [ ] Backup database daily
- [ ] Test disaster recovery
- [ ] Review security updates

### Update Procedure

```bash
# Pull latest code
git pull origin main

# Rebuild containers
docker-compose build --no-cache

# Restart services
docker-compose up -d

# Verify services are healthy
docker-compose ps
```

---

## Support & Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Vue 3 Guide](https://vuejs.org/guide/)
- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

---

**Last Updated:** February 3, 2026
**Version:** 1.0.0
