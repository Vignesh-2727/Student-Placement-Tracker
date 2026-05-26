from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        role TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    if request.method == "POST":

        company = request.form["company"]
        role = request.form["role"]
        status = request.form["status"]

        cursor.execute("""
        INSERT INTO applications
        (company, role, status)
        VALUES (?, ?, ?)
        """, (company, role, status))

        conn.commit()

    cursor.execute("SELECT * FROM applications")
    data = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        applications=data
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)