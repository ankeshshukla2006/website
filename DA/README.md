# Shayari Image Website

A simple personal website for storing and displaying your shayari as image posts.

## Structure

```text
shayari-website/
  backend/
    app.py              Flask API server
    db.py               Database connection helpers
    init_db.py          Creates the SQLite database
    requirements.txt    Backend dependencies
    uploads/            Uploaded shayari images
  database/
    schema.sql          Database table structure
    shayari.db          Created after running init_db.py
  frontend/
    index.html          Public gallery page
    admin.html          Upload/manage page
    assets/
      styles.css        Website styling
      app.js            Gallery JavaScript
      admin.js          Admin JavaScript
```

## Database Design

The website uses SQLite, which stores everything in one local file:

```text
database/shayari.db
```

The `shayari_posts` table stores:

- `id`: unique post id
- `title`: shayari image title
- `category`: feeling/type such as Love, Sad, Motivational
- `language`: Hindi, Urdu, English, Hinglish, etc.
- `image_filename`: uploaded image filename
- `description`: optional caption
- `created_at`: date and time when the post was added

Images are stored separately in:

```text
backend/uploads/
```

## Setup

Open PowerShell in this folder:

```powershell
cd "C:\Users\shukl\OneDrive\Desktop\OMI BOLEGA\shayari-website"
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
pip install -r backend\requirements.txt
```

Create the database:

```powershell
python backend\init_db.py
```

Run the backend:

```powershell
python backend\app.py
```

Then open the website:

- Public gallery: `http://127.0.0.1:5000/`
- Admin upload page: `http://127.0.0.1:5000/admin`

## How To Use

1. Go to `/admin`.
2. Add title, category, language, optional description, and choose your shayari image.
3. Submit the form.
4. Go to `/` and visitors can read your shayari images.

## Future Ideas

- Add login for admin.
- Add likes and comments.
- Add search by shayari text if you store OCR/text also.
- Deploy online using Render, Railway, PythonAnywhere, or a VPS.
