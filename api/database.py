"""
Capa de acceso a SQLite.
Siempre lee DB_PATH desde config.settings para que los tests
puedan redirigir a una base temporal sin reiniciar el proceso.
"""
import sqlite3
import os
import config.settings as settings


def _connect() -> sqlite3.Connection:
    path = settings.DB_PATH
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = _connect()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS heartbeats (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            robot_id  TEXT    NOT NULL,
            timestamp TEXT    NOT NULL,
            status    TEXT    NOT NULL,
            battery   REAL    NOT NULL,
            pos_x     REAL    NOT NULL,
            pos_y     REAL    NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_heartbeat(
    robot_id: str,
    timestamp: str,
    status: str,
    battery: float,
    pos_x: float,
    pos_y: float,
) -> None:
    conn = _connect()
    conn.execute(
        "INSERT INTO heartbeats (robot_id, timestamp, status, battery, pos_x, pos_y) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (robot_id, timestamp, status, battery, pos_x, pos_y),
    )
    conn.commit()
    conn.close()


def get_heartbeats(robot_id: str | None = None, limit: int = 100) -> list[dict]:
    conn = _connect()
    if robot_id:
        rows = conn.execute(
            "SELECT * FROM heartbeats WHERE robot_id = ? ORDER BY timestamp DESC LIMIT ?",
            (robot_id, limit),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM heartbeats ORDER BY timestamp DESC LIMIT ?",
            (limit,),
        ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
