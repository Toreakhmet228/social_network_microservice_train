# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Docker and Docker Compose installed
- Git
- 4GB+ RAM available

### Option 1: Automated Setup (Recommended)

```bash
# Make the script executable
chmod +x setup.sh

# Run the setup script
./setup.sh

# The script will:
# 1. Check Docker installation
# 2. Create .env.dev file
# 3. Build Docker images
# 4. Start all services
```

### Option 2: Manual Setup

#### Step 1: Environment Configuration

```bash
# Copy environment template
cp .env.dev .env.dev

# Edit with your configuration
nano .env.dev
```

Update these key values:
- `SECRET_KEY` - Change to a secure random string
- `CLIENT_GOOGLE_ID` & `CLIENT_GOOGLE_SECRET` - Add your Google OAuth credentials
- `SMTP_*` - Add your email service credentials

#### Step 2: Start Services

```bash
# Build and start all services
docker-compose up --build

# Or run in background
docker-compose up -d --build
```

#### Step 3: Verify Services

```bash
# Check all services are running
docker-compose ps

# Test API
curl http://localhost:8000/test

# View logs if needed
docker-compose logs -f
```

---

## 🌐 Access the Application

Open your browser and navigate to:

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://localhost:5173 | Discord Clone UI |
| API Docs | http://localhost:8000/docs | Interactive API documentation |
| API | http://localhost:8000 | REST API endpoints |
| Chat Service | http://localhost:8001 | Chat microservice |
| Video Service | http://localhost:8002 | Video calling service |

---

## 📝 First Steps

### 1. Create an Account

1. Open http://localhost:5173
2. Click "Sign up"
3. Enter your email and password
4. Check your email for confirmation code
5. Login with your credentials

### 2. Add Friends

1. Go to "Friends" tab
2. Search for other users
3. Click "Add Friend"
4. Accept/reject friend requests

### 3. Send Messages

1. Select a friend from your friends list
2. Click "Message"
3. Type and send messages
4. Enjoy real-time chat!

### 4. Start Video Call

1. From friends list, click "Video Call" button
2. Grant camera/microphone permissions
3. Call will be established via WebRTC

---

## 🛠️ Useful Commands

### Docker Compose Operations

```bash
# View running services
docker-compose ps

# View service logs
docker-compose logs -f auth-service

# Stop all services
docker-compose down

# Stop and remove volumes
docker-compose down -v

# Rebuild a specific service
docker-compose build auth-service

# Restart a service
docker-compose restart chat-service
```

### Database Operations

```bash
# Connect to PostgreSQL
docker-compose exec db psql -U salamat -d discord_db

# Common queries
SELECT * FROM users;
SELECT * FROM messages;
SELECT * FROM conversations;
SELECT * FROM friend_requests;

# Check table structure
\dt              # List all tables
\d users         # Describe users table
```

### Frontend Development

```bash
# If developing locally
cd frontend/salamat_project

# Install dependencies
npm install

# Development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### Backend Development

```bash
# Auth service
cd backend/auth-micorserivices

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run development server
python main.py
```

---

## 🔐 Security Setup

### Important Configuration Steps

1. **Change Secret Key**
   ```env
   SECRET_KEY=generate-a-32-char-random-string-here
   ```

2. **Configure Google OAuth**
   - Go to https://console.cloud.google.com
   - Create OAuth 2.0 credentials
   - Add redirect URI: `http://localhost:8000/auth/callback`
   - Copy Client ID and Secret to .env.dev

3. **Setup Email Service**
   - For Gmail: Generate an App Password
   - For other services: Get SMTP credentials
   - Add to .env.dev

4. **Change Database Password**
   ```env
   POSTGRES_PASSWORD=choose-a-strong-password
   ```

---

## ❓ Troubleshooting

### Port Already in Use

```bash
# Find process using port 5173
lsof -i :5173

# Kill the process
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Database Connection Error

```bash
# Wait for database to be ready
sleep 15
docker-compose restart auth-service

# Or check database logs
docker-compose logs db
```

### Services Won't Start

```bash
# Clean up and rebuild
docker-compose down -v
docker-compose up --build

# Check for errors
docker-compose logs
```

### WebSocket Connection Issues

```bash
# Check if service is accessible
curl -i http://localhost:8000/test

# View service logs
docker-compose logs chat-service
```

---

## 📚 Documentation

- [Full README](./README.md) - Complete project documentation
- [Backend API](./BACKEND_API.md) - API endpoints and documentation
- [Frontend Improvements](./FRONTEND_IMPROVEMENTS.md) - UI/UX features
- [Docker Setup](./docker-compose.yml) - Container configuration

---

## 🎓 Learning Resources

### FastAPI
- [FastAPI Official Documentation](https://fastapi.tiangolo.com/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)

### Vue 3
- [Vue 3 Official Guide](https://vuejs.org/guide/introduction.html)
- [Composition API Documentation](https://vuejs.org/api/composition-api-setup.html)

### WebSockets
- [WebSocket Protocol](https://tools.ietf.org/html/rfc6455)
- [FastAPI WebSockets](https://fastapi.tiangolo.com/advanced/websockets/)

### Docker
- [Docker Getting Started](https://docs.docker.com/get-started/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)

---

## 🤝 Need Help?

### Common Issues

**Q: I'm getting "Connection refused" errors**
A: Make sure all services are running: `docker-compose ps`

**Q: The frontend won't load**
A: Check if the frontend service is running and accessible on port 5173

**Q: I can't login**
A: Verify database is running and migrations completed. Check logs: `docker-compose logs auth-service`

**Q: Video calls aren't working**
A: Ensure WebSocket connection is stable and both users are authenticated

### Getting Help

1. Check the logs: `docker-compose logs -f`
2. Review documentation in this repository
3. Check FastAPI/Vue 3 official documentation
4. Open an issue on the repository

---

## ✨ Next Steps

1. **Read the Full Documentation** - Check [README.md](./README.md)
2. **Explore the Code** - Understand the architecture
3. **Add Features** - Customize for your needs
4. **Deploy** - Get it running on production
5. **Scale** - Set up Kubernetes or cloud hosting

---

**Happy coding! 🚀**

Last Updated: February 3, 2026
