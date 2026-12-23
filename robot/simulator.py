"""
Simulador del robot — Nivel 2: batería y posición variables.
Envía un heartbeat a la API cada N segundos.
"""
import time
import random
import httpx
from datetime import datetime, timezone
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import ROBOT_ID, ROBOT_HEARTBEAT_INTERVAL, API_PORT

API_URL = f"http://localhost:{API_PORT}/heartbeat"

_battery = 100.0
_pos_x = 0.0
_pos_y = 0.0


def build_heartbeat() -> dict:
    global _battery, _pos_x, _pos_y
    _battery = max(0.0, round(_battery - random.uniform(0.1, 0.5), 2))
    _pos_x = round(_pos_x + random.uniform(-1.0, 1.0), 2)
    _pos_y = round(_pos_y + random.uniform(-1.0, 1.0), 2)
    return {
        "robot_id": ROBOT_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": "alive",
        "battery": _battery,
        "position": {"x": _pos_x, "y": _pos_y},
    }


def send_heartbeat() -> None:
    payload = build_heartbeat()
    try:
        response = httpx.post(API_URL, json=payload, timeout=5)
        print(f"Enviado → {response.status_code} {response.json()}")
    except httpx.ConnectError:
        print(f"ERROR: No se pudo conectar a {API_URL}. ¿Está corriendo la API?")


if __name__ == "__main__":
    print(f"Robot '{ROBOT_ID}' iniciado. Heartbeat cada {ROBOT_HEARTBEAT_INTERVAL}s → {API_URL}")
    print("Ctrl+C para detener.\n")
    while True:
        send_heartbeat()
        time.sleep(ROBOT_HEARTBEAT_INTERVAL)
