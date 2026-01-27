from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("students.db")

@app.route("/")
def index():
    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT * FROM student")
    data = cur.fetchall()
    con.close()
    return render_template("index.html", students=data)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        course = request.form["course"]

        con = get_db()
        cur = con.cursor()
        cur.execute("INSERT INTO student (name, course) VALUES (?, ?)", (name, course))
        con.commit()
        con.close()

        return redirect("/")
    return render_template("add.html")

if __name__ == "__main__":
    app.run(debug=True)
