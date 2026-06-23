from fastapi import APIRouter
from pydantic import BaseModel

from app.db import get_connection

router = APIRouter()


class Login(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(data: Login) -> dict:
    conn = get_connection()
    # This module isolates the INJECTION fix only (bound parameters); it still
    # compares against password_plain for brevity. Correct password storage
    # (bcrypt) and redaction are demonstrated in the A02 module.
    # FIX: bound parameters — user input can never alter the query structure.
    row = conn.execute(
        "SELECT id, username FROM users WHERE username = ? AND password_plain = ?",
        (data.username, data.password),
    ).fetchone()
    conn.close()
    if row:
        return {"authenticated": True, "user": row["username"]}
    return {"authenticated": False, "user": None}
