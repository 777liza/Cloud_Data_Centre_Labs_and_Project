from flask import Flask, request, render_template, url_for, session, redirect 
import os
from db import get_conn

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, password_hash, role FROM users WHERE email = %s",
                    (email,)
                )
                row = cur.fetchone()

        if not row:
            return render_template("login.html", msg="Invalid credentials", kind="danger")

        user_id, password_hash, role = row

        # временно без хешей (потому что в seed TEMP)
        if password != "student123" and password != "lecturer123" and password != "admin123":
            return render_template("login.html", msg="Invalid credentials", kind="danger")

        session["user"] = {
            "id": user_id,
            "email": email,
            "role": role
        }

        return redirect(url_for("upload_file"))

    return render_template("login.html")

@app.route("/upload", methods=["GET", "POST"])
def upload_file():
    msg = None
    kind = "success"

    if request.method == "POST":
        file = request.files.get("file")
        if not file or file.filename.strip() == "":
            msg = "Please choose a file before uploading."
            kind = "danger"
        else:
            safe_name = file.filename.replace("\\", "_").replace("/", "_")
            file_path = os.path.join(UPLOAD_FOLDER, safe_name)
            file.save(file_path)
            msg = f"Uploaded: {safe_name}"
            kind = "success"

    return render_template("upload.html", msg=msg, kind=kind)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)