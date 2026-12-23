"""
Capa de acceso a SQLite para comandos hacia el robot.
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


def init_commands_table() -> None:
    conn = _connect()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS commands (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            robot_id   TEXT    NOT NULL,
            command    TEXT    NOT NULL,
            status     TEXT    NOT NULL DEFAULT 'pending',
            created_at TEXT    NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_command(robot_id: str, command: str, created_at: str) -> int:
    conn = _connect()
    cursor = conn.execute(
        "INSERT INTO commands (robot_id, command, created_at) VALUES (?, ?, ?)",
        (robot_id, command, created_at),
    )
    conn.commit()
    row_id = cursor.lastrowid
    conn.close()
    return row_id


def get_pending_commands(robot_id: str) -> list[dict]:
    conn = _connect()
    rows = conn.execute(
        "SELECT * FROM commands WHERE robot_id = ? AND status = 'pending' ORDER BY id ASC",
        (robot_id,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def ack_command(command_id: int) -> bool:
    conn = _connect()
    cursor = conn.execute(
        "UPDATE commands SET status = 'executed' WHERE id = ? AND status = 'pending'",
        (command_id,),
    )
    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()
    return updated
