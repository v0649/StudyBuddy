# AI StudyBuddy - Complete Setup Guide

## 🎯 Step-by-Step Installation for VSCode

### Step 1: System Requirements Check

✅ **Required Software:**
- Python 3.9+ ([Download](https://www.python.org/downloads/))
- Node.js 18+ ([Download](https://nodejs.org/))
- PostgreSQL 14+ ([Download](https://www.postgresql.org/download/))
- Tesseract OCR ([Download](https://github.com/UB-Mannheim/tesseract/wiki))
- Git ([Download](https://git-scm.com/downloads))
- VS Code ([Download](https://code.visualstudio.com/))

✅ **AI API Key (Choose ONE):**
- OpenAI: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- Groq: [https://console.groq.com/keys](https://console.groq.com/keys)
- Google Gemini: [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

---

### Step 2: Clone/Download the Project

```bash
# If using Git
git clone <repository-url>
cd ai-studybuddy

# OR download as ZIP and extract
```

Open the `ai-studybuddy` folder in VS Code.

---

### Step 3: Database Setup

#### Option A: Using pgAdmin (Recommended for Windows)

1. Open pgAdmin
2. Right-click on "Databases" → "Create" → "Database"
3. Name: `studybuddy_db`
4. Click "Save"

#### Option B: Using Command Line

```bash
# Windows (Command Prompt)
psql -U postgres
CREATE DATABASE studybuddy_db;
\q

# Mac/Linux
createdb studybuddy_db
```

**Default credentials:**
- Username: `postgres`
- Password: (the one you set during PostgreSQL installation)
- Database: `studybuddy_db`

---

### Step 4: Backend Setup

#### 4.1 Open Terminal in VS Code

Press `` Ctrl+` `` (backtick) or go to View → Terminal

#### 4.2 Navigate to Backend

```bash
cd backend
```

#### 4.3 Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal.

#### 4.4 Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will take 5-10 minutes. ☕

#### 4.5 Configure Environment Variables

Create a file named `.env` in the `backend` folder:

```bash
# Copy the example
cp .env.example .env
```

Edit `.env` with your actual values:

```env
# Database (Update password if needed)
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/studybuddy_db

# Security (Change this!)
SECRET_KEY=my-super-secret-key-12345-change-this

# AI API - Add at least ONE
OPENAI_API_KEY=sk-your-key-here
# GROQ_API_KEY=gsk-your-key-here
# GEMINI_API_KEY=your-key-here

# Which AI to use
LLM_PROVIDER=openai  # or groq or gemini

# CORS (Frontend URL)
CORS_ORIGINS=http://localhost:5173
```

**Important:** Replace `YOUR_PASSWORD` with your PostgreSQL password!

#### 4.6 Test Backend

```bash
uvicorn app.main:app --reload
```

✅ **Success indicators:**
- No errors in terminal
- You see: "Uvicorn running on http://127.0.0.1:8000"
- Visit http://localhost:8000/docs - you should see API documentation

**Keep this terminal running!**

---

### Step 5: Frontend Setup

#### 5.1 Open New Terminal

In VS Code, click the `+` icon in the terminal pane to open a new terminal.

#### 5.2 Navigate to Frontend

```bash
cd frontend
```

#### 5.3 Install Node Dependencies

```bash
npm install
```

This will take 3-5 minutes. ☕

#### 5.4 Configure Environment

Create `.env` file in `frontend` folder:

```bash
# Copy example
cp .env.example .env
```

Content should be:

```env
VITE_API_URL=http://localhost:8000/api
```

#### 5.5 Start Frontend

```bash
npm run dev
```

✅ **Success indicators:**
- Terminal shows: "Local: http://localhost:5173/"
- No errors

---

### Step 6: Test the Application

1. **Open Browser:** Go to http://localhost:5173
2. **Sign Up:** Create a new account
3. **Login:** Use your credentials
4. **Upload Test:** Try uploading a PDF or text file
5. **Generate Content:** Create summaries, flashcards
6. **Take Quiz:** Test the quiz functionality

---

## 🐛 Common Issues & Solutions

### Issue 1: `ModuleNotFoundError: No module named 'app'`

**Solution:**
```bash
cd backend
# Make sure you're in the backend folder
python -m pip install -r requirements.txt
```

### Issue 2: Database Connection Error

**Solution:**
1. Check PostgreSQL is running
2. Verify DATABASE_URL in `.env`
3. Test connection:
```bash
psql -U postgres -d studybuddy_db
```

### Issue 3: `Tesseract not found`

**Solution:**

**Windows:**
1. Download: https://github.com/UB-Mannheim/tesseract/wiki
2. Install to: `C:\Program Files\Tesseract-OCR`
3. Add to `.env`:
```env
TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
```

**Mac:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### Issue 4: Port Already in Use

**Backend (8000):**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9
```

**Frontend (5173):**
```bash
# Change port in vite.config.js
server: {
  port: 3000  // or any other port
}
```

### Issue 5: CORS Error

**Solution:**
Update `backend/.env`:
```env
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### Issue 6: AI API Not Working

**Symptoms:**
- Content generation fails
- Empty responses

**Solution:**
1. Verify API key is correct in `.env`
2. Check API key has credits/quota
3. Test with different provider:
```env
LLM_PROVIDER=groq  # Try different provider
```

---

## 📦 VS Code Extensions (Recommended)

Install these for better development experience:

1. **Python** (ms-python.python)
2. **Pylance** (ms-python.vscode-pylance)
3. **ES7+ React/Redux/React-Native** (dsznajder.es7-react-js-snippets)
4. **Tailwind CSS IntelliSense** (bradlc.vscode-tailwindcss)
5. **ESLint** (dbaeumer.vscode-eslint)
6. **Prettier** (esbenp.prettier-vscode)

---

## 🚀 Development Workflow

### Daily Startup

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Making Changes

1. **Backend changes:** Saved automatically (hot reload)
2. **Frontend changes:** Saved automatically (hot module replacement)
3. **Database changes:** Restart backend after model updates

### Stopping Services

- Press `Ctrl+C` in each terminal
- Deactivate venv: `deactivate`

---

## 📊 Database Management

### View Data (pgAdmin)

1. Open pgAdmin
2. Navigate to: Servers → PostgreSQL → Databases → studybuddy_db → Schemas → public → Tables
3. Right-click table → View/Edit Data → All Rows

### Reset Database

```bash
# Backup first (optional)
pg_dump -U postgres studybuddy_db > backup.sql

# Drop and recreate
dropdb studybuddy_db
createdb studybuddy_db

# Restart backend to recreate tables
```

---

## 🎨 Customization

### Change Theme Colors

Edit `frontend/tailwind.config.js`:

```javascript
colors: {
  neon: {
    pink: '#your-color',
    cyan: '#your-color',
  }
}
```

### Add New Features

1. **Backend:** Add route in `backend/app/routes/`
2. **Frontend:** Add component in `frontend/src/components/`
3. **API Call:** Update `frontend/src/services/api.js`

---

## 🔒 Security Notes

1. **Never commit `.env` files**
2. **Change SECRET_KEY in production**
3. **Use environment-specific keys**
4. **Enable HTTPS in production**
5. **Rotate API keys regularly**

---

## 📞 Getting Help

If you're stuck:

1. Check error messages carefully
2. Review this guide again
3. Check `backend/app/main.py` logs
4. Visit http://localhost:8000/docs for API testing
5. Open an issue on GitHub

---

## ✅ Final Checklist

- [ ] PostgreSQL installed and running
- [ ] Python 3.9+ installed
- [ ] Node.js 18+ installed
- [ ] Tesseract OCR installed
- [ ] Database created (`studybuddy_db`)
- [ ] Backend `.env` configured with API key
- [ ] Backend running on port 8000
- [ ] Frontend `.env` configured
- [ ] Frontend running on port 5173
- [ ] Can sign up and login
- [ ] Can upload files
- [ ] Can generate content
- [ ] Can take quizzes

---

**Congratulations! 🎉 Your AI StudyBuddy is now running!**

Next steps:
1. Upload your study materials
2. Generate summaries and notes
3. Create personalized quizzes
4. Track your progress
5. Get AI-powered study recommendations

Happy learning! 📚✨