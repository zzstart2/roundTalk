#!/bin/bash

# RoundTalk Development Setup Script

set -e

echo "🚀 Setting up RoundTalk development environment..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Copy environment file if it doesn't exist
if [ ! -f .env ]; then
    echo "📋 Copying .env.example to .env..."
    cp .env.example .env
    echo "⚠️  Please update .env file with your configuration before running in production!"
fi

# Start services
echo "🐳 Starting Docker services..."
docker-compose up -d

echo "⏳ Waiting for services to be ready..."
sleep 10

# Check service health
echo "🔍 Checking service status..."
docker-compose ps

echo ""
echo "✅ RoundTalk is now running!"
echo ""
echo "📍 Access points:"
echo "   Frontend: http://localhost:3000"
echo "   Backend API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "🔑 Demo credentials:"
echo "   Username: admin"
echo "   Password: password"
echo ""
echo "🛠️  Useful commands:"
echo "   Stop services:     docker-compose down"
echo "   View logs:         docker-compose logs -f"
echo "   Restart services:  docker-compose restart"
echo ""