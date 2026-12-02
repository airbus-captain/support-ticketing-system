from flask import Flask, render_template, request, session, redirect
import sqlite3
from werkzeug.security import generate_password_hash , check_password_hash

app =Flask(__name__)
app.secret_key = "your-secret-key-here"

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

    connection.execute (""" 
         CREATE TABLE IF NOT EXISTS tickets(
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL ,
            priority TEXT NOT NULL,
            status TEXT NOT NULL,
            created_by INTEGER NOT NULL REFERENCES Users(id),
            created_at TEXT)
        
                        
              """) 
   
    columns = connection.execute(
        "PRAGMA table_info(tickets)"
    ).fetchall()
    
    if not any(column[1]== "description" for column in columns):
        connection.execute(""" ALTER TABLE tickets 
                       ADD COLUMN description TEXT DEFAULT ''
         """)
    connection.commit()
    connection.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    
    if request.method == "POST" :
        email= request.form.get("email")
        password = request.form.get("password")
    
        connection = create_db_connection()
        user = connection.execute(
        "SELECT * FROM users WHERE email=?" , (email,)
        ).fetchone()
        
        connection.close()
        
        if user and check_password_hash(user["password"], password):
           session["user_id"] = user["id"]
           return redirect("/dashboard")
        else: print("Login failed. Email or password is incorrect")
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

@app.route("/dashboard")



def dashboard():
    if "user_id" in session:
        connection = create_db_connection()
        user = connection.execute(
                "SELECT * FROM users WHERE id=?", (session["user_id"],)
            ).fetchone()
        connection.close()
        return render_template("dashboard.html", user=user)
    else:
        return redirect("/login")
    
@app.route("/create_ticket", methods=["GET", "POST"] )

def create_ticket():
    if request.method == "POST":
        ticket_title=request.form.get("ticket_title")
        description=request.form.get("description")
        priority_level= request.form.get("priority_level")
        
        connection=create_db_connection()
        connection.execute(" INSERT INTO tickets (ticket_title, description, priority_level VALUES (?,?,?)", (ticket_title, description,priority_level))
        
        connection.commit()
        connection.close()
        
    return render_template("create_ticket.html")


        
    
        

    
@app.route("/logout")

def logout ():
    session.clear()
    return redirect("/login")
       
        

if __name__ =="__main__":
    init_db()
    app.run(debug=True)


