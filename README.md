# Misión Control — Robot Simulator

Robot (gemelo digital en Python) controlado y monitoreado desde Google Cloud.

## Objetivos

- API desplegada en Cloud Run (FastAPI)
- Telemetría en tiempo real (Pub/Sub → BigQuery)
- Control autenticado desde el celular (IAM / Firebase Auth)
- Pruebas automáticas y CI/CD (pytest + GitHub Actions)
- Detección de anomalías (scikit-learn)

## Estructura

```
robot_sim/
├── robot/          # Simulador del robot (gemelo digital)
├── api/            # FastAPI — endpoints de control y telemetría
├── telemetry/      # Clientes de Pub/Sub y BigQuery
├── ml/             # Detección de anomalías con scikit-learn
├── tests/          # Pruebas con pytest
├── config/         # Settings y variables de entorno
├── docs/           # Arquitectura y diagramas
└── .github/
    └── workflows/  # CI/CD con GitHub Actions
```

## Niveles de desarrollo

| # | Nombre | Entregable |
|---|--------|------------|
| 0 | Preparación | Repo, estructura, gcloud configurado |
| 1 | Señal de vida | Simulador manda heartbeat a Cloud Run |
| 2 | Caja negra | Telemetría guardada en BigQuery |
| 3 | Control remoto | Órdenes autenticadas desde el celular |
| 4 | Sabotaje | Ataques de prueba + CI/CD automático |
| 5 | Mecánico adivino | Detección de anomalías con ML |

## Inicio rápido

```bash
# 1. Clona el repo
git clone https://github.com/tu-usuario/robot_sim.git
cd robot_sim

# 2. Crea entorno virtual
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Instala dependencias
pip install -r requirements.txt

# 4. Configura variables de entorno
cp config/.env.example .env
# Edita .env con tus valores reales

# 5. Corre la API localmente
uvicorn api.main:app --reload --port 8080

# 6. Corre las pruebas
pytest tests/ -v
```

## Requisitos previos

- Python 3.12+
- Cuenta de Google Cloud con facturación activa
- `gcloud` CLI instalado y autenticado
- Docker (a partir del Nivel 4)
