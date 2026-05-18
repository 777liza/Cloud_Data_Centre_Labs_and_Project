import os
import uuid
from functools import wraps

import boto3
from flask import Flask, request, render_template, url_for, session, redirect
from werkzeug.utils import secure_filename
from psycopg.types.json import Json

from db import get_conn

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev_only_change_me")
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"pdf", "docx", "doc", "txt", "zip", "png", "jpg", "jpeg"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped_view


def get_file_size(file_storage):
    file_storage.stream.seek(0, os.SEEK_END)
    size = file_storage.stream.tell()
    file_storage.stream.seek(0)
    return size


def save_file(file_storage, original_filename):
    storage_backend = os.getenv("STORAGE_BACKEND", "local").lower()

    safe_name = secure_filename(original_filename)
    if not safe_name:
        safe_name = "uploaded_file"

    unique_name = f"{uuid.uuid4()}_{safe_name}"

    if storage_backend == "s3":
        bucket = os.getenv("S3_BUCKET")
        region = os.getenv("AWS_REGION", "eu-west-1")

        if not bucket:
            raise RuntimeError("S3_BUCKET is not set")

        key = f"uploads/{unique_name}"
        s3 = boto3.client("s3", region_name=region)

        s3.upload_fileobj(
            file_storage,
            bucket,
            key,
            ExtraArgs={
                "ContentType": file_storage.content_type or "application/octet-stream"
            }
        )

        return "s3", key

    file_path = os.path.join(UPLOAD_FOLDER, unique_name)
    file_storage.save(file_path)

    return "local", unique_name


def write_audit_log(user_id, action, meta):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO audit_log (user_id, action, meta)
                VALUES (%s, %s, %s)
                """,
                (user_id, action, Json(meta))
            )
        conn.commit()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT id, email, role
                    FROM users
                    WHERE email = %s
                    AND password_hash = crypt(%s, password_hash)
                    """,
                    (email, password)
                )
                row = cur.fetchone()

        if not row:
            return render_template("login.html", msg="Invalid credentials", kind="danger")

        session["user"] = {
            "id": str(row["id"]),
            "email": row["email"],
            "role": row["role"]
        }

        write_audit_log(
            str(row["id"]),
            "LOGIN_SUCCESS",
            {"email": row["email"], "role": row["role"]}
        )

        return redirect(url_for("upload_file"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/upload", methods=["GET", "POST"])
@login_required
def upload_file():
    msg = None
    kind = "success"

    if request.method == "POST":
        project_title = request.form.get("project_title", "").strip()
        file = request.files.get("file")

        if not project_title:
            msg = "Please enter a project title."
            kind = "danger"
        elif not file or file.filename.strip() == "":
            msg = "Please choose a file before uploading."
            kind = "danger"
        elif not allowed_file(file.filename):
            msg = "File type is not allowed. Please upload pdf, docx, doc, txt, zip, png, jpg or jpeg."
            kind = "danger"
        else:
            original_filename = file.filename
            content_type = file.content_type
            size_bytes = get_file_size(file)

            storage, stored_key = save_file(file, original_filename)
            user_id = session["user"]["id"]

            with get_conn() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        INSERT INTO uploads
                        (user_id, project_title, original_filename, stored_key, storage, content_type, size_bytes)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                        RETURNING id
                        """,
                        (
                            user_id,
                            project_title,
                            original_filename,
                            stored_key,
                            storage,
                            content_type,
                            size_bytes
                        )
                    )
                    upload_row = cur.fetchone()
                conn.commit()

            write_audit_log(
                user_id,
                "FILE_UPLOAD",
                {
                    "upload_id": str(upload_row["id"]),
                    "project_title": project_title,
                    "original_filename": original_filename,
                    "stored_key": stored_key,
                    "storage": storage,
                    "size_bytes": size_bytes,
                    "content_type": content_type
                }
            )

            msg = f"Uploaded successfully: {original_filename}"
            kind = "success"

    return render_template("upload.html", msg=msg, kind=kind)


@app.route("/submissions")
@login_required
def submissions():
    user = session["user"]

    with get_conn() as conn:
        with conn.cursor() as cur:
            if user["role"] in ("lecturer", "admin"):
                cur.execute(
                    """
                    SELECT up.id, u.email, up.project_title, up.original_filename, up.storage,
                           up.stored_key, up.content_type, up.size_bytes, up.status, up.created_at
                    FROM uploads up
                    JOIN users u ON up.user_id = u.id
                    ORDER BY up.created_at DESC
                    """
                )
            else:
                cur.execute(
                    """
                    SELECT up.id, u.email, up.project_title, up.original_filename, up.storage,
                           up.stored_key, up.content_type, up.size_bytes, up.status, up.created_at
                    FROM uploads up
                    JOIN users u ON up.user_id = u.id
                    WHERE up.user_id = %s
                    ORDER BY up.created_at DESC
                    """,
                    (user["id"],)
                )

            rows = cur.fetchall()

    write_audit_log(
        user["id"],
        "VIEW_SUBMISSIONS",
        {"role": user["role"]}
    )

    return render_template("submissions.html", uploads=rows)


@app.route("/uploads/<upload_id>/status", methods=["POST"])
@login_required
def update_upload_status(upload_id):
    user = session["user"]

    if user["role"] not in ("lecturer", "admin"):
        return redirect(url_for("submissions"))

    new_status = request.form.get("status")

    if new_status not in ("submitted", "reviewed", "rejected"):
        return redirect(url_for("submissions"))

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE uploads
                SET status = %s
                WHERE id = %s
                RETURNING id, project_title, original_filename
                """,
                (new_status, upload_id)
            )
            updated = cur.fetchone()
        conn.commit()

    if updated:
        write_audit_log(
            user["id"],
            "UPDATE_SUBMISSION_STATUS",
            {
                "upload_id": str(updated["id"]),
                "project_title": updated["project_title"],
                "original_filename": updated["original_filename"],
                "new_status": new_status,
                "updated_by_role": user["role"]
            }
        )

    return redirect(url_for("submissions"))


@app.errorhandler(413)
def file_too_large(error):
    return render_template(
        "upload.html",
        msg="The uploaded file is too large. Maximum file size is 16 MB.",
        kind="danger"
    ), 413

@app.route("/health")
def health():
    db_status = "unknown"

    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1 AS ok")
                cur.fetchone()
        db_status = "connected"
    except Exception:
        db_status = "error"

    return {
        "status": "ok" if db_status == "connected" else "degraded",
        "database": db_status,
        "storage_backend": os.getenv("STORAGE_BACKEND", "local"),
        "service": "cloud-submission-system"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)