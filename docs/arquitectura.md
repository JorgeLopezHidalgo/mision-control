# Arquitectura del Sistema

## Diagrama de flujo

```
[Robot Simulator (Python)]
        |
        | HTTP POST /telemetry
        v
[API - Cloud Run (FastAPI)]
        |
        | Publica mensaje
        v
[Pub/Sub - Topic: robot-telemetry]
        |
        | Suscriptor
        v
[BigQuery - Tabla: telemetry]
        |
        | Consulta SQL
        v
[Dashboard / Alertas]
```

## Componentes

| Componente | Tecnología | Nivel |
|------------|-----------|-------|
| Simulador  | Python    | 1     |
| API        | FastAPI + Cloud Run | 1 |
| Telemetría | Pub/Sub + BigQuery | 2 |
| Auth       | Firebase Auth / IAM | 3 |
| CI/CD      | GitHub Actions + Docker | 4 |
| Anomalías  | scikit-learn | 5 |

## Decisiones de diseño

- **Cloud Run**: serverless, escala a cero, facturación por uso.
- **Pub/Sub**: desacopla el robot de BigQuery; si BQ falla, los mensajes no se pierden.
- **FastAPI**: tipado con Pydantic, documentación automática en `/docs`.
