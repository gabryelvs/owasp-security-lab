import jwt


def _forged_token() -> str:
    # An attacker mints an admin token signed with a secret they guessed wrong.
    return jwt.encode(
        {"username": "attacker", "is_admin": True}, "wrong-secret", algorithm="HS256"
    )


def test_forged_token_accepted_on_vulnerable(client):
    # Exploit: the vulnerable route decodes without verifying the signature.
    response = client.get(
        "/vulnerable/whoami", headers={"Authorization": f"Bearer {_forged_token()}"}
    )
    assert response.status_code == 200
    assert response.json()["is_admin"] is True


def test_forged_token_rejected_on_secure(client):
    # Fix: signature verification rejects the forged token.
    response = client.get(
        "/secure/whoami", headers={"Authorization": f"Bearer {_forged_token()}"}
    )
    assert response.status_code == 401
