from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/debug")
def debug() -> dict:
    # FIX: debug/introspection endpoints are not exposed in production.
    raise HTTPException(status_code=404, detail="Not found")
