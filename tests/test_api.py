"""API tests using FastAPI's TestClient (no network, no real server)."""

import pytest
from fastapi.testclient import TestClient

from app import crud
from app.database import init_db
from app.main import app

init_db()
client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_db():
    # Start every test with an empty notes table.
    for n in crud.list_notes():
        crud.delete_note(n["id"])
    yield


def test_create_and_list_note():
    resp = client.post(
        "/api/notes", json={"title": "Demo", "content": "Hello world."}
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "Demo"
    assert "id" in data

    listing = client.get("/api/notes").json()
    assert any(n["id"] == data["id"] for n in listing)


def test_delete_note():
    note_id = client.post(
        "/api/notes", json={"title": "X", "content": "y"}
    ).json()["id"]
    assert client.delete(f"/api/notes/{note_id}").status_code == 200
    assert client.get("/api/notes").json() == []


def test_delete_missing_returns_404():
    assert client.delete("/api/notes/999999").status_code == 404


def test_summarize_endpoint():
    client.post("/api/notes", json={"title": "Ideas", "content": "Build a notes app."})
    resp = client.post("/api/summarize")
    assert resp.status_code == 200
    assert "Ideas" in resp.json()["summary"]
