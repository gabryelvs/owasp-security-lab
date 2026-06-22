def test_debug_endpoint_exposes_secrets_on_vulnerable(client):
    # Exploit: a left-on debug endpoint leaks the signing secret and config.
    response = client.get("/vulnerable/debug")
    assert response.status_code == 200
    assert "jwt_secret" in response.json()


def test_debug_endpoint_absent_on_secure(client):
    # Fix: no debug endpoint is exposed in a hardened configuration.
    response = client.get("/secure/debug")
    assert response.status_code == 404
