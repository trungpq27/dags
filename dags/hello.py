from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def hello():
    print("👋 Hello from Airflow DAG!")

with DAG(
    dag_id="hello_world_dag",
    start_date=datetime(2023, 1, 1),
    schedule_interval=None,  # manual trigger
    catchup=False,
    tags=["example"],
) as dag:
    task_hello = PythonOperator(
        task_id="say_hello",
        python_callable=hello,
    )
