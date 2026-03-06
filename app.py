
from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

def connect_db():
    return sqlite3.connect("users.db")

@app.route('/')
def login():
    return render_template("login.html")

@app.route('/signup')
def signup():
    return render_template("signup.html")

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']

    con = connect_db()
    cur = con.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT)")
    cur.execute("INSERT INTO users(username,password) VALUES(?,?)",(username,password))

    con.commit()
    con.close()

    return redirect('/')

@app.route('/login', methods=['POST'])
def login_user():
    username = request.form['username']
    password = request.form['password']

    con = connect_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username,password))
    user = cur.fetchone()

    if user:
        session['user'] = username
        return redirect('/dashboard')
    else:
        return "Invalid Login"

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template("dashboard.html", user=session['user'])
    return redirect('/')

@app.route('/logout')
def logout():
    session.pop('user',None)
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
