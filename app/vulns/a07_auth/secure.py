import jwt
from fastapi import APIRouter, Header, HTTPException

from app.security import JWT_ALG, JWT_SECRET

router = APIRouter()


@router.get("/whoami")
def whoami(authorization: str = Header(...)) -> dict:
    token = authorization.removeprefix("Bearer ").strip()
    try:
        # FIX: verify the signature against our secret and accept only HS256.
        claims = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return {"username": claims.get("username"), "is_admin": bool(claims.get("is_admin", False))}
