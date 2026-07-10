// Truva Notes App frontend. Talks to the FastAPI backend via fetch().

const notesList = document.getElementById("notesList");
const summaryBox = document.getElementById("summary");

async function loadNotes() {
  const res = await fetch("/api/notes");
  const notes = await res.json();
  notesList.innerHTML = "";

  if (notes.length === 0) {
    notesList.innerHTML = "<li><em>No notes yet.</em></li>";
    return;
  }

  notes.forEach((n) => {
    const li = document.createElement("li");

    const body = document.createElement("div");
    body.innerHTML =
      "<strong>" + escapeHtml(n.title) + "</strong>" +
      "<div>" + escapeHtml(n.content) + "</div>" +
      '<div class="meta">' + escapeHtml(n.created_at) + "</div>";

    const del = document.createElement("button");
    del.className = "del";
    del.textContent = "Delete";
    del.onclick = () => deleteNote(n.id);

    li.appendChild(body);
    li.appendChild(del);
    notesList.appendChild(li);
  });
}

async function addNote() {
  const title = document.getElementById("title").value.trim();
  const content = document.getElementById("content").value.trim();

  if (!title || !content) {
    alert("Please enter both a title and content.");
    return;
  }

  await fetch("/api/notes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, content }),
  });

  document.getElementById("title").value = "";
  document.getElementById("content").value = "";
  summaryBox.hidden = true;
  loadNotes();
}

async function deleteNote(id) {
  await fetch("/api/notes/" + id, { method: "DELETE" });
  loadNotes();
}

async function summarize() {
  const res = await fetch("/api/summarize", { method: "POST" });
  const data = await res.json();
  summaryBox.textContent = data.summary;
  summaryBox.hidden = false;
}

// Stop note text from injecting HTML into the page.
function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

document.getElementById("addBtn").onclick = addNote;
document.getElementById("summarizeBtn").onclick = summarize;
loadNotes();
