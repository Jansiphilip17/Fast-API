// Load all notes on page load
window.onload = getNotes;

// Fetch & Display Notes
async function getNotes() {
    const res = await fetch("/notes");
    const notes = await res.json();

    const tbody = document.querySelector("#notesTable tbody");
    tbody.innerHTML = "";

    notes.forEach(note => {
        tbody.innerHTML += `
            <tr>
                <td>${note.id}</td>
                <td>${note.title}</td>
                <td>${note.content}</td>
                <td>
                    <button onclick="editNote(${note.id})">Edit</button>
                    <button onclick="deleteNote(${note.id})">Delete</button>
                </td>
            </tr>
        `;
    });
}

// Add Note
async function addNote() {
    const title = document.getElementById("title").value;
    const content = document.getElementById("content").value;

    await fetch("/notes", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ title, content })
    });

    getNotes();
}

// Edit Note (simple prompt)
async function editNote(id) {
    const title = prompt("New Title:");
    const content = prompt("New Content:");

    await fetch(`/notes/${id}`, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ title, content })
    });

    getNotes();
}

// Delete Note
async function deleteNote(id) {
    await fetch(`/notes/${id}`, { method: "DELETE" });
    getNotes();
}
