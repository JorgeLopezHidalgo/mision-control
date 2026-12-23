from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Misión Control API")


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
    print(
        f"[{heartbeat.timestamp}] {heartbeat.robot_id} — "
        f"{heartbeat.status} | battery: {heartbeat.battery}% | "
        f"pos: ({heartbeat.position.x}, {heartbeat.position.y})"
    )
    return {"status": "ok"}
