from contextlib import asynccontextmanager
from datetime import datetime, timezone
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel

from api.database import init_db, save_heartbeat, get_heartbeats
from api.commands import init_commands_table, save_command, get_pending_commands, ack_command
from api.auth import require_api_key


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    init_commands_table()
    yield


app = FastAPI(title="Misión Control API", lifespan=lifespan)


class Position(BaseModel):
    x: float
    y: float


class Heartbeat(BaseModel):
    robot_id: str
    timestamp: datetime
    status: str
    battery: float
    position: Position


class CommandRequest(BaseModel):
    robot_id: str
    command: str  # "stop" | "start" | "reset"


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/heartbeat")
def receive_heartbeat(heartbeat: Heartbeat):
    save_heartbeat(
        robot_id=heartbeat.robot_id,
        timestamp=str(heartbeat.timestamp),
        status=heartbeat.status,
        battery=heartbeat.battery,
        pos_x=heartbeat.position.x,
        pos_y=heartbeat.position.y,
    )
    print(
        f"[{heartbeat.timestamp}] {heartbeat.robot_id} — "
        f"{heartbeat.status} | battery: {heartbeat.battery}% | "
        f"pos: ({heartbeat.position.x}, {heartbeat.position.y})"
    )
    return {"status": "ok"}


@app.get("/telemetry")
def telemetry(robot_id: str | None = None, limit: int = 100):
    return get_heartbeats(robot_id=robot_id, limit=limit)


# ── Nivel 3: Control remoto ───────────────────────────────────────

@app.post("/command", dependencies=[Depends(require_api_key)])
def send_command(cmd: CommandRequest):
    if cmd.command not in ("stop", "start", "reset"):
        raise HTTPException(status_code=400, detail="Comando inválido. Usa: stop, start, reset")
    command_id = save_command(
        robot_id=cmd.robot_id,
        command=cmd.command,
        created_at=datetime.now(timezone.utc).isoformat(),
    )
    return {"status": "queued", "id": command_id}


@app.get("/command/pending", dependencies=[Depends(require_api_key)])
def pending_commands(robot_id: str):
    return get_pending_commands(robot_id=robot_id)


@app.post("/command/{command_id}/ack", dependencies=[Depends(require_api_key)])
def acknowledge_command(command_id: int):
    success = ack_command(command_id)
    if not success:
        raise HTTPException(status_code=404, detail="Comando no encontrado o ya ejecutado")
    return {"status": "acknowledged"}
