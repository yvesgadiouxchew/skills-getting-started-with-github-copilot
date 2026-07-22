import pytest
from fastapi.testclient import TestClient

from src.app import app as fastapi_app


@pytest.fixture
def app():
    return fastapi_app


@pytest.fixture
def client(app):
    return TestClient(app)
