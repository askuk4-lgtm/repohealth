#!/bin/bash

# RepoScope Setup Script

set -e

echo "🚀 RepoScope Setup"
echo "=================="

# Check prerequisites
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose not found. Please install Docker Compose."
    exit 1
fi

# Create .env file
if [ ! -f .env.local ]; then
    echo "📝 Creating .env.local from template..."
    cp .env.example .env.local
    echo "⚠️  Please edit .env.local with your credentials"
fi

# Create necessary directories
mkdir -p logs

# Start services
echo "🐳 Starting Docker containers..."
docker-compose up -d

# Wait for services
echo "⏳ Waiting for services to be ready..."
sleep 10

# Run migrations
echo "📊 Setting up database..."
docker-compose exec -T backend python -c "from app.database import init_db; import asyncio; asyncio.run(init_db())"

echo ""
echo "✅ RepoScope is ready!"
echo ""
echo "📍 Access the application:"
echo "   Frontend:  http://localhost:3000"
echo "   Backend:   http://localhost:8000"
echo "   API Docs:  http://localhost:8000/docs"
echo ""
echo "🛑 To stop services, run: docker-compose down"
