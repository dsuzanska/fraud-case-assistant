from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_server_is_running():
    assert client.get("/health").json() == {"status": "ok"}


def test_page_opens():
    response = client.get("/")
    assert response.status_code == 200
    assert "Fraud Case Assistant" in response.text
