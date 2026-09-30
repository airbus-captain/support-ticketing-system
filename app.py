from flask import Flask, render_template, request
import sqlite3
from werkzeug.security import generate_password_hash , check_password_hash

app =Flask(__name__)

def create_db_connection():
    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    connection = create_db_connection()
    
    connection.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL,
            password TEXT NOT NULL
        )
                       """)
    connection.commit()
    connection.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    
    if request.method =="POST":
        email = request.form.get("email")
        password =request.form.get("password")
        
    return render_template("login.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    
    if request.method =="POST":
    
        email = request.form.get("email")
        password = request.form.get("password")
        username = request.form.get("username")
        
        hashed_password = generate_password_hash(password)
        connection = create_db_connection()
        connection.execute("SELECT * FROM users ")
        
        connection = create_db_connection()
        connection.execute(
            "INSERT INTO users (username, email, password) VALUES (?,?,?)",(username, email, hashed_password)
        )
        
        connection.commit()
        connection.close()
        
        return f"Hello {username} ,  your registration was successful"
        
    return render_template("register.html")

if __name__ =="__main__":
    init_db()
    app.run(debug=True)


