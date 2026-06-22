import httpx
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ImportRequest(BaseModel):
    url: str


@router.post("/notes/import")
def import_note(req: ImportRequest) -> dict:
    # VULNERABLE: fetches any user-supplied URL, including internal addresses.
    resp = httpx.get(req.url, timeout=5)
    return {"fetched": req.url, "status": resp.status_code, "body": resp.text[:200]}
