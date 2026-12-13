from flask import Flask, render_template, request, redirect
import sqlite3
from pathlib import Path

app = Flask(__name__)

DATABASE = Path(__file__).resolve().parent / "students.db"


# Connect to database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create student table
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            matric_no TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL,
            programme TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# View and search students
@app.route("/")
def index():
    search = request.args.get("search", "")

    conn = get_db_connection()

    students = conn.execute("""
        SELECT * FROM students
        WHERE name LIKE ? OR matric_no LIKE ?
    """, ("%" + search + "%", "%" + search + "%")).fetchall()

    conn.close()

   

    return render_template("index.html", students=students, search=search)



# Add new student
@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"].strip()
    matric_no = request.form["matric_no"].strip()
    email = request.form["email"].strip()
    programme = request.form["programme"].strip()

    if not all([name, matric_no, email, programme]):
        return "Please fill in all fields.", 400

    conn = get_db_connection()

    try:
        conn.execute("""
            INSERT INTO students (name, matric_no, email, programme)
            VALUES (?, ?, ?, ?)
        """, (name, matric_no, email, programme))

        conn.commit()

    except sqlite3.IntegrityError:
        return "Matric number already exists.", 400

    finally:
        conn.close()

    return redirect("/")

# Update student information
@app.route("/update/<int:id>", methods=["POST"])
def update_student(id):
    name = request.form["name"].strip()
    matric_no = request.form["matric_no"].strip()
    email = request.form["email"].strip()
    programme = request.form["programme"].strip()

    if not all([name, matric_no, email, programme]):
        return "Please fill in all fields.", 400

    conn = get_db_connection()

    try:
        conn.execute("""
            UPDATE students
            SET name = ?, matric_no = ?, email = ?, programme = ?
            WHERE id = ?
        """, (name, matric_no, email, programme, id))

        conn.commit()

    except sqlite3.IntegrityError:
        return "Matric number already exists.", 400

    finally:
        conn.close()

    return redirect("/")


# Delete student
@app.route("/delete/<int:id>", methods=["POST"])
def delete_student(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM students WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")


# Run application
if __name__ == "__main__":
    init_db()
    app.run()
