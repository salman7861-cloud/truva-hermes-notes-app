// Truva Notes App frontend. Talks to the FastAPI backend via fetch().

const $ = (id) => document.getElementById(id);

const introModal = $("introModal");
const notesList = $("notesList");
const summaryPanel = $("summaryPanel");
const toastContainer = $("toastContainer");

/* ---------------- Onboarding modal ---------------- */
function openIntro() { introModal.classList.remove("hidden"); }
function closeIntro() { introModal.classList.add("hidden"); }

$("introClose").onclick = closeIntro;
$("helpBtn").onclick = openIntro;
introModal.onclick = (e) => { if (e.target === introModal) closeIntro(); };
document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeIntro(); });

/* ---------------- Toasts ---------------- */
function toast(message, kind = "ok") {
  const el = document.createElement("div");
  el.className = "toast " + kind;
  el.textContent = message;
  toastContainer.appendChild(el);
  setTimeout(() => el.remove(), 2600);
}

/* ---------------- Helpers ---------------- */
function escapeText(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

/* ---------------- Load + render notes ---------------- */
async function loadNotes() {
  const res = await fetch("/api/notes");
  const notes = await res.json();

  notesList.innerHTML = "";
  if (notes.length === 0) {
    notesList.innerHTML =
      '<li class="empty">No notes yet. Add your first note on the left ✨</li>';
    return;
  }

  notes.forEach((n) => {
    const li = document.createElement("li");
    li.className = "note";

    const title = document.createElement("h3");
    title.className = "note-title";
    title.textContent = n.title;

    const summary = document.createElement("div");
    summary.className = "note-summary";
    summary.innerHTML = "✨ <span>" + escapeText(n.summary) + "</span>";

    const body = document.createElement("p");
    body.className = "note-body";
    body.textContent = n.content;

    const meta = document.createElement("div");
    meta.className = "note-meta";
    const time = document.createElement("span");
    time.textContent = n.created_at;
    const del = document.createElement("button");
    del.className = "del";
    del.textContent = "Delete";
    del.onclick = () => deleteNote(n.id);
    meta.appendChild(time);
    meta.appendChild(del);

    li.appendChild(title);
    li.appendChild(summary);
    li.appendChild(body);
    li.appendChild(meta);
    notesList.appendChild(li);
  });
}

/* ---------------- Add note ---------------- */
async function addNote() {
  const title = $("title").value.trim();
  const content = $("content").value.trim();

  if (!title || !content) {
    toast("Please add both a title and a note.", "err");
    return;
  }

  const btn = $("addBtn");
  btn.disabled = true;
  btn.textContent = "Adding…";

  try {
    const res = await fetch("/api/notes", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, content }),
    });
    if (!res.ok) throw new Error("Server returned " + res.status);
    $("title").value = "";
    $("content").value = "";
    summaryPanel.hidden = true;
    await loadNotes();
    toast("Note added ✓");
    document.querySelector(".feed").scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (err) {
    toast("Could not add note: " + err.message, "err");
  } finally {
    btn.disabled = false;
    btn.textContent = "+ Add Note";
  }
}

/* ---------------- Delete note ---------------- */
async function deleteNote(id) {
  try {
    const res = await fetch("/api/notes/" + id, { method: "DELETE" });
    if (!res.ok) throw new Error("Not found");
    await loadNotes();
    toast("Note deleted");
  } catch (err) {
    toast("Could not delete note.", "err");
  }
}

/* ---------------- Summarize ---------------- */
function renderSummary(text) {
  const m = text.match(/(\d+)\s*note/);
  const w = text.match(/(\d+)\s*words/);
  let statsHtml = "";
  if (m) statsHtml += '<div class="stat"><b>' + m[1] + "</b>notes</div>";
  if (w) statsHtml += '<div class="stat"><b>' + w[1] + "</b>words</div>";
  $("summaryStats").innerHTML = statsHtml;
  $("summaryContent").textContent = text;
  summaryPanel.hidden = false;
  summaryPanel.scrollIntoView({ behavior: "smooth", block: "center" });
}

async function summarize() {
  const btn = $("summarizeBtn");
  btn.disabled = true;
  btn.textContent = "Summarizing…";
  try {
    const res = await fetch("/api/summarize", { method: "POST" });
    if (!res.ok) throw new Error("Server returned " + res.status);
    const data = await res.json();
    renderSummary(data.summary);
    toast("Summary ready ✨");
  } catch (err) {
    toast("Could not summarize: " + err.message, "err");
  } finally {
    btn.disabled = false;
    btn.textContent = "✨ Summarize My Notes";
  }
}

/* ---------------- Wire up ---------------- */
$("addBtn").onclick = addNote;
$("summarizeBtn").onclick = summarize;
loadNotes();
