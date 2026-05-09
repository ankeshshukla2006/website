import os
from pathlib import Path
from uuid import uuid4

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename

from db import BASE_DIR, get_connection, init_schema, row_to_dict


FRONTEND_DIR = BASE_DIR / "frontend"
UPLOAD_DIR = BASE_DIR / "backend" / "uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
CORS(app)
init_schema()


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def post_with_image_url(post):
    data = row_to_dict(post)
    data["image_url"] = f"/uploads/{data['image_filename']}"
    return data


@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/admin")
def admin():
    return send_from_directory(FRONTEND_DIR, "admin.html")


@app.get("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_DIR, filename)


@app.get("/api/posts")
def get_posts():
    category = request.args.get("category", "").strip()
    search = request.args.get("search", "").strip()

    query = "SELECT * FROM shayari_posts"
    filters = []
    values = []

    if category:
        filters.append("category = ?")
        values.append(category)

    if search:
        filters.append("(title LIKE ? OR description LIKE ?)")
        values.extend([f"%{search}%", f"%{search}%"])

    if filters:
        query += " WHERE " + " AND ".join(filters)

    query += " ORDER BY datetime(created_at) DESC, id DESC"

    with get_connection() as connection:
        posts = connection.execute(query, values).fetchall()

    return jsonify([post_with_image_url(post) for post in posts])


@app.get("/api/categories")
def get_categories():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT DISTINCT category FROM shayari_posts ORDER BY category"
        ).fetchall()

    return jsonify([row["category"] for row in rows])


@app.post("/api/posts")
def create_post():
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "General").strip() or "General"
    language = request.form.get("language", "Hinglish").strip() or "Hinglish"
    description = request.form.get("description", "").strip()
    image = request.files.get("image")

    if not title:
        return jsonify({"error": "Title is required."}), 400

    if image is None or image.filename == "":
        return jsonify({"error": "Image is required."}), 400

    if not allowed_file(image.filename):
        return jsonify({"error": "Only PNG, JPG, JPEG, WEBP, and GIF images are allowed."}), 400

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = secure_filename(image.filename)
    extension = safe_name.rsplit(".", 1)[1].lower()
    stored_filename = f"{uuid4().hex}.{extension}"
    image.save(UPLOAD_DIR / stored_filename)

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO shayari_posts
                (title, category, language, image_filename, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            (title, category, language, stored_filename, description),
        )
        connection.commit()
        post = connection.execute(
            "SELECT * FROM shayari_posts WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

    return jsonify(post_with_image_url(post)), 201


@app.delete("/api/posts/<int:post_id>")
def delete_post(post_id):
    with get_connection() as connection:
        post = connection.execute(
            "SELECT * FROM shayari_posts WHERE id = ?",
            (post_id,),
        ).fetchone()

        if post is None:
            return jsonify({"error": "Post not found."}), 404

        connection.execute("DELETE FROM shayari_posts WHERE id = ?", (post_id,))
        connection.commit()

    image_path = UPLOAD_DIR / post["image_filename"]
    if image_path.exists():
        image_path.unlink()

    return jsonify({"message": "Post deleted successfully."})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
