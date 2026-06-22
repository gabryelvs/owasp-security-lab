import pytest
from fastapi.testclient import TestClient

from app.db import init_db
from app.main import create_app


@pytest.fixture()
def client() -> TestClient:
    init_db()
    return TestClient(create_app())
