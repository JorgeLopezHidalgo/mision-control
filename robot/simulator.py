"""
Simulador del robot — Nivel 3: control remoto autenticado.
Envía heartbeats a la API y ejecuta comandos recibidos (stop/start/reset).
"""
import time
import random
import httpx
from datetime import datetime, timezone
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import ROBOT_ID, ROBOT_HEARTBEAT_INTERVAL, API_PORT, API_KEY

BASE_URL = f"http://localhost:{API_PORT}"
API_URL = f"{BASE_URL}/heartbeat"
COMMANDS_URL = f"{BASE_URL}/command/pending"
ACK_URL = f"{BASE_URL}/command/{{id}}/ack"
AUTH_HEADERS = {"X-API-Key": API_KEY}

_battery = 100.0
_pos_x = 0.0
_pos_y = 0.0
_running = True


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


def execute_pending_commands() -> None:
    global _battery, _pos_x, _pos_y, _running
    try:
        response = httpx.get(
            COMMANDS_URL, params={"robot_id": ROBOT_ID}, headers=AUTH_HEADERS, timeout=5
        )
        commands = response.json()
        for cmd in commands:
            action = cmd["command"]
            cmd_id = cmd["id"]
            if action == "stop":
                _running = False
                print(f"[CMD #{cmd_id}] STOP — pausando heartbeats")
            elif action == "start":
                _running = True
                print(f"[CMD #{cmd_id}] START — reanudando heartbeats")
            elif action == "reset":
                _battery, _pos_x, _pos_y = 100.0, 0.0, 0.0
                print(f"[CMD #{cmd_id}] RESET — batería y posición reiniciadas")
            httpx.post(ACK_URL.format(id=cmd_id), headers=AUTH_HEADERS, timeout=5)
    except httpx.ConnectError:
        pass  # API no disponible, se reintentará en el siguiente ciclo


if __name__ == "__main__":
    print(f"Robot '{ROBOT_ID}' iniciado. Heartbeat cada {ROBOT_HEARTBEAT_INTERVAL}s → {API_URL}")
    print("Ctrl+C para detener.\n")
    while True:
        execute_pending_commands()
        if _running:
            send_heartbeat()
        else:
            print("Robot en pausa (stop). Esperando comando start...")
        time.sleep(ROBOT_HEARTBEAT_INTERVAL)
