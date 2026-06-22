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
    # FIX: enforce that the caller owns the resource before returning it.
    if row["owner_id"] != x_user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    return dict(row)
