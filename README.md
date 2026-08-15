# AI Adaptive Programming Tutor

An AI-powered adaptive programming tutor platform built with modern full-stack technologies.  
The platform provides personalized learning, intelligent practice environments, adaptive recommendations, and AI-assisted coding support for students.

---

# 🚀 Features

## 🎯 Adaptive Learning System
- Personalized learning paths
- Skill-based recommendations
- Dynamic difficulty adjustment
- Progress tracking dashboard

---

## 💻 Practice Environment
- Integrated Monaco code editor
- Java programming support
- Code execution workflow
- Autosave drafts
- Real-time coding practice

---

## 🤖 AI Features
- AI tutor assistance
- AI-powered explanations
- Adaptive recommendation engine
- Context-aware guidance
- Ollama local LLM integration

---

# 🎨 Modern UI/UX
- Futuristic glassmorphism design
- Responsive desktop-first layout
- Interactive dashboards
- AI side drawers
- Modern result cards
- Hybrid navigation system

---

# 🛠️ Tech Stack

## Frontend
- React
- Vite
- Tailwind CSS
- Zustand
- Monaco Editor
- React Router

---

## Backend
- Python
- FastAPI / Flask
- REST APIs
- JWT Authentication
- MySQL Database

---

## AI Stack
- Ollama
- Local LLM Models
- Adaptive Recommendation Engine

---

# 📁 Project Structure

```txt
project/
│
├── frontend/
│   ├── src/
│   ├── components/
│   ├── pages/
│   ├── stores/
│   └── layouts/
│
├── backend/
│   ├── ai/
│   ├── auth/
│   ├── database/
│   ├── routes/
│   └── services/
│
├── database/
│   └── database.sql
│
├── .env.example
├── .gitignore
├── requirements.txt
├── package.json
└── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

```bash
cd YOUR_REPOSITORY
```

---

## 2️⃣ Install Frontend Dependencies

```bash
npm install
```

---

## 3️⃣ Install Backend Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Install MySQL

Download and install MySQL Community Server:

https://dev.mysql.com/downloads/mysql/

Verify installation:

```bash
mysql --version
```

---

## 5️⃣ Setup Database

Open MySQL:

```bash
mysql -u root -p
```

Create database:

```sql
CREATE DATABASE adaptive_tutor;
```

Import database:

```bash
mysql -u root -p adaptive_tutor < database/database.sql
```

---

## 6️⃣ Install Ollama

Download Ollama:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

Pull required model:

```bash
ollama pull deepseek-coder:6.7b
```

Start Ollama:

```bash
ollama serve
```

---

## 7️⃣ Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=adaptive_tutor
DB_USER=root
DB_PASSWORD=yourpassword

OLLAMA_BASE_URL=http://localhost:11434

JWT_SECRET=your_secret_key
```

---

# ▶️ Running the Project

## Start Backend

```bash
python main.py
```

OR

```bash
uvicorn main:app --reload
```

(depending on your backend structure)

---

## Start Frontend

```bash
npm run dev
```

Frontend runs at:

```txt
http://localhost:5173
```

---

# 🔀 Git Collaboration Workflow

## Important Rules

- Never push directly to `main`
- Never upload `.env`
- Never upload API keys
- Never force push

---

## Branch Structure

```txt
main
frontend-dev
ai-dev
```

---

## Daily Workflow

### Pull latest changes

```bash
git pull origin branch-name
```

---

### Add changes

```bash
git add .
```

---

### Commit changes

```bash
git commit -m "Your meaningful commit message"
```

---

### Push changes

```bash
git push origin branch-name
```

---

## Create Pull Request

- Open GitHub
- Click "Compare & Pull Request"
- Submit PR
- Wait for review

---

# 👥 Team Responsibilities

## Frontend Developer
Handles:
- UI Components
- Pages
- Styling
- React Logic
- Responsive Design

---

## AI Developer
Handles:
- AI integrations
- Ollama services
- Recommendation engine
- Adaptive learning logic

---

## Project Owner
Handles:
- Architecture
- Authentication
- Database
- Deployment
- Security
- Final PR approvals

---

# 🔐 Security Notes

- Never commit `.env`
- Never expose API keys
- Keep database credentials private
- Use environment variables for all secrets

---

# 📌 Future Improvements

- Multi-language compiler support
- AI-generated coding hints
- Real-time analytics
- User performance prediction
- Gamification system
- Cloud deployment
- Voice-based AI tutor

---

# 📄 License

This project is for educational and development purposes.

---

# 👨‍💻 Contributors

- SOURABH VERMA (BACKEND & INTREGATION)
- ANUSHA GOVINDA (AI DEVELOPER)
- ADARSH KUMAR     (BLOCK CHAIN INTREGATION & TESTING)
- RAMYA VALMIKI     (FRONTEND DEVELOPER)
- asdfghj