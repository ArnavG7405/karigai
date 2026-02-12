# KarigAI Local Development Setup

## Quick Start Guide

This guide will help you launch the KarigAI application in your local environment.

## Prerequisites

- Docker Desktop installed and running
- Python 3.11+ (for backend development)
- Flutter SDK (for mobile app development)
- Git

## Step 1: Start Backend Services with Docker

### Option A: Using Docker Compose (Recommended)

```bash
# Start all backend services (database, redis, API)
docker-compose up -d

# Check if services are running
docker-compose ps

# View logs
docker-compose logs -f backend
```

### Option B: Run Backend Locally (Without Docker)

If you prefer to run the backend directly:

```bash
# Navigate to backend directory
cd karigai_backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Edit .env with your configuration
# Set DATABASE_URL, REDIS_URL, API keys, etc.

# Run database migrations (if any)
# alembic upgrade head

# Start the server
python main.py
```

The backend API will be available at: http://localhost:8000

## Step 2: Verify Backend is Running

Open your browser and check:

- **API Health Check**: http://localhost:8000/health
- **API Documentation**: http://localhost:8000/docs
- **Detailed Health**: http://localhost:8000/health/detailed

You should see a JSON response indicating the API is healthy.

## Step 3: Start Flutter Mobile App

### For Web Development (Easiest)

```bash
# Navigate to mobile directory
cd karigai_mobile

# Get Flutter dependencies
flutter pub get

# Run on Chrome (web)
flutter run -d chrome
```

### For Mobile Development

```bash
# List available devices
flutter devices

# Run on specific device
flutter run -d <device-id>

# Or run on Android emulator
flutter run -d android

# Or run on iOS simulator (Mac only)
flutter run -d ios
```

The Flutter app will automatically connect to the backend at http://localhost:8000

## Step 4: Configure API Connection

The mobile app is configured to connect to localhost by default. If you need to change this:

1. Open `karigai_mobile/lib/core/app_config.dart`
2. Update the `apiBaseUrl` to your backend URL
3. Hot reload the app (press 'r' in the terminal)

## Common Commands

### Docker Commands

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# Restart a specific service
docker-compose restart backend

# View logs
docker-compose logs -f backend

# Rebuild containers
docker-compose up -d --build

# Remove all containers and volumes
docker-compose down -v
```

### Backend Commands

```bash
# Run tests
cd karigai_backend
pytest

# Run specific test file
pytest tests/test_workflow_integration.py

# Run with coverage
pytest --cov=app tests/

# Format code
black app/
```

### Flutter Commands

```bash
# Get dependencies
flutter pub get

# Run app
flutter run

# Run tests
flutter test

# Build for production
flutter build apk  # Android
flutter build ios  # iOS
flutter build web  # Web

# Clean build
flutter clean
```

## Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (Windows)
taskkill /PID <process-id> /F

# Or change the port in docker-compose.yml
```

**Database connection errors:**
```bash
# Check if PostgreSQL is running
docker-compose ps postgres

# Restart database
docker-compose restart postgres

# Check database logs
docker-compose logs postgres
```

**Redis connection errors:**
```bash
# Check if Redis is running
docker-compose ps redis

# Restart Redis
docker-compose restart redis
```

### Flutter Issues

**Dependencies not found:**
```bash
flutter clean
flutter pub get
```

**Build errors:**
```bash
flutter clean
flutter pub get
flutter run
```

**Hot reload not working:**
- Press 'R' (capital R) for hot restart
- Or restart the app completely

## Development Workflow

### Backend Development

1. Make code changes in `karigai_backend/`
2. The backend will auto-reload (if running with `--reload` flag)
3. Test your changes: `pytest tests/`
4. Check API docs: http://localhost:8000/docs

### Frontend Development

1. Make code changes in `karigai_mobile/lib/`
2. Press 'r' for hot reload or 'R' for hot restart
3. Test your changes: `flutter test`
4. Check the app in your browser/emulator

## Environment Variables

### Backend (.env)

Create `karigai_backend/.env` with:

```env
# Application
ENVIRONMENT=development
SECRET_KEY=dev-secret-key-change-in-production
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DATABASE_URL=postgresql://karigai_user:karigai_password@localhost:5432/karigai

# Redis
REDIS_URL=redis://localhost:6379/0

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:8080

# AI Services (Optional for local dev)
OPENAI_API_KEY=your-key-here
ELEVENLABS_API_KEY=your-key-here

# Logging
LOG_LEVEL=DEBUG
```

### Frontend

The Flutter app uses `lib/core/app_config.dart` for configuration. Update as needed.

## Testing the Integration

### Test Backend API

```bash
# Health check
curl http://localhost:8000/health

# Test voice endpoint (requires audio file)
curl -X POST http://localhost:8000/api/v1/voice/speech-to-text \
  -F "audio_file=@test_audio.wav" \
  -F "language_code=hi-IN"

# Test workflow endpoint
curl -X POST http://localhost:8000/api/v1/workflows/voice-to-invoice \
  -F "audio_file=@test_audio.wav" \
  -F "user_id=test123" \
  -F "language_code=hi-IN"
```

### Test Flutter App

1. Open the app in browser/emulator
2. Navigate through different screens
3. Test voice input (requires microphone permission)
4. Test camera features (requires camera permission)
5. Test document generation
6. Test offline mode

## Accessing Services

- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Flutter Web App**: http://localhost:8080 (or port shown in terminal)
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

## Database Management

### Access PostgreSQL

```bash
# Using Docker
docker exec -it karigai_postgres psql -U karigai_user -d karigai

# Common SQL commands
\dt          # List tables
\d users     # Describe users table
SELECT * FROM users LIMIT 10;
\q           # Quit
```

### Access Redis

```bash
# Using Docker
docker exec -it karigai_redis redis-cli

# Common Redis commands
KEYS *       # List all keys
GET key      # Get value
FLUSHDB      # Clear database
EXIT         # Quit
```

## Next Steps

1. ✅ Start backend services
2. ✅ Verify API is running
3. ✅ Start Flutter app
4. ✅ Test basic functionality
5. 📝 Configure AI service API keys (optional)
6. 🧪 Run integration tests
7. 🚀 Start developing features

## Support

For issues or questions:
- Check the logs: `docker-compose logs -f`
- Review API docs: http://localhost:8000/docs
- Check health status: http://localhost:8000/health/detailed
- Refer to DEPLOYMENT.md for advanced configuration

## Quick Reference

```bash
# Start everything
docker-compose up -d && cd karigai_mobile && flutter run -d chrome

# Stop everything
docker-compose down

# Restart backend
docker-compose restart backend

# View all logs
docker-compose logs -f

# Clean everything
docker-compose down -v && flutter clean
```

Happy coding! 🚀
