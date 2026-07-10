"""Local, rule-based 'AI' summarizer.

This mimics what an LLM would do (surface the key points of a set of
notes) but runs entirely on the machine with no external API call.
Great for explaining the concept in a demo before wiring in a real model.
"""


def _first_sentence(text: str, max_chars: int = 140) -> str:
    text = (text or "").strip()
    if not text:
        return "(empty note)"
    # Split on the first sentence-ending punctuation.
    for i, ch in enumerate(text):
        if ch in ".!?":
            sentence = text[: i + 1].strip()
            if sentence:
                return sentence
    # No sentence punctuation: fall back to the first few words.
    if len(text) > max_chars:
        return text[:max_chars].strip() + "..."
    return text


def summarize_one(text: str) -> str:
    """Short, AI-style one-line summary of a single note."""
    return _first_sentence(text)


def summarize_notes(notes: list[dict]) -> str:
    if not notes:
        return "You have no notes yet. Add a note to see a summary."

    total_words = sum(
        len((n.get("content") or "").split()) + len((n.get("title") or "").split())
        for n in notes
    )

    lines = [
        f"You have {len(notes)} note(s) with about {total_words} words total.",
        "",
        "Key points:",
    ]
    for n in notes:
        title = n.get("title") or "(untitled)"
        snippet = _first_sentence(n.get("content") or "")
        lines.append(f"  - {title}: {snippet}")

    return "\n".join(lines)
