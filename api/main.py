from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

from api.database import init_db, save_heartbeat, get_heartbeats


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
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
