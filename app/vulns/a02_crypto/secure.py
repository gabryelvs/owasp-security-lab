from fastapi import APIRouter, HTTPException

from app.db import get_connection

router = APIRouter()


@router.get("/users/{user_id}")
def get_user(user_id: int) -> dict:
    conn = get_connection()
    row = conn.execute(
        "SELECT id, username, is_admin FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Not found")
    # FIX: return only non-sensitive fields. Passwords are stored as bcrypt
    # hashes (see app/db.py) and never leave the database.
    return {"id": row["id"], "username": row["username"], "is_admin": bool(row["is_admin"])}
