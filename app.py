from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

# ----------- DB Helper ----------- #
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# ----------- Create Table ----------- #
def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)
    conn.commit()

init_db()


# ----------- Routes ----------- #
@app.route("/")
def home():
    return render_template("index.html")

# Create Note
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json
    conn = get_db()
    conn.execute("INSERT INTO notes (title, content) VALUES (?, ?)",
                 (data["title"], data["content"]))
    conn.commit()
    return jsonify({"message": "Note added successfully"}), 201

# Get All Notes
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db()
    notes = conn.execute("SELECT * FROM notes").fetchall()
    return jsonify([dict(row) for row in notes])

# Update Note
@app.route("/notes/<int:id>", methods=["PUT"])
def update_note(id):
    data = request.json
    conn = get_db()
    conn.execute("UPDATE notes SET title=?, content=? WHERE id=?",
                 (data["title"], data["content"], id))
    conn.commit()
    return jsonify({"message": "Note updated"})

# Delete Note
@app.route("/notes/<int:id>", methods=["DELETE"])
def delete_note(id):
    conn = get_db()
    conn.execute("DELETE FROM notes WHERE id=?", (id,))
    conn.commit()
    return jsonify({"message": "Note deleted"})

if __name__ == "__main__":
    app.run(debug=True)
