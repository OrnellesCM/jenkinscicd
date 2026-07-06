import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_status(client):
    response = client.get("/api/status")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"

def test_hello(client):
    response = client.get("/api/hello/Mundo")
    assert response.status_code == 200
    data = response.get_json()
    assert "Mundo" in data["message"]
