"""Unit tests for the local summarizer (pure function, no DB needed)."""

from app.ai_summary import summarize_notes


def test_empty_summary():
    assert summarize_notes([]) == "You have no notes yet. Add a note to see a summary."


def test_summary_contains_title_and_bullet():
    notes = [{"title": "Ideas", "content": "Build a notes app. Ship it fast."}]
    out = summarize_notes(notes)
    assert "Ideas" in out
    assert "Build a notes app." in out
    assert "1 note" in out


def test_summary_counts_multiple_notes():
    notes = [
        {"title": "One", "content": "First idea."},
        {"title": "Two", "content": "Second idea."},
    ]
    out = summarize_notes(notes)
    assert "2 note" in out
    assert "One" in out and "Two" in out
