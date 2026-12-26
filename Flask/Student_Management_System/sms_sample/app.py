from flask import Flask, render_template, request, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("students.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL CHECK(age > 0),
                department TEXT NOT NULL,
                gender TEXT NOT NULL
            )
        """)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/students", methods=["GET", "POST"])
def students():
    if request.method == "GET":
        with get_db() as db:
            rows = db.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
        return jsonify([dict(row) for row in rows])

    data = request.get_json(silent=True) or {}
    error = validate(data)
    if error:
        return jsonify({"detail": error}), 400
    with get_db() as db:
        cur = db.execute(
            "INSERT INTO students(name, age, department, gender) VALUES (?, ?, ?, ?)",
            (data["name"].strip(), int(data["age"]), data["department"].strip(), data["gender"])
        )
        row = db.execute("SELECT * FROM students WHERE id = ?", (cur.lastrowid,)).fetchone()
    return jsonify(dict(row)), 201

@app.route("/api/students/<int:student_id>", methods=["PUT", "DELETE"])
def student_detail(student_id):
    with get_db() as db:
        existing = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        if not existing:
            return jsonify({"detail": "Student not found"}), 404

        if request.method == "DELETE":
            db.execute("DELETE FROM students WHERE id = ?", (student_id,))
            return jsonify({"message": "Student deleted successfully"})

        data = request.get_json(silent=True) or {}
        error = validate(data)
        if error:
            return jsonify({"detail": error}), 400
        db.execute("""
            UPDATE students SET name=?, age=?, department=?, gender=? WHERE id=?
        """, (data["name"].strip(), int(data["age"]), data["department"].strip(), data["gender"], student_id))
        row = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    return jsonify(dict(row))

def validate(data):
    for field in ("name", "department", "gender"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            return f"{field.capitalize()} is required."
    try:
        age = int(data.get("age"))
        if age < 1 or age > 120:
            return "Enter an age between 1 and 120."
    except (TypeError, ValueError):
        return "Enter a valid age."
    if data["gender"] not in ("Male", "Female", "Other", "Prefer not to say"):
        return "Choose a valid gender."
    return None

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5001, debug=True)

init_db()
