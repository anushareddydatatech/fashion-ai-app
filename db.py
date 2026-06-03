import sqlite3
import json

DB_NAME = "fashion.db"


def connect():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_path TEXT,
            description TEXT,
            garment_type TEXT,
            style TEXT,
            material TEXT,
            color_palette TEXT,
            pattern TEXT,
            season TEXT,
            occasion TEXT,
            consumer_profile TEXT,
            trend_notes TEXT,
            location_context TEXT,
            designer_tags TEXT DEFAULT '',
            designer_notes TEXT DEFAULT ''
        )
    """)

    conn.commit()
    conn.close()


def save_image(image_path, data):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO images (
            image_path, description, garment_type, style, material,
            color_palette, pattern, season, occasion, consumer_profile,
            trend_notes, location_context
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        image_path,
        data.get("description", ""),
        data.get("garment_type", ""),
        data.get("style", ""),
        data.get("material", ""),
        json.dumps(data.get("color_palette", [])),
        data.get("pattern", ""),
        data.get("season", ""),
        data.get("occasion", ""),
        data.get("consumer_profile", ""),
        data.get("trend_notes", ""),
        data.get("location_context", "")
    ))

    conn.commit()
    conn.close()


def get_images():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM images ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows


def update_notes(image_id, tags, notes):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE images
        SET designer_tags = ?, designer_notes = ?
        WHERE id = ?
    """, (tags, notes, image_id))

    conn.commit()
    conn.close()