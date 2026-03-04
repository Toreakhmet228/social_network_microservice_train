#!/bin/bash

# Test Script - Verify all services are working

echo "🧪 Testing Discord Clone Services"
echo "=================================="

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Test functions
test_endpoint() {
    local url=$1
    local name=$2
    
    echo -n "Testing $name... "
    
    if curl -s -o /dev/null -w "%{http_code}" "$url" | grep -q "200"; then
        echo -e "${GREEN}✓ OK${NC}"
        return 0
    else
        echo -e "${RED}✗ FAILED${NC}"
        return 1
    fi
}

# Check if services are running
echo "Checking if services are running..."
echo ""

# Test API endpoints
test_endpoint "http://localhost:8000/test" "Auth Service (8000)"
test_endpoint "http://localhost:8001/health" "Chat Service (8001)"
test_endpoint "http://localhost:8002/health" "Video Service (8002)"

echo ""
echo "📊 Detailed Service Status"
echo "------------------------"

# Docker Compose status
echo ""
echo "Docker Compose Services:"
docker-compose ps

echo ""
echo "📝 API Documentation"
echo "-------------------"
echo "Visit http://localhost:8000/docs for interactive API documentation"

echo ""
echo "✅ Test Complete!"
