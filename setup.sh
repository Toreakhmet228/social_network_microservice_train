#!/bin/bash

# Discord Clone - Full Setup Script
# This script sets up the entire project with Docker

set -e

echo "🚀 Discord Clone - Complete Setup"
echo "=================================="

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker and Docker Compose are installed"

# Navigate to project root
cd "$(dirname "$0")" || exit

# Create .env.dev if it doesn't exist
if [ ! -f .env.dev ]; then
    echo "📝 Creating .env.dev file..."
    cat > .env.dev << 'EOF'
# Database
POSTGRES_USER=salamat
POSTGRES_PASSWORD=salamat123
POSTGRES_DB=discord_db
POSTGRES_PORT=5432

# Auth Service
SECRET_KEY=your_super_secret_key_change_in_production_min_32_chars
DATABASE_URL=postgresql://salamat:salamat123@db:5432/discord_db
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Google OAuth
CLIENT_GOOGLE_ID=your_google_client_id
CLIENT_GOOGLE_SECRET=your_google_client_secret
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/callback

# Email SMTP
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
EOF
    echo "✅ .env.dev created. Please update with your configuration."
fi

# Build images
echo "🏗️  Building Docker images..."
docker-compose build

# Start services
echo "🚀 Starting services..."
docker-compose up -d

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

# Show service status
echo ""
echo "✅ Services started successfully!"
echo ""
echo "📍 Service URLs:"
echo "   Frontend:        http://localhost:5173"
echo "   Auth API:        http://localhost:8000"
echo "   Chat Service:    http://localhost:8001"
echo "   Video Service:   http://localhost:8002"
echo "   API Docs:        http://localhost:8000/docs"
echo "   Health Check:    http://localhost:8000/test"
echo ""
echo "📊 View logs:"
echo "   docker-compose logs -f"
echo ""
echo "🛑 To stop services:"
echo "   docker-compose down"
echo ""
echo "Happy coding! 🎉"
