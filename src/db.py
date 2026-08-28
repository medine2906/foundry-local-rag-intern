import json
import os
import sqlite3

from src import config


def get_connection(db_path: str = None) -> sqlite3.Connection:
    db_path = db_path or config.DB_PATH
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    return sqlite3.connect(db_path)


def init_db(db_path: str = None) -> None:
    conn = get_connection(db_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT NOT NULL,
                text TEXT NOT NULL,
                embedding TEXT NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def clear_chunks(db_path: str = None) -> None:
    conn = get_connection(db_path)
    try:
        conn.execute("DELETE FROM chunks")
        conn.commit()
    finally:
        conn.close()


def insert_chunk(source: str, text: str, embedding: list, db_path: str = None) -> None:
    conn = get_connection(db_path)
    try:
        conn.execute(
            "INSERT INTO chunks (source, text, embedding) VALUES (?, ?, ?)",
            (source, text, json.dumps(embedding)),
        )
        conn.commit()
    finally:
        conn.close()


def fetch_all_chunks(db_path: str = None) -> list:
    conn = get_connection(db_path)
    try:
        rows = conn.execute("SELECT source, text, embedding FROM chunks").fetchall()
    finally:
        conn.close()
    return [
        {"source": source, "text": text, "embedding": json.loads(embedding)}
        for source, text, embedding in rows
    ]


def count_chunks(db_path: str = None) -> int:
    conn = get_connection(db_path)
    try:
        return conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    finally:
        conn.close()
