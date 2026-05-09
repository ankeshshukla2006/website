from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent))

from db import BASE_DIR, init_schema


UPLOAD_DIR = BASE_DIR / "backend" / "uploads"


def init_database():
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    init_schema()

    print(f"Database created at: {BASE_DIR / 'database' / 'shayari.db'}")
    print(f"Upload folder ready at: {UPLOAD_DIR}")


if __name__ == "__main__":
    init_database()
