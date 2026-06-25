from flask import Flask, request, redirect, session, render_template_string

app = Flask(__name__)
app.secret_key = "demo-secret-key"

USERNAME = "admin"
PASSWORD = "1234"


login_page = """
<h2>Login</h2>

<form method="POST">
  <label>Username:</label><br>
  <input type="text" name="username"><br><br>

  <label>Password:</label><br>
  <input type="password" name="password"><br><br>

  <button type="submit">Login</button>
</form>

<p style="color:red;">{{ error }}</p>
"""


home_page = """
<h2>Home Page</h2>

<p>ยินดีต้อนรับ {{ username }}</p>
<p>นี่คือหน้า Home หลังจาก Login สำเร็จ</p>

<a href="/logout">Logout</a>
"""


@app.route("/", methods=["GET", "POST"])
def login():
    error = ""

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            session["username"] = username
            return redirect("/home")
        else:
            error = "Username หรือ Password ไม่ถูกต้อง"

    return render_template_string(login_page, error=error)


@app.route("/home")
def home():
    if "username" not in session:
        return redirect("/")

    return render_template_string(
        home_page,
        username=session["username"]
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)