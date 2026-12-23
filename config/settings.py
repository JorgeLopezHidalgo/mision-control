"""
Configuración central del proyecto.
Lee variables de entorno desde .env en desarrollo.
ENV=local  → usa SQLite y uvicorn local.
ENV=cloud  → usa GCP (Cloud Run, Pub/Sub, BigQuery).
"""
import os
from dotenv import load_dotenv

load_dotenv()

# --- Entorno ---
ENV = os.getenv("ENV", "local")  # "local" | "cloud"

# --- API ---
API_SECRET_KEY = os.getenv("API_SECRET_KEY", "change-me-in-production")
API_KEY = os.getenv("API_KEY", "dev-secret-key")
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8080"))

# --- Robot ---
ROBOT_ID = os.getenv("ROBOT_ID", "robot-001")
ROBOT_HEARTBEAT_INTERVAL = int(os.getenv("ROBOT_HEARTBEAT_INTERVAL", "5"))  # segundos

# --- Almacenamiento local (SQLite) ---
DB_PATH = os.getenv("DB_PATH", "data/telemetry.db")

# --- Google Cloud (solo ENV=cloud) ---
GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "")
GCP_REGION = os.getenv("GCP_REGION", "us-central1")
PUBSUB_TOPIC_TELEMETRY = os.getenv("PUBSUB_TOPIC_TELEMETRY", "robot-telemetry")
PUBSUB_SUBSCRIPTION = os.getenv("PUBSUB_SUBSCRIPTION", "robot-telemetry-sub")
BQ_DATASET = os.getenv("BQ_DATASET", "robot_data")
BQ_TABLE_TELEMETRY = os.getenv("BQ_TABLE_TELEMETRY", "telemetry")
