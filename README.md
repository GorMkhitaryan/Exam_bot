# 🤖 Exam Bot (Telegram Quiz System)

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Telegram Bot](https://img.shields.io/badge/Telegram-Bot-blue)
![Status](https://img.shields.io/badge/status-active-success)
![License](https://img.shields.io/badge/license-MIT-green)

A **scalable Telegram Quiz Bot** built with Python that allows users to take interactive exams, answer questions step-by-step, and receive real-time scoring.

This project demonstrates **clean architecture, modular design, and real-world bot development practices**.

---

# 🚀 Features

### 🧠 Core Features

* Interactive quiz flow (question-by-question system)
* Dynamic question loading (`quiz_engine`)
* Automatic answer validation system
* Real-time score tracking
* Final result summary

### ⚙️ Technical Features

* Modular architecture (handlers / engine separation)
* Environment-based configuration (`.env`)
* JSON-based lightweight database
* Easily extendable structure
* Clean and readable codebase

---

# 🏗 Architecture Overview

```
User (Telegram)
      ↓
handlers/quiz.py
      ↓
quiz_engine.py
      ↓
data/questions.json
      ↓
Score Calculation
      ↓
Result Output (Telegram)
```

---

# 📁 Project Structure

```
Exam_bot/
│
├── main.py                 # Bot entry point
├── config.py               # Settings & environment variables
├── quiz_engine.py          # Core quiz logic
│
├── handlers/
│   └── quiz.py             # User interaction logic
│
├── data/
│   └── questions.json      # Quiz database
│
├── .env                    # Secret keys (NOT pushed to GitHub)
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone repository

```bash
git clone https://github.com/GorMkhitaryan/Exam_bot.git
cd Exam_bot
```

---

## 2. Create virtual environment

```bash
python -m venv venv
```

Activate:

**Mac/Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Setup

Create `.env` file:

```env
BOT_TOKEN=your_telegram_bot_token
```

---

# ▶️ Running the Bot

```bash
python main.py
```

---

# 🧠 How It Works (Deep Explanation)

1. User starts bot in Telegram
2. `main.py` initializes bot application
3. `handlers/quiz.py` handles user messages
4. `quiz_engine.py` loads structured questions
5. Each answer is validated in real-time
6. Score is incremented dynamically
7. Final result is sent to user

---

# 🧩 Quiz Engine Logic

The `quiz_engine.py` module is responsible for:

* Loading questions from JSON
* Structuring quiz data
* Providing question interface to handlers
* Maintaining clean separation of logic

---

# 📊 Example Question Format

```json
{
  "question": "What is Python?",
  "options": ["Snake", "Programming Language", "Car", "Game"],
  "answer": "Programming Language"
}
```

---

# 🔥 Future Improvements (Roadmap)

### 🗄 Backend

* PostgreSQL / SQLite integration
* User history tracking
* Persistent leaderboard system

### 🤖 AI Features

* AI-generated questions
* Smart difficulty adjustment
* Personalized quiz recommendations

### 🌐 UI & Scaling

* Admin dashboard (web panel)
* Multi-language support
* Analytics dashboard

### 🚀 DevOps

* Docker support
* CI/CD with GitHub Actions
* Deployment on Railway / Render / VPS

---

# 🧠 Skills Demonstrated

This project demonstrates:

* Python backend development
* Telegram Bot API integration
* Modular architecture design
* Data handling (JSON systems)
* Environment configuration
* Scalable project structure

---

# 👨‍💻 Author

**Gor Avetisyan**

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.

