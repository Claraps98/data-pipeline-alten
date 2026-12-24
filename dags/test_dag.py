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

    start >> impares
    for tarea_par in pares:
        impares >> tarea_par
    pares >> end

    start >> tarea_diff >> end