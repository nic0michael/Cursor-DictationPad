# DictationPad

A local Python web application with:

- **Dictation** — record audio and transcribe with Whisper (runs fully on your machine)
- **User management** — create, edit, and delete users with ADMINISTRATOR or USER roles
- **REST API** — FastAPI backend with JWT authentication and Swagger UI

---

## Prerequisites

- **Python 3.12+**
- A modern browser (**Chrome** or **Edge** recommended for microphone access)
- No Node.js, no npm, no build step required

Supported platforms: **Windows** and **Linux / macOS**

---

## One-time setup

### 1. Create the virtual environment (if not already created)

**Windows (PowerShell):**

```powershell
cd <path-to-DictationPad>
py -3.12 -m venv .venv
```

**Linux / macOS (bash):**

```bash
cd /path/to/DictationPad
python3.12 -m venv .venv
```

### 2. Install dependencies

**Windows:**

```powershell
.\.venv\Scripts\pip install PyJWT
.\.venv\Scripts\pip install -e .\backend
```

**Linux / macOS:**

```bash
.venv/bin/pip install PyJWT
.venv/bin/pip install -e ./backend
```

This installs FastAPI, SQLAlchemy, faster-whisper, bcrypt, and all other dependencies.

---

## Start the application

**Linux / macOS (bash):**

```bash
bash start.sh
```

**Windows (PowerShell):**

```powershell
.\start.ps1
```

On the **first run** the server will:
1. Create the SQLite database at `data/users.db`
2. Create the default admin account (`admin` / `admin`)
3. Download the Whisper `tiny` model (~40 MB, once only)

Output when ready:

```
DictationPad started (PID XXXXX).

  Frontend:    http://localhost:8000/
  Swagger UI:  http://localhost:8000/docs
  Log file:    data/uvicorn.log
```

---

## Open in the browser

Open **Chrome**, **Edge**, or **Firefox** as a **normal desktop window** and go to:

```
http://localhost:8000/
```

> **Do not use** the IDE's built-in Simple Browser / preview pane.  
> If you see `chrome-error://chromewebdata/`, the server is not running or you are in an embedded frame. Fix: start the server first, then open the link in a real browser window.

Sign in with **`admin`** / **`admin`**.

---

## Features by tab

| Tab | Who can see it | What it does |
|-----|---------------|--------------|
| 🎙 **Dictation** | All users | Record audio → transcribed by Whisper on the server → text in textarea |
| 👥 **User Management** | ADMINISTRATOR only | Create, edit, delete users; set role (ADMINISTRATOR or USER) |
| 📄 **Swagger** | ADMINISTRATOR only | Interactive API docs at `/docs` |
| ⏻ **Logout** | All users | Clears session and returns to login |

---

## Dictation

1. Click the **🎙 mic button** — the browser asks for microphone permission (allow it)
2. Speak — the button pulses red while recording
3. Click **⏹ stop** — audio is sent to the server and transcribed by **Whisper**
4. Transcribed text appears in the textarea
5. Use **📋 Copy** to copy to clipboard or **🗑 Clear** to reset

Multiple recordings are appended together in the textarea.

Whisper model used: **tiny** (default, ~40 MB, fast).  
To use a more accurate model set the environment variable before starting:

```bash
export WHISPER_MODEL=base   # or small, medium, large
bash start.sh
```

---

## User management (ADMINISTRATOR only)

| Action | How |
|--------|-----|
| List users | Go to 👥 User Management tab |
| Create user | Fill in the New User form, choose role, click Create |
| Edit user | Click **Edit** on any row — change username, password, or role |
| Delete user | Click **Delete** — the built-in `admin` account cannot be deleted |

---

## REST API

The backend exposes a standard REST API. Full interactive docs are at:

```
http://localhost:8000/docs
```

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| `POST` | `/auth/login` | none | Login — returns a Bearer JWT token |
| `GET` | `/users` | ADMINISTRATOR | List all users |
| `POST` | `/users` | ADMINISTRATOR | Create a user |
| `PUT` | `/users/{id}` | ADMINISTRATOR | Edit a user |
| `DELETE` | `/users/{id}` | ADMINISTRATOR | Delete a user (not admin) |
| `POST` | `/transcribe` | any logged-in user | Transcribe an audio file |
| `GET` | `/` | none | Serves the frontend HTML |

**Authentication:** pass the token from `/auth/login` as `Authorization: Bearer <token>` on every protected request. Tokens expire after 60 minutes.

---

## Project structure

```
DictationPad/
├── backend/
│   ├── pyproject.toml          ← package definition
│   └── dictationpad/
│       ├── main.py             ← FastAPI app, all routes
│       ├── auth.py             ← JWT + bcrypt helpers
│       ├── database.py         ← SQLite engine (data/users.db)
│       ├── models.py           ← User table
│       └── schemas.py          ← Pydantic request/response shapes
├── frontend/
│   └── index.html              ← single-file UI (no build step)
├── data/
│   ├── users.db                ← SQLite database (auto-created)
│   └── uvicorn.log             ← server log
├── start.sh / start.ps1        ← start the server (background)
└── stop.sh  / stop.ps1         ← stop the server
```

---

## Stop the application

**Linux / macOS:**

```bash
bash stop.sh
```

**Windows:**

```powershell
.\stop.ps1
```

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `chrome-error://chromewebdata` | Start the server first; open `http://localhost:8000` in a real browser, not the IDE preview |
| `No venv found` on start | Run the one-time setup steps above |
| Microphone permission denied | Allow microphone in browser settings for `localhost` |
| "No speech detected" | Speak closer to the mic; try a longer recording |
| Whisper model downloading slowly | First run only — model is cached afterwards |
| Want better transcription accuracy | Set `WHISPER_MODEL=base` (or `small`) before starting |
| Log file | `data/uvicorn.log` — check here for server errors |
