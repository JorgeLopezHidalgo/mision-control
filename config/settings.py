"""
Configuración central del proyecto.
Lee variables de entorno desde .env en desarrollo.
En Cloud Run las variables se inyectan directamente.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# --- Google Cloud ---
GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "")
GCP_REGION = os.getenv("GCP_REGION", "us-central1")

# --- Pub/Sub ---
PUBSUB_TOPIC_TELEMETRY = os.getenv("PUBSUB_TOPIC_TELEMETRY", "robot-telemetry")
PUBSUB_SUBSCRIPTION = os.getenv("PUBSUB_SUBSCRIPTION", "robot-telemetry-sub")

# --- BigQuery ---
BQ_DATASET = os.getenv("BQ_DATASET", "robot_data")
BQ_TABLE_TELEMETRY = os.getenv("BQ_TABLE_TELEMETRY", "telemetry")

# --- API ---
API_SECRET_KEY = os.getenv("API_SECRET_KEY", "change-me-in-production")
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8080"))

# --- Robot ---
ROBOT_ID = os.getenv("ROBOT_ID", "robot-001")
ROBOT_HEARTBEAT_INTERVAL = int(os.getenv("ROBOT_HEARTBEAT_INTERVAL", "5"))  # segundos
