CREATE TABLE IF NOT EXISTS shayari_posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT NOT NULL DEFAULT 'General',
    language TEXT NOT NULL DEFAULT 'Hinglish',
    image_filename TEXT NOT NULL,
    description TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_shayari_posts_created_at
ON shayari_posts(created_at);

CREATE INDEX IF NOT EXISTS idx_shayari_posts_category
ON shayari_posts(category);
