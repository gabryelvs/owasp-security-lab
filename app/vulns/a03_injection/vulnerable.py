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
    # VULNERABLE: SQL built by string interpolation. A password of
    # ' OR '1'='1 turns the WHERE clause into a tautology.
    query = (
        "SELECT id, username FROM users "
        f"WHERE username = '{data.username}' AND password_plain = '{data.password}'"
    )
    row = conn.execute(query).fetchone()
    conn.close()
    if row:
        return {"authenticated": True, "user": row["username"]}
    return {"authenticated": False, "user": None}
