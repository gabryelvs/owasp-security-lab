import hashlib
import sqlite3
from pathlib import Path

import bcrypt

DB_PATH = Path(__file__).resolve().parent.parent / "lab.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    conn.executescript(
        """
        DROP TABLE IF EXISTS users;
        DROP TABLE IF EXISTS notes;
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password_plain TEXT,
            password_md5 TEXT,
            password_bcrypt TEXT,
            is_admin INTEGER DEFAULT 0
        );
        CREATE TABLE notes (
            id INTEGER PRIMARY KEY,
            owner_id INTEGER,
            title TEXT,
            body TEXT
        );
        """
    )
    _seed(conn)
    conn.commit()
    conn.close()


def _seed(conn: sqlite3.Connection) -> None:
    users = [("alice", "alicepw", 0), ("bob", "bobpw", 0), ("admin", "admin", 1)]
    for username, pw, is_admin in users:
        md5 = hashlib.md5(pw.encode()).hexdigest()
        bcrypt_hash = bcrypt.hashpw(pw.encode(), bcrypt.gensalt()).decode()
        conn.execute(
            "INSERT INTO users (username, password_plain, password_md5, password_bcrypt, is_admin)"
            " VALUES (?, ?, ?, ?, ?)",
            (username, pw, md5, bcrypt_hash, is_admin),
        )
    conn.execute(
        "INSERT INTO notes (owner_id, title, body) VALUES (?, ?, ?)",
        (1, "Alice secret", "alice private note"),
    )
    conn.execute(
        "INSERT INTO notes (owner_id, title, body) VALUES (?, ?, ?)",
        (2, "Bob secret", "bob private note"),
    )
