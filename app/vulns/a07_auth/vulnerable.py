import jwt
from fastapi import APIRouter, Header

router = APIRouter()


@router.get("/whoami")
def whoami(authorization: str = Header(...)) -> dict:
    token = authorization.removeprefix("Bearer ").strip()
    # VULNERABLE: signature is not verified, so any forged token is trusted.
    claims = jwt.decode(token, options={"verify_signature": False})
    return {"username": claims.get("username"), "is_admin": bool(claims.get("is_admin", False))}
