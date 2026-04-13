# RoundTalk

A modern real-time chat application built with FastAPI (Python) backend and React frontend.

## 🚀 Features

- **Real-time messaging** - WebSocket support for instant communication
- **Room-based chat** - Create and join multiple chat rooms
- **User authentication** - JWT-based secure authentication
- **Modern UI** - Clean, responsive Material-UI design
- **RESTful API** - Well-documented FastAPI backend
- **Docker support** - Easy deployment with Docker Compose

## 🛠 Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **PostgreSQL** - Robust relational database
- **Redis** - In-memory caching and session storage
- **SQLAlchemy** - Python SQL toolkit and ORM
- **Pydantic** - Data validation using Python type annotations
- **JWT** - JSON Web Tokens for authentication

### Frontend
- **React 18** - Modern React with hooks
- **Material-UI** - Beautiful React components
- **React Router** - Client-side routing
- **Axios** - HTTP client for API calls
- **Socket.io** - Real-time communication

## 📋 Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)
- Node.js 18+ (for local development)

## 🚀 Quick Start with Docker

1. **Clone and navigate to project**
   ```bash
   cd roundTalk
   ```

2. **Copy environment file**
   ```bash
   cp .env.example .env
   ```

3. **Start all services**
   ```bash
   docker-compose up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## 💻 Local Development

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start PostgreSQL and Redis** (via Docker)
   ```bash
   docker-compose up db redis -d
   ```

5. **Run the backend**
   ```bash
   python main.py
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```

## 📚 API Documentation

Once the backend is running, visit:
- **Interactive docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key Endpoints

- `POST /api/v1/auth/login` - User authentication
- `GET /api/v1/chat/rooms` - List chat rooms
- `POST /api/v1/chat/rooms` - Create new room
- `GET /api/v1/chat/rooms/{room_id}/messages` - Get room messages
- `POST /api/v1/chat/rooms/{room_id}/messages` - Send message

## 🔧 Configuration

Key environment variables (see `.env.example`):

- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `SECRET_KEY` - JWT secret key (change in production!)
- `REACT_APP_API_URL` - Frontend API endpoint

## 🐳 Docker Services

- **db** - PostgreSQL 15 database
- **redis** - Redis 7 cache
- **backend** - FastAPI application
- **frontend** - React development server

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 📦 Production Deployment

1. **Update environment variables**
   - Set a strong `SECRET_KEY`
   - Update database credentials
   - Set proper CORS origins

2. **Build and deploy**
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🎯 Roadmap

- [ ] WebSocket integration for real-time messaging
- [ ] File upload support
- [ ] Message reactions and threading
- [ ] User presence indicators
- [ ] Push notifications
- [ ] Mobile app (React Native)

## 📞 Support

For questions or support, please open an issue in the repository.

---

**Happy chatting! 💬**