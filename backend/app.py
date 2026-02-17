from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DB_NAME = "database.db"


# ---------- DATABASE ----------
def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


create_table()


# ---------- CREATE ----------
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO students (name, email, phone, course) VALUES (?, ?, ?, ?)",
        (data['name'], data['email'], data['phone'], data['course'])
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Student added successfully"})


# ---------- READ ----------
@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return jsonify([dict(row) for row in students])


# ---------- UPDATE ----------
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json
    conn = get_db_connection()
    conn.execute(
        "UPDATE students SET name=?, email=?, phone=?, course=? WHERE id=?",
        (data['name'], data['email'], data['phone'], data['course'], id)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Student updated"})


# ---------- DELETE ----------
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Student deleted"})


# ---------- RUN ----------
if __name__ == '__main__':
    app.run(debug=True)