# Prueba Técnica - Pipeline de Datos

Repositorio con la resolución de la prueba técnica dividida en tres partes: control de versiones en GitHub, ingesta y transformación en BigQuery con Python/SQL, y orquestación con Apache Airflow.

## Estructura del proyecto

- `main.py`: Script en Python con dos clases (`API` y `BigQueryLoader`). Extrae 100 registros de usuarios desde la API pública DummyJSON y los carga en BigQuery dentro del dataset `SANDBOX_users`.
- `sql/transform.sql`: Consulta SQL sobre BigQuery que limpia posibles duplicados mediante `QUALIFY` y `FARM_FINGERPRINT`, añade la columna de fecha de carga (`md_incremental_key`) e inserta de forma idempotente (`MERGE`) en `INTEGRATION.integration_prueba_tecnica`.
- `dags/test_dag.py`: Definición del DAG `test` programado diariamente a las 03:00 UTC, incluyendo dependencias entre tareas pares e impares, el operador personalizado `TimeDiff` y la explicación sobre Hooks y Connections.
- Capturas de pantalla adjuntas mostrando la tabla generada en BigQuery.

