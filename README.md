# CuriosityEngine AI - An AI-Powered Critical Thinking and Exploratory Learning Platform

**Class of work** — Computer Software

<p align="center">
  <img src="https://img.shields.io/badge/AI-Education-blue" />
  <img src="https://img.shields.io/badge/Next.js-Framework-black" />
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB" />
  <img src="https://img.shields.io/badge/PostgreSQL-Database-blue" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

---

## 🚀 About The Project

CuriosityEngine AI is an AI-powered educational platform designed to promote:

- 🧠 Deep conceptual understanding
- ❓ Socratic learning
- 🎯 Critical thinking
- 🔍 Inquiry-driven exploration
- 📚 Personalized education

CuriosityEngine AI follows a **Socratic-first approach**, guiding learners through questions, contextual hints, and adaptive feedback.

The platform transforms passive learning into an active reasoning experience.

---

# ✨ Core Features

## 🧠 Socratic Learning Engine
Instead of direct answers, the system asks guided questions that encourage thinking and reasoning.

## 📈 Adaptive Learning
Questions dynamically adapt based on user responses, learning history, and understanding level.

## 🎯 Personalized Mentorship
Tracks user interests, progress, XP, streaks, and conceptual gaps for tailored learning.

## 🔄 Closed Learning Loop
The system follows a structured flow:

```txt
Explain → Ask → Evaluate → Feedback → Progress
```

## 🌐 Interdisciplinary Topic Linking
Connects related and foundational topics across different domains.

## 🏆 Gamification System
XP points, streaks, and progression systems increase engagement.

---

# 🏗️ System Architecture

The platform is built using a modular layered architecture:

```txt
Frontend (Next.js + React)
        ↓
API Layer (Next.js API Routes)
        ↓
AI Layer (LLM + Prompt Engine)
        ↓
Database Layer (PostgreSQL + Drizzle ORM)
```

---

# 🛠️ Tech Stack

## Frontend
- Next.js
- React.js
- TypeScript
- Tailwind CSS

## Backend
- Next.js API Routes
- JWT Authentication

## Database
- PostgreSQL (NeonDB)
- Drizzle ORM

## AI Integration
- Groq API / LLM APIs
- Prompt Orchestration Engine

---

# 📂 Project Structure

```bash
curiosity_engine_CEP/
├── AI/
├── backend/
├── database/
└── frontend/
```

---

# 📸 Screenshots

## 🔐 Register / Login Page

Authentication system for secure onboarding and personalized learning sessions.

![Sign-in screen showing the full work title](docs/screenshots/sign-in.png)

![Registration screen showing the full work title](docs/screenshots/registration.png)

---

## 💬 Main Learning Interface

The protected AI-powered tutoring environment where users interact with the Socratic mentor.

![Learning screen with the full work title in the header](docs/screenshots/learning.png)

---

## 🤖 AI Guided Chat Interface

The AI explains concepts, asks follow-up questions, and evaluates understanding.

# ⚡ API Workflow

The system follows a guided interaction cycle:

```txt
1. User submits query
2. AI generates explanation + follow-up questions
3. User answers questions
4. AI evaluates responses
5. Feedback + next-step guidance provided
6. Progress and interests updated
```

---

# 🎯 Educational Outcomes

CuriosityEngine AI helps learners develop:

- Critical Thinking
- First-Principles Reasoning
- Research Orientation
- Curiosity-Driven Learning
- Problem Solving Skills
- Interdisciplinary Understanding

---

# 🔥 What Makes CuriosityEngine AI Different?

✅ Socratic-first interaction model  
✅ AI-generated adaptive questioning  
✅ Persistent learner memory  
✅ Personalized mentorship at scale  
✅ Prompt-engineered educational workflows  
✅ Thinking-focused UX instead of answer-focused UX  

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/HyperionXCF/curiosity_engine_CEP.git
cd curiosity_engine_CEP/frontend
```

## Install Dependencies

```bash
npm install
```

## Run Development Server

```bash
npm run dev
```

## GitHub Pages

The deployment workflow builds the frontend from `main`. Set the repository Actions variable `VITE_API_URL` to the public HTTPS address of the learning API to enable sign-in and chat. Without that variable, the published website displays the project title and introductory content.

## Windows desktop app

Run `CuriosityEngine-AI-Windows-x64-setup.exe` to install the Tauri app. It includes the React interface, the Python runtime, the FastAPI service, and SQLite. Accounts and progress are stored under `%APPDATA%\com.hyperionxcf.curiosityengineai`.

For AI replies, set `GROQ_API_KEY` in a `.env` file in that folder and restart the app. The standalone web API uses its own `DATABASE_URL` and `SECRET_KEY` environment variables.

---

# 🌱 Future Improvements

- 🎤 Voice-based learning
- 📱 Mobile application
- 🧩 AI-generated quizzes
- 📊 Advanced learning analytics
- 🌍 Multi-language support
- 🤝 Collaborative learning rooms

---

# 👨‍💻 Authors

### Yash Sonalekar
### Vipul Pawar
### Sanika Patil
### Geeta Kolte
Full Stack Developer & IT Student

---

# 📜 License

This project is developed for educational and innovation purposes.

---

# ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---

<p align="center">
  ✨ Learn through questions, not just answers ✨
</p>
