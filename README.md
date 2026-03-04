# Discord Clone - Full Stack Project

A complete Discord analogue built with FastAPI microservices and Vue 3, featuring real-time messaging, video calls, and user management.

## Project Structure

```
.
├── backend/
│   ├── auth-micorserivices/    # Authentication & User Management
│   ├── chat-microservices/     # Real-time messaging
│   ├── video-microservices/    # Video calling service
│
├── frontend/
│   └── salamat_project/        # Vue 3 + TypeScript Frontend
│
├── k8s/                        # Kubernetes configuration
├── docker-compose.yml          # Docker orchestration
└── .env.dev                    # Environment variables
```

## Features

✅ **User Authentication**
- Email/Password registration and login
- Email verification with confirmation code
- Google OAuth 2.0 integration
- JWT token-based authentication

✅ **User Management**
- User profiles with avatars
- Friend system with friend requests
- User search functionality
- Online status tracking

✅ **Messaging**
- Direct messaging with real-time WebSockets
- Conversation history
- Message timestamps

✅ **Video Calling**
- WebRTC-based video calls
- Call history
- Call duration tracking

✅ **Frontend**
- Responsive Vue 3 UI
- Real-time updates
- Modern design with Tailwind CSS

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database
- **PostgreSQL** - Primary database
- **WebSockets** - Real-time communication
- **Authlib** - OAuth 2.0 implementation
- **JWT** - Token-based authentication

### Frontend
- **Vue 3** - Progressive JavaScript framework
- **TypeScript** - Type-safe development
- **Vite** - Fast build tool
- **Axios/Fetch** - API communication

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Service orchestration
- **Kubernetes** - Container orchestration (optional)

## Setup & Installation

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local frontend development)
- Python 3.11+ (for local backend development)

### Quick Start with Docker

1. **Clone the repository**
```bash
cd /Users/salamat/Desktop/python_test
```

2. **Configure environment variables**
```bash
# Edit .env.dev with your settings
nano .env.dev
```

3. **Build and run with Docker Compose**
```bash
docker-compose up --build
```

4. **Access the application**
- Frontend: http://localhost:5173
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/test

### Local Development Setup

#### Backend Setup

```bash
cd backend/auth-micorserivices

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python main.py
```

#### Frontend Setup

```bash
cd frontend/salamat_project

# Install dependencies
npm install

# Run development server
npm run dev
```

## API Documentation

### Authentication Endpoints

**Register**
```http
POST /auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Login**
```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=john@example.com&password=securepassword123
```

**Confirm Code**
```http
POST /auth/confirm-code
Content-Type: application/json

{
  "email": "john@example.com",
  "code": "123456",
  "password": "securepassword123"
}
```

### Profile Endpoints

**Get Profile**
```http
GET /profile/
Authorization: Bearer {token}
```

**Search Users**
```http
GET /profile/search?q=john
Authorization: Bearer {token}
```

**Add Friend**
```http
POST /profile/add-friend/{friend_id}
Authorization: Bearer {token}
```

**Send Friend Request**
```http
POST /profile/friend-request/{user_id}
Authorization: Bearer {token}
```

**Get Friend Requests**
```http
GET /profile/friend-requests
Authorization: Bearer {token}
```

### Messages Endpoints

**Get Conversations**
```http
GET /messages/conversations
Authorization: Bearer {token}
```

**Get Conversation Messages**
```http
GET /messages/conversation/{conversation_id}
Authorization: Bearer {token}
```

**Send Message**
```http
POST /messages/send/{conversation_id}
Content-Type: application/json
Authorization: Bearer {token}

{
  "content": "Hello! How are you?"
}
```

### WebSocket Endpoints

**Video Call Signaling**
```
ws://localhost:8000/messages/ws/{friend_id}
```

## Environment Variables

```env
# Database
POSTGRES_USER=salamat
POSTGRES_PASSWORD=salamat123
POSTGRES_DB=discord_db
POSTGRES_PORT=5432

# Auth
SECRET_KEY=your_super_secret_key_change_in_production
DATABASE_URL=postgresql://user:password@db:5432/discord_db

# Google OAuth
CLIENT_GOOGLE_ID=your_google_client_id
CLIENT_GOOGLE_SECRET=your_google_client_secret
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/callback

# Email
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
```

## Database Schema

### Users Table
- `id` (INT, PK)
- `email` (VARCHAR, UNIQUE)
- `name` (VARCHAR)
- `hashed_password` (VARCHAR)
- `image` (VARCHAR)
- `active` (BOOLEAN)
- `created_at` (DATETIME)

### Conversations Table
- `id` (INT, PK)
- `user1_id` (INT, FK)
- `user2_id` (INT, FK)
- `created_at` (DATETIME)
- `updated_at` (DATETIME)

### Messages Table
- `id` (INT, PK)
- `conversation_id` (INT, FK)
- `sender_id` (INT, FK)
- `content` (VARCHAR)
- `created_at` (DATETIME)

### Friend Requests Table
- `id` (INT, PK)
- `from_user_id` (INT, FK)
- `to_user_id` (INT, FK)
- `status` (VARCHAR) - pending/accepted/rejected
- `created_at` (DATETIME)

## Frontend Components

- **Login.vue** - Authentication page with email/Google login
- **Home.vue** - Main dashboard with navigation
- **Friends.vue** - Friends list and search
- **Messages.vue** - Real-time messaging
- **Profile.vue** - User profile management
- **Settings.vue** - Application settings
- **VideoCall.vue** - Video calling interface
- **Post.vue** - Post/feed creation
- **UserSearch.vue** - User discovery

## Deployment

### Docker Compose Deployment
```bash
docker-compose up -d
```

### Kubernetes Deployment
```bash
kubectl apply -f k8s/
```

## Testing

### Test Authentication
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=password123"
```

### Test API
```bash
curl http://localhost:8000/test
```

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Verify DATABASE_URL in .env.dev
- Check database credentials

### WebSocket Issues
- Ensure WebSocket server is running
- Check firewall settings
- Verify browser WebSocket support

### Frontend Build Issues
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Submit a pull request

## License

MIT License - feel free to use for personal and commercial projects

## Support

For issues and questions, please open an issue on the repository or contact the development team.

---

**Last Updated:** February 3, 2026
**Version:** 1.0.0
