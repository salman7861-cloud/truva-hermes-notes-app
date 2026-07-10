# Truva Notes App

A simple **AI-assisted Notes** web app built for the Truva Nextgen AI
Bootcamp (Step 5 demo).

Stack: **FastAPI** (backend) + **SQLite** (storage) + plain **HTML/CSS/JS**
(frontend served by FastAPI). The "Summarize Notes" button runs a **local,
rule-based summarizer** — no paid API required, so it is perfect for
explaining the concept before wiring in a real LLM.

## Features

1. Create a note with a title and content.
2. View all notes.
3. Delete a note.
4. Each note shows its own AI-style summary automatically.
5. "Summarize My Notes" — local summary of all your notes (note count,
   word count, and a key-point bullet per note).
6. An onboarding modal greets you on open and explains how to use it
   (reopen it anytime with the ? help button).
7. FastAPI serves the frontend at `/`.
8. Auto-generated API docs at `/docs` (Swagger UI).
9. Docker + docker-compose support.

## Run locally (port 8002)

```bash
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\activate         # Windows (cmd)
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8002
```

Open **http://localhost:8002** in your browser.

## API documentation

Open **http://localhost:8002/docs** for the interactive Swagger UI.

Endpoints:

| Method | Path              | Purpose                  |
|--------|-------------------|--------------------------|
| GET    | `/`               | Serves the frontend      |
| GET    | `/api/notes`      | List all notes           |
| POST   | `/api/notes`      | Create a note            |
| DELETE | `/api/notes/{id}` | Delete a note            |
| POST   | `/api/summarize`  | Local summary of notes  |

## Run with Docker (port 8002 -> 8000)

```bash
docker compose up --build
```

Then open **http://localhost:8002** (host 8002 maps to container 8000).

## Run the tests

```bash
pip install -r requirements.txt
pytest
```

## Demo script (2 minutes)

1. Open **http://localhost:8002/** — an onboarding modal explains how it works (close it, reopen with ?).
2. Add 2-3 notes with titles and content; each appears with its own AI summary.
3. Click **"Summarize My Notes"** to see the combined AI-style summary.
4. Click **Delete** on a note and watch the list update.
5. Open **/docs** to show the auto-generated API documentation.

## Deployment note (Coolify)

The container listens on the internal port **8000**. Map host port 8002
to 8000 locally. For Coolify, expose the service on domain
**http://notes.127.0.0.1.sslip.io** (container port 8000).
