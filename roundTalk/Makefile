.PHONY: help start stop restart logs build clean install test lint format

# Default target
help: ## Show this help message
	@echo "RoundTalk Development Commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'
	@echo ""

start: ## Start all services
	@echo "🚀 Starting RoundTalk services..."
	docker-compose up -d
	@echo "✅ Services started!"
	@echo "   Frontend: http://localhost:3000"
	@echo "   Backend: http://localhost:8000"
	@echo "   API Docs: http://localhost:8000/docs"

stop: ## Stop all services
	@echo "🛑 Stopping RoundTalk services..."
	docker-compose down
	@echo "✅ Services stopped!"

restart: ## Restart all services
	@echo "🔄 Restarting RoundTalk services..."
	docker-compose restart
	@echo "✅ Services restarted!"

logs: ## View logs from all services
	docker-compose logs -f

build: ## Build all Docker images
	@echo "🔨 Building Docker images..."
	docker-compose build
	@echo "✅ Build complete!"

clean: ## Clean up containers and images
	@echo "🧹 Cleaning up..."
	docker-compose down -v --rmi all --remove-orphans
	@echo "✅ Cleanup complete!"

install: ## Install dependencies locally
	@echo "📦 Installing backend dependencies..."
	cd backend && pip install -r requirements.txt
	@echo "📦 Installing frontend dependencies..."
	cd frontend && npm install
	@echo "✅ Dependencies installed!"

test: ## Run tests
	@echo "🧪 Running backend tests..."
	cd backend && python -m pytest
	@echo "🧪 Running frontend tests..."
	cd frontend && npm test -- --watchAll=false
	@echo "✅ Tests complete!"

lint: ## Run linters
	@echo "🔍 Running backend linting..."
	cd backend && python -m flake8 . || true
	@echo "🔍 Running frontend linting..."
	cd frontend && npm run lint || true
	@echo "✅ Linting complete!"

format: ## Format code
	@echo "✨ Formatting backend code..."
	cd backend && python -m black . || true
	@echo "✨ Formatting frontend code..."
	cd frontend && npm run format || true
	@echo "✅ Formatting complete!"

dev-backend: ## Run backend in development mode
	@echo "🔧 Starting backend development server..."
	cd backend && python main.py

dev-frontend: ## Run frontend in development mode
	@echo "🔧 Starting frontend development server..."
	cd frontend && npm start

setup: ## Initial project setup
	@echo "🚀 Setting up RoundTalk for the first time..."
	@if [ ! -f .env ]; then cp .env.example .env; echo "📋 Created .env file"; fi
	$(MAKE) build
	$(MAKE) start
	@echo "✅ Setup complete!"