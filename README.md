# OWASP Security Lab — break it & fix it

A small FastAPI app that demonstrates six [OWASP Top 10 (2021)](https://owasp.org/Top10/)
vulnerabilities. For each one the repo shows the **vulnerable code**, an
**automated exploit** that proves the attack, the **hardened fix**, and a
**test** that proves the fix holds. Vulnerable routes live under `/vulnerable`,
fixed routes under `/secure`, so you can compare them directly.

> ⚠️ **This app is intentionally exploitable and is never deployed publicly.**
> Hosting a deliberately vulnerable app on the internet would create a live,
> abusable target. It runs locally only; the attacks are demonstrated by the
> automated test suite.

## The six vulnerabilities

| OWASP 2021 | Vulnerability | Vulnerable route | Fix |
|------------|---------------|------------------|-----|
| A01 Broken Access Control | IDOR — read any user's note | `GET /vulnerable/notes/{id}` | Ownership check |
| A02 Cryptographic Failures | Passwords/secrets leaked in responses | `GET /vulnerable/users/{id}` | Response field redaction |
| A03 Injection | SQL injection in login | `POST /vulnerable/login` | Parameterised queries |
| A05 Security Misconfiguration | Debug endpoint leaks the signing secret | `GET /vulnerable/debug` | Endpoint removed |
| A07 Auth Failures | JWT signature not verified | `GET /vulnerable/whoami` | Verify signature + algorithm |
| A10 SSRF | Import fetches any URL | `POST /vulnerable/notes/import` | Resolve + allowlist target |

## Walkthroughs

### A03 — SQL Injection
**Attack:** `POST /vulnerable/login` with `{"username": "alice", "password": "' OR '1'='1"}` authenticates without valid credentials.
**Why:** the query is built by string interpolation, so the payload becomes part of the SQL.
**Fix:** bound parameters (`secure.py`) — input can't change the query structure.
**Proof:** `pytest tests/test_a03_injection.py -v`

### A01 — Broken Access Control (IDOR)
**Attack:** `GET /vulnerable/notes/2` with header `X-User-Id: 1` returns another user's note.
**Fix:** the secure route checks `note.owner_id == X-User-Id` and returns 403 otherwise.
**Proof:** `pytest tests/test_a01_access_control.py -v`

### A02 — Cryptographic Failures
**Attack:** `GET /vulnerable/users/1` returns stored password material (plaintext + MD5).
**Fix:** the secure route returns only `id`, `username`, `is_admin` — no password material enters the response. (A bcrypt hash is stored to show correct password handling; the plaintext/MD5 columns exist solely to power the vulnerable route's leak.)
**Proof:** `pytest tests/test_a02_crypto.py -v`

### A05 — Security Misconfiguration
**Attack:** `GET /vulnerable/debug` leaks the JWT signing secret and the environment.
**Fix:** the debug endpoint does not exist in the hardened version (404).
**Proof:** `pytest tests/test_a05_misconfig.py -v`

### A07 — Authentication Failures
**Attack:** a JWT forged with the wrong secret (`{"is_admin": true}`) is accepted by `GET /vulnerable/whoami`.
**Why:** the token is decoded with signature verification disabled.
**Fix:** the secure route verifies the signature and pins the algorithm; forged tokens get 401.
**Proof:** `pytest tests/test_a07_auth.py -v`

### A10 — SSRF
**Attack:** `POST /vulnerable/notes/import` with a loopback/internal URL makes the server fetch it.
**Fix:** the secure route resolves the host and refuses private, loopback, link-local and reserved addresses.
**Proof:** `pytest tests/test_a10_ssrf.py -v`

## Run it locally

```bash
python -m venv .venv
# activate: Windows -> .venv\Scripts\activate   |   macOS/Linux -> source .venv/bin/activate
pip install -r requirements.txt
python -c "from app.db import init_db; init_db()"
pytest -v                              # run all exploit + fix tests
uvicorn app.main:app --reload          # explore at http://127.0.0.1:8000/docs
```

Or with Docker (no local Python needed): `docker compose up`.

## Tech

Python · FastAPI · SQLite (stdlib `sqlite3`, no ORM — so the injection demo is genuine) · PyJWT · bcrypt · pytest · GitHub Actions.
