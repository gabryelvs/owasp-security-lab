def test_idor_reads_other_users_note_on_vulnerable(client):
    # Exploit: alice (user 1) reads bob's note (id 2) — no ownership check.
    response = client.get("/vulnerable/notes/2", headers={"X-User-Id": "1"})
    assert response.status_code == 200
    assert response.json()["owner_id"] == 2


def test_idor_blocked_on_secure(client):
    # Fix: ownership enforced — alice cannot read bob's note.
    response = client.get("/secure/notes/2", headers={"X-User-Id": "1"})
    assert response.status_code == 403


def test_owner_can_read_own_note_on_secure(client):
    # Sanity: bob (user 2) can still read his own note.
    response = client.get("/secure/notes/2", headers={"X-User-Id": "2"})
    assert response.status_code == 200
    assert response.json()["owner_id"] == 2
