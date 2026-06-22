from fastapi import APIRouter, Header, HTTPException

from app.db import get_connection

router = APIRouter()


@router.get("/notes/{note_id}")
def get_note(note_id: int, x_user_id: int = Header(...)) -> dict:
    conn = get_connection()
    row = conn.execute(
        "SELECT id, owner_id, title, body FROM notes WHERE id = ?", (note_id,)
    ).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Not found")
    # VULNERABLE: returns the note regardless of who owns it (IDOR).
    return dict(row)
