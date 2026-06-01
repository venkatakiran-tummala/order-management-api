import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.order_service import reset_orders


@pytest.fixture()
def client():
    reset_orders()
    return TestClient(app)
