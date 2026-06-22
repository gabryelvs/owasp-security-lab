import ipaddress
import socket
from urllib.parse import urlparse

import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class ImportRequest(BaseModel):
    url: str


def _is_public_http_url(url: str) -> bool:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        return False
    try:
        ip = ipaddress.ip_address(socket.gethostbyname(parsed.hostname))
    except (socket.gaierror, ValueError):
        return False
    return not (ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved)


@router.post("/notes/import")
def import_note(req: ImportRequest) -> dict:
    # FIX: resolve and validate the target; refuse private/loopback/non-http.
    if not _is_public_http_url(req.url):
        raise HTTPException(status_code=400, detail="URL not allowed")
    resp = httpx.get(req.url, timeout=5)
    return {"fetched": req.url, "status": resp.status_code, "body": resp.text[:200]}
