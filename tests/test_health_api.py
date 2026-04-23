from fastapi.testclient import TestClient

from app.main import app

clint = TestClient(app)

def test_health_check():
    response = clint.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}