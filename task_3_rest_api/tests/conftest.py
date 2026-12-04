"""Test database and client fixtures."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import connect


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Use a temporary SQLite database for each test."""
    db_file = tmp_path / 'test.sqlite'
    monkeypatch.setattr('app.database.DB_PATH', db_file)
    with TestClient(app) as c:
        yield c


@pytest.fixture
def sample():
    return {'name': 'Alice', 'email': 'alice@example.com', 'age': 20}
