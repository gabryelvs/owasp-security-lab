def test_passwords_leaked_on_vulnerable(client):
    # Exploit: the user endpoint returns stored password material.
    response = client.get("/vulnerable/users/1")
    body = response.json()
    assert response.status_code == 200
    assert body["password_plain"] == "alicepw"
    assert "password_md5" in body


def test_passwords_not_leaked_on_secure(client):
    # Fix: response is restricted to non-sensitive fields.
    response = client.get("/secure/users/1")
    body = response.json()
    assert response.status_code == 200
    assert "password_plain" not in body
    assert "password_md5" not in body
    assert "password_bcrypt" not in body
