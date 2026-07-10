"""FastAPI app: JSON API + serves the static frontend.

Routes
  GET    /                -> index.html
  GET    /api/notes       -> list all notes
  POST   /api/notes       -> create a note {title, content}
  DELETE /api/notes/{id}  -> delete a note
  POST   /api/summarize   -> local summary of all notes
  GET    /docs            -> Swagger UI (built in)
"""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from . import crud
from .ai_summary import summarize_notes
from .database import init_db
from .schemas import NoteCreate, NoteOut, SummaryOut

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Truva Notes App", version="1.0.0")

# Make sure the notes table exists before we serve any traffic.
init_db()

# Serve CSS/JS under /static.
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", response_class=HTMLResponse)
def index():
    return HTMLResponse((STATIC_DIR / "index.html").read_text(encoding="utf-8"))


@app.get("/api/notes", response_model=list[NoteOut])
def get_notes():
    return crud.list_notes()


@app.post("/api/notes", response_model=NoteOut, status_code=201)
def add_note(note: NoteCreate):
    return crud.create_note(note.title, note.content)


@app.delete("/api/notes/{note_id}")
def remove_note(note_id: int):
    deleted = crud.delete_note(note_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"ok": True}


@app.post("/api/summarize", response_model=SummaryOut)
def summarize():
    notes = crud.list_notes()
    return SummaryOut(summary=summarize_notes(notes))
