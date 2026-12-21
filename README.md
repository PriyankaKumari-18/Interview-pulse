[# InterviewPulse — AI-Based Mock Interview Platform](https://interview-pulse-1-5pvq.onrender.com)

A responsive Flask web application for graduation and placement interview preparation. Practice technical, HR, and mixed interviews, receive question-level feedback, and view performance trends.
<img width="1896" height="860" alt="Screenshot 2026-12-20 141505" src="https://github.com/user-attachments/assets/8d81d560-c016-4b70-8bab-820a291d524e" />

<img width="1897" height="860" alt="Screenshot 2026-12-20 141527" src="https://github.com/user-attachments/assets/4f552ad3-7bb7-43af-9810-f44b32a1be7b" />

## Features
- Responsive animated dashboard, three color themes (midnight violet, ocean teal, light), progress bars, performance chart.
- Role, difficulty, and 3/5/8-question selection. Questions are randomized from a curated bank or generated through an optional AI API.
- Instant answer feedback across relevance, clarity, depth, and structure, with strengths, improvement suggestions, and a sample answer.
- Browser voice-to-text when speech recognition and microphone permission are available.
- Interview history, resume unfinished interviews, saved drafts and completed-session analytics.
- SQLite (default) and optional MySQL; database access is scoped to a signed browser-session identifier.

## Run locally (Windows / VS Code)

1. Extract this project ZIP and open the **InterviewPulse** folder in VS Code.
2. Open Terminal → New Terminal.
3. Run these commands in the terminal:

```powershell
python -m pip install -r requirements.txt
python app.py
```

4. Open **http://127.0.0.1:5000** in your browser. No API key or MySQL server is required for offline practice.

Optionally create a virtual environment first:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python app.py
```

## Enable actual AI-generated questions and feedback

Copy `.env.example` to `.env`, then configure:
```env
OPENAI_API_KEY=your_api_key
AI_BASE_URL=https://api.openai.com/v1
AI_MODEL=gpt-4o-mini
```
Restart Flask. The server uses the configured OpenAI-compatible chat-completions service. You must have an active API key, network access, and available model/credits. API usage may incur costs; provider receives the question and answer for evaluation. Never commit or share your key. If no key is configured or an API call fails, the app switches to the clearly labeled offline rubric; this rubric estimates keyword coverage, length and structure, and does not verify correctness.

## Enable MySQL

Install and start MySQL, then execute `schema.sql` through MySQL Workbench or the MySQL command line. Set your connection variables in `.env`:
```env
DB_ENGINE=mysql
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=interviewpulse
```
Restart Flask. The application creates its table automatically once the database exists. SQLite and MySQL history are separate; switching does not migrate data. For production, use a dedicated restricted database user, HTTPS, a persistent private SECRET_KEY, COOKIE_SECURE=1, appropriate privacy controls and a production WSGI server. This is a local learning/portfolio project, not a production employment assessment system.

## Structure
```
InterviewPulse/
├── app.py                 Flask endpoints and session tracking
├── db.py                  SQLite/MySQL connection and schema
├── questions.py           Curated interview questions
├── evaluator.py           Optional AI API and offline NLP rubric
├── templates/index.html   Responsive dashboard and views
├── static/style.css       Themes, responsive layout and animations
├── static/app.js          Interactive frontend and voice input
├── schema.sql             MySQL schema
├── tests/test_app.py      Functional backend tests
├── .env.example           Configuration template
├── .gitignore             Excludes credentials and local data
└── requirements.txt      Python dependencies
```



