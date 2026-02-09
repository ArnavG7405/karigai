# KarigAI - The Vernacular Digital Foreman

KarigAI is a voice-first, multimodal mobile assistant designed to empower India's informal workforce through AI-powered assistance in local dialects. The system combines speech recognition, computer vision, natural language processing, and document generation to bridge the gap between traditional skills and modern digital workflows.

##  Architecture

### Technology Stack

**Frontend (Mobile App):**
- Flutter 3.x with Dart
- Riverpod for state management
- SQLite for local storage
- Hive for caching

**Backend (API Server):**
- Python FastAPI
- PostgreSQL/SQLite database
- Redis for caching
- Docker containerization

**AI/ML Services:**
- OpenAI Whisper (Speech-to-Text)
- ElevenLabs (Text-to-Speech)
- OpenAI GPT-4V (Computer Vision)
- Custom ML models for pattern recognition

##  Quick Start

### Prerequisites

- Docker and Docker Compose
- Flutter SDK 3.16+
- Python 3.11+
- Node.js (for development tools)

### Development Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ArnavG7405/karigai.git
   cd karigai
   ```

2. **Set up environment variables:**
   ```bash
   cp karigai_backend/.env.example karigai_backend/.env
   # Edit .env file with your API keys and configuration
   ```

3. **Start the backend services:**
   ```bash
   docker-compose up -d
   ```

4. **Set up the Flutter mobile app:**
   ```bash
   cd karigai_mobile
   flutter pub get
   flutter run
   ```

### Production Deployment

1. **Build and deploy with Docker:**
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

2. **Build Flutter app for release:**
   ```bash
   cd karigai_mobile
   flutter build apk --release
   flutter build appbundle --release
   ```

##  Features

### Core Capabilities

- **Voice-to-Invoice System**: Create professional invoices using voice input in local dialects
- **Visual Troubleshooting**: Point camera at equipment for AI-powered troubleshooting guidance
- **Micro-Learning Modules**: 30-second interactive learning modules for skill development
- **Pattern Analysis**: Scan traditional designs and receive modern variations
- **Quality Assessment**: AI-powered grading for agricultural products and textiles
- **Multilingual Support**: Hindi, English, Malayalam, Punjabi, Bengali, Tamil, Telugu

### Supported Languages

- Hindi (hi-IN)
- English (en-US)
- Malayalam (ml-IN)
- Punjabi (pa-IN)
- Bengali (bn-IN)
- Tamil (ta-IN)
- Telugu (te-IN)

##  Development

### Backend Development

```bash
cd karigai_backend

# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Run tests
pytest tests/ -v

# Code formatting
black .
isort .
flake8 .
```

### Frontend Development

```bash
cd karigai_mobile

# Install dependencies
flutter pub get

# Run on device/emulator
flutter run

# Run tests
flutter test

# Build for release
flutter build apk --release
```

### Database Management

```bash
# Create migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Reset database (development only)
docker-compose down -v
docker-compose up -d
```

##  Testing

### Backend Tests

```bash
cd karigai_backend
pytest tests/ -v --cov=app --cov-report=html
```

### Frontend Tests

```bash
cd karigai_mobile
flutter test --coverage
flutter test integration_test/
```

### API Testing

The API documentation is available at:
- Development: http://localhost:8000/docs
- Swagger UI: http://localhost:8000/redoc

##  Monitoring and Logging

### Health Checks

- Backend health: `GET /health`
- Database connectivity: Included in health check
- Redis connectivity: Included in health check

### Logging

- Structured logging with `structlog`
- Log levels: DEBUG, INFO, WARNING, ERROR
- JSON format in production
- Console format in development

##  Security

### Authentication

- JWT-based authentication
- Phone number verification
- Session management

### Data Protection

- Encryption at rest and in transit
- GDPR compliance for data deletion
- Anonymized analytics
- Secure file upload handling

##  Deployment Options

### High-Velocity Stack (Paid APIs)
- OpenAI Whisper API
- ElevenLabs TTS
- OpenAI GPT-4V
- AWS/GCP deployment

### Open-Source Stack (Zero Cost)
- Faster-Whisper (local)
- Coqui TTS
- LLaVA/BakLLaVA models
- Google Colab deployment

##  Performance Requirements

- Voice processing: < 3 seconds
- Document generation: < 5 seconds
- Image analysis: < 10 seconds
- Offline functionality for core features
- 95%+ accuracy for supported dialects

##  Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

### Code Style

- Python: Black, isort, flake8
- Dart: dart format, dart analyze
- Commit messages: Conventional Commits

##  License

This project is licensed under the MIT License - see the LICENSE file for details.

##  Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the API documentation at `/docs`

##  Roadmap

- [ ] Core infrastructure setup 
- [ ] Voice processing engine
- [ ] Computer vision services
- [ ] Document generation system
- [ ] Learning modules
- [ ] Offline functionality
- [ ] Security implementation
- [ ] Mobile app completion
- [ ] Production deployment
- [ ] Performance optimization

---

**KarigAI** - Empowering India's informal workforce through AI-powered vernacular assistance.
