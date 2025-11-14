Project overview

This is a simple Notes app that supports Create, Read, Update, Delete (CRUD) operations via a REST API built with Flask, storing data in SQLite, and a minimal frontend using HTML/CSS/vanilla JS that uses fetch() to call the API.

Project structure (what each item is for)
notes-app/
├── app.py                # Flask application (backend + API)
├── database.db           # SQLite database file (created automatically)
├── templates/
│   └── index.html        # Frontend HTML (rendered by Flask)
└── static/
    ├── style.css         # CSS for layout / responsiveness
    └── script.js         # Frontend JS: fetch() calls + DOM updates

App lifecycle summary

Here is the entire flow in simple steps:

    User opens page

    Frontend requests notes from backend

    Backend sends notes

    Frontend displays them

    User adds/edits/deletes

    Frontend sends API request to backend

    Backend updates SQLite database

    Frontend refreshes notes list

    UI stays in sync with database