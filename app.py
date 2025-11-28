from flask import Flask, render_template, request, redirect, session
import json, os

app = Flask(__name__)
app.secret_key = "mysecretkey"

DATA_FILE = "data.json"

def read_data():
    if not os.path.exists(DATA_FILE):
        return {"users": [], "history": []}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return {"users": [], "history": []}

def write_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        data = read_data()
        uname = request.form["username"]
        pwd = request.form["password"]
        for u in data["users"]:
            if u["username"] == uname:
                return "User already exist"
        data["users"].append({"username": uname, "password": pwd})
        write_data(data)
        return redirect("/user_login")
    return render_template("user_register.html")

@app.route("/user_login", methods=["GET","POST"])
def user_login():
    if request.method == "POST":
        data = read_data()
        uname = request.form["username"]
        pwd = request.form["password"]
        for u in data["users"]:
            if u["username"] == uname and u["password"] == pwd:
                session["user"] = uname
                return redirect("/user_home")
        return "Invalid Login"
    return render_template("user_login.html")

@app.route("/admin_login", methods=["GET","POST"])
def admin_login():
    if request.method == "POST":
        uname = request.form["username"]
        pwd = request.form["password"]
        if uname == "admin" and pwd == "admin123":
            session["admin"] = "admin"
            return redirect("/admin_home")
        return "Admin Login Failed"
    return render_template("admin_login.html")

@app.route("/user_home")
def user_home():
    if "user" not in session:
        return redirect("/user_login")
    return "<h2>Welcome User</h2><a href='/logout'>Logout</a>"

@app.route("/admin_home")
def admin_home():
    if "admin" not in session:
        return redirect("/admin_login")
    return "<h2>Welcome Admin</h2><a href='/logout'>Logout</a>"

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
if __name__ == "__main__":
    app.run(debug=True)

