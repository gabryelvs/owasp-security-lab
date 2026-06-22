import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"internal-secret-data")

    def log_message(self, *args):  # silence test server logging
        pass


@pytest.fixture()
def local_server():
    server = HTTPServer(("127.0.0.1", 0), _Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{port}/"
    server.shutdown()


def test_ssrf_reaches_internal_target_on_vulnerable(client, local_server):
    # Exploit: the import endpoint fetches a loopback address it should refuse.
    response = client.post("/vulnerable/notes/import", json={"url": local_server})
    assert response.status_code == 200
    assert "internal-secret-data" in response.json()["body"]


def test_ssrf_blocked_on_secure(client, local_server):
    # Fix: loopback/private targets are rejected before any request is made.
    response = client.post("/secure/notes/import", json={"url": local_server})
    assert response.status_code == 400
