from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_healthy_status():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_hello_returns_welcome_message():
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, welcome!"}
