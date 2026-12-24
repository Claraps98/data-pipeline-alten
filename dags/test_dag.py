from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.dummy import DummyOperator
from airflow.models import BaseOperator

class TimeDiff(BaseOperator):
    def __init__(self, diff_date, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.diff_date = diff_date

    def execute(self, context):
        ahora = datetime.now()
        diferencia = ahora - self.diff_date
        print(f"Diferencia con la fecha actual: {diferencia}")

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(1900, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(seconds=5)
}

with DAG(
    dag_id='test',
    default_args=default_args,
    schedule_interval='0 3 * * *',
    catchup=False
) as dag:
    start = DummyOperator(task_id='start')
    end = DummyOperator(task_id='end')  

    N = 6
    tasks = []
    impares = []
    pares = []

    for n in range(1, N + 1):
        tarea = DummyOperator(task_id=f'task_{n}')
        tasks.append(tarea)
        if n % 2 == 0:
            pares.append(tarea)
        else:
            impares.append(tarea)

    tarea_diff = TimeDiff(
        task_id='calculo_diferencia',
        diff_date=datetime(2026, 1, 1)
    )

    start >> impares
    for tarea_par in pares:
        impares >> tarea_par
    pares >> end

    start >> tarea_diff >> end

# Apartado 5: ¿Qué es un Hook y en qué se diferencia de una conexión?
# Un Hook en Airflow es una clase de Python que nos sirve de puente para comunicarnos con
# servicios externos (como BigQuery, una base de datos o una API) y hacer operaciones con ellos
# sin tener que programar toda la conexión desde cero.
# La diferencia con una Conexión (Connection) es que la Conexión solo guarda la información y
# las credenciales de acceso (usuario, contraseña, host, puerto, claves...), mientras que el Hook
# es el código que lee esa Conexión para conectarse de verdad e interactuar con el servicio externo.