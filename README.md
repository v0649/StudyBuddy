# AI StudyBuddy - Intelligent Personalized Learning Assistant

> **A complete production-grade AI-powered learning platform with cyberpunk UI**

## 🚀 Features

### Core Modules
- ✅ **Document Upload & OCR** - PDF, Images, Text processing
- ✅ **AI Content Generation** - Summaries, Notes, Concepts, Flashcards
- ✅ **Quiz Generator** - MCQ, Short Answer, Fill-in-the-blanks
- ✅ **Adaptive Learning** - ML-based difficulty adjustment
- ✅ **Analytics Dashboard** - Performance tracking & insights
- ✅ **Study Planner** - AI-generated personalized study plans
- ✅ **Chatbot** - Context-aware AI doubt solving
- ✅ **User System** - JWT authentication, PostgreSQL database

### Technology Stack

**Backend:**
- Python 3.11+
- FastAPI
- PostgreSQL
- SQLAlchemy
- OpenAI/Groq/Gemini APIs
- HuggingFace Transformers
- PyTesseract OCR
- LangChain

**Frontend:**
- React 18
- Vite
- TailwindCSS
- Recharts
- Cyberpunk/Neon theme

## 📋 Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher
- PostgreSQL 14 or higher
- Tesseract OCR
- At least ONE AI API key (OpenAI, Groq, or Gemini)

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone 
cd ai-studybuddy
```

### 2. Backend Setup

```bash
cd backend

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
cp .env.example .env
```

**Edit `backend/.env` and add your configuration:**

```env
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/studybuddy_db
SECRET_KEY=your-super-secret-key-change-this
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Add at least ONE API key
OPENAI_API_KEY=sk-...
# OR
GROQ_API_KEY=gsk_...
# OR
GEMINI_API_KEY=...

LLM_PROVIDER=openai  # or groq or gemini
```

### 3. Database Setup

```bash
# Create PostgreSQL database
createdb studybuddy_db

# OR using psql:
psql -U postgres
CREATE DATABASE studybuddy_db;
\q

# The tables will be created automatically when you run the app
```

### 4. Install Tesseract OCR

**Windows:**
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Add to PATH or set `TESSERACT_CMD` in .env

**Mac:**
```bash
brew install tesseract
```

**Ubuntu/Debian:**
```bash
sudo apt-get install tesseract-ocr
```

### 5. Run Backend

```bash
cd backend
uvicorn app.main:app --reload
```

Backend will run at: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

### 6. Frontend Setup

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env
```

**Edit `frontend/.env`:**

```env
VITE_API_URL=http://localhost:8000/api
```

### 7. Run Frontend

```bash
npm run dev
```

Frontend will run at: `http://localhost:5173`

## 🐳 Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up --build

# Run in detached mode
docker-compose up -d

# Stop containers
docker-compose down
```

## 📁 Project Structure

```
ai-studybuddy/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── config.py            # Configuration
│   │   ├── database.py          # Database connection
│   │   ├── models/              # SQLAlchemy models
│   │   ├── schemas/             # Pydantic schemas
│   │   ├── routes/              # API endpoints
│   │   ├── services/            # Business logic
│   │   ├── utils/               # Utilities (OCR, PDF, JWT)
│   │   └── ml_models/           # ML components
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   ├── services/            # API calls
│   │   ├── styles/              # CSS files
│   │   ├── App.jsx              # Main app component
│   │   └── main.jsx             # Entry point
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
└── README.md
```

## 🔑 API Endpoints

### Authentication
- `POST /api/auth/signup` - Register user
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Get current user

### Upload
- `POST /api/upload/` - Upload document
- `GET /api/upload/list` - List uploads

### Content Generation
- `POST /api/content/generate` - Generate content
- `GET /api/content/summaries` - Get summaries
- `GET /api/content/flashcards` - Get flashcards

### Quiz
- `POST /api/quiz/generate` - Generate quiz
- `GET /api/quiz/questions` - Get questions
- `POST /api/quiz/submit` - Submit answer

### Analytics
- `GET /api/analytics/summary` - Performance summary
- `GET /api/analytics/accuracy-trend` - Accuracy over time
- `GET /api/analytics/topic-performance` - Topic-wise stats

### Study Plan
- `POST /api/study-plan/generate` - Generate study plan
- `GET /api/study-plan/daily-recommendations` - Today's tasks

### Chat
- `POST /api/chat/message` - Chat with AI
- `POST /api/chat/explain` - Explain concept

Full API documentation: `http://localhost:8000/docs`

## 🎨 Cyberpunk UI Theme

The frontend uses a futuristic cyberpunk theme with:
- Neon pink, cyan, purple colors
- Glowing borders and text effects
- Animated backgrounds
- Holographic containers
- Terminal-style fonts
- Smooth transitions

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 🚀 Deployment

### Backend (Render/Railway)

1. Create new Web Service
2. Connect your repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables from `.env`

### Frontend (Vercel/Netlify)

1. Connect repository
2. Set build command: `npm run build`
3. Set publish directory: `dist`
4. Add environment variable: `VITE_API_URL=<your-backend-url>/api`

## 🔧 Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify database exists

### API Key Error
- Add at least one AI API key to .env
- Set correct LLM_PROVIDER

### OCR Not Working
- Install Tesseract OCR
- Set TESSERACT_CMD if not in PATH

### CORS Error
- Update CORS_ORIGINS in backend .env
- Include your frontend URL

## 📝 Usage Guide

1. **Sign up** and create an account
2. **Upload** your study materials (PDF, images, or text)
3. **Generate** summaries, notes, and flashcards
4. **Create quizzes** from your content
5. **Practice** with adaptive difficulty
6. **Track** your progress in analytics
7. **Plan** your study schedule with AI
8. **Ask questions** using the chatbot

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Sri Varsha S S**
- University of Mysore
- Department of AI & ML

## 🙏 Acknowledgments

- University of Mysore
- IVIS LABS Private Limited
- Faculty supervisors and mentors

---

**Version:** 1.0.0  
**Status:** Production Ready ✅

For issues or questions, please open an issue on GitHub.