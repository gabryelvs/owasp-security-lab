from fastapi import APIRouter, HTTPException

from app.db import get_connection

router = APIRouter()


@router.get("/users/{user_id}")
def get_user(user_id: int) -> dict:
    conn = get_connection()
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Not found")
    # VULNERABLE: serialises the whole row, leaking plaintext/MD5/bcrypt passwords.
    return dict(row)
