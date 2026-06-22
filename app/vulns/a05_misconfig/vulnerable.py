import os

from fastapi import APIRouter

from app.security import JWT_SECRET

router = APIRouter()


@router.get("/debug")
def debug() -> dict:
    # VULNERABLE: a debug/info endpoint left enabled, exposing the signing
    # secret and the process environment.
    return {"debug": True, "jwt_secret": JWT_SECRET, "env": dict(os.environ)}
