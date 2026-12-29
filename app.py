from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "student-marks-project"

DB_PATH = Path(__file__).parent / "students.db"


def connect_db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def create_table():
    with connect_db() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                subject1 INTEGER NOT NULL,
                subject2 INTEGER NOT NULL,
                subject3 INTEGER NOT NULL,
                subject4 INTEGER NOT NULL,
                subject5 INTEGER NOT NULL,
                total INTEGER NOT NULL,
                percentage REAL NOT NULL,
                result TEXT NOT NULL,
                grade TEXT NOT NULL
            )
        """)


def calculate_grade(marks, percentage):
    if min(marks) < 40:
        return "Fail", "Fail"
    elif percentage >= 90:
        return "Pass", "A+"
    elif percentage >= 80:
        return "Pass", "A"
    elif percentage >= 70:
        return "Pass", "B"
    elif percentage >= 60:
        return "Pass", "C"
    else:
        return "Pass", "D"


@app.route("/")
def home():
    with connect_db() as con:
        students = con.execute(
            "SELECT * FROM students ORDER BY id DESC"
        ).fetchall()

    passed = sum(1 for s in students if s["result"] == "Pass")

    return render_template(
        "index.html",
        students=students,
        passed=passed,
        failed=len(students) - passed
    )


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()

    try:
        marks = [
            int(request.form[f"subject{i}"])
            for i in range(1, 6)
        ]
    except (ValueError, KeyError):
        flash("Enter valid whole-number marks.")
        return redirect(url_for("home"))

    if not name or any(m < 0 or m > 100 for m in marks):
        flash("Enter a name and marks between 0 and 100.")
        return redirect(url_for("home"))

    total = sum(marks)
    percentage = total / 500 * 100
    result, grade = calculate_grade(marks, percentage)

    with connect_db() as con:
        con.execute("""
            INSERT INTO students
            (name, subject1, subject2, subject3,
             subject4, subject5, total, percentage,
             result, grade)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, *marks, total, percentage, result, grade))

    flash("Student result saved successfully!")
    return redirect(url_for("home"))


@app.route("/delete/<int:id>", methods=["POST"])
def delete_student(id):
    with connect_db() as con:
        con.execute(
            "DELETE FROM students WHERE id = ?", (id,)
        )

    flash("Student result deleted.")
    return redirect(url_for("home"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)