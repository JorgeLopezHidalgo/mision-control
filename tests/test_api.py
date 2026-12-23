from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

HEARTBEAT_PAYLOAD = {
    "robot_id": "robot-test",
    "timestamp": "2026-12-23T10:00:00",
    "status": "alive",
    "battery": 95.0,
    "position": {"x": 0.0, "y": 0.0},
}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_heartbeat_returns_ok():
    response = client.post("/heartbeat", json=HEARTBEAT_PAYLOAD)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_heartbeat_missing_field():
    """Si falta un campo requerido, FastAPI debe devolver 422."""
    payload = HEARTBEAT_PAYLOAD.copy()
    del payload["battery"]
    response = client.post("/heartbeat", json=payload)
    assert response.status_code == 422
