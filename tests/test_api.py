import pytest
import config.settings as settings
from fastapi.testclient import TestClient
from api.main import app

HEARTBEAT_PAYLOAD = {
    "robot_id": "robot-test",
    "timestamp": "2026-12-23T10:00:00",
    "status": "alive",
    "battery": 95.0,
    "position": {"x": 1.5, "y": -0.3},
}


@pytest.fixture
def client(tmp_path):
    """Cada test recibe una BD vacía en un directorio temporal."""
    settings.DB_PATH = str(tmp_path / "test.db")
    with TestClient(app) as c:
        yield c


# ── Tests existentes ──────────────────────────────────────────────

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_heartbeat_returns_ok(client):
    response = client.post("/heartbeat", json=HEARTBEAT_PAYLOAD)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_heartbeat_missing_field(client):
    """Si falta un campo requerido, FastAPI debe devolver 422."""
    payload = {**HEARTBEAT_PAYLOAD}
    del payload["battery"]
    response = client.post("/heartbeat", json=payload)
    assert response.status_code == 422


# ── Tests Nivel 2: SQLite ─────────────────────────────────────────

def test_heartbeat_saved_to_db(client):
    """Un heartbeat enviado debe aparecer en /telemetry."""
    client.post("/heartbeat", json=HEARTBEAT_PAYLOAD)
    response = client.get("/telemetry")
    assert response.status_code == 200
    rows = response.json()
    assert len(rows) == 1
    assert rows[0]["robot_id"] == "robot-test"
    assert rows[0]["battery"] == 95.0
    assert rows[0]["pos_x"] == 1.5
    assert rows[0]["pos_y"] == -0.3


def test_telemetry_multiple_entries(client):
    """Tres heartbeats deben guardarse y recuperarse en orden."""
    for _ in range(3):
        client.post("/heartbeat", json=HEARTBEAT_PAYLOAD)
    rows = client.get("/telemetry").json()
    assert len(rows) == 3


def test_telemetry_filter_by_robot(client):
    """El filtro ?robot_id= devuelve solo filas de ese robot."""
    client.post("/heartbeat", json=HEARTBEAT_PAYLOAD)
    client.post("/heartbeat", json={**HEARTBEAT_PAYLOAD, "robot_id": "otro-robot"})

    rows = client.get("/telemetry?robot_id=robot-test").json()
    assert all(r["robot_id"] == "robot-test" for r in rows)

    rows_otro = client.get("/telemetry?robot_id=otro-robot").json()
    assert len(rows_otro) == 1
