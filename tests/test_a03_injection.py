SQLI_PAYLOAD = {"username": "alice", "password": "' OR '1'='1"}


def test_sqli_bypasses_login_on_vulnerable(client):
    # Exploit: classic SQL injection authenticates without valid credentials.
    response = client.post("/vulnerable/login", json=SQLI_PAYLOAD)
    assert response.status_code == 200
    assert response.json()["authenticated"] is True


def test_sqli_blocked_on_secure(client):
    # Fix: parameterised query treats the payload as a literal string.
    response = client.post("/secure/login", json=SQLI_PAYLOAD)
    assert response.status_code == 200
    assert response.json()["authenticated"] is False
