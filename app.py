from flask import Flask, render_template, request

app =Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    
    if request.method =="POST":
        
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        
        print("Username:", username)
        print("Email:", email)
        print("Password:", password)
        
        return "Registration Received"
        
    return render_template("register.html")

if __name__ =="__main__":
    app.run(debug=True)


