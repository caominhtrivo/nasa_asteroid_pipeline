from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../plugins')))
from nasa_etl import extract_asteroid_data, transform_asteroid_data, load_asteroid_data, run_report

def run_full_etl():
    raw_data = extract_asteroid_data()
    clean_df = transform_asteroid_data(raw_data)
    load_asteroid_data(clean_df)

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2026, 3, 25),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'nasa_asteroid_pipeline',
    default_args=default_args,
    description='A daily pipeline to track Near-Earth Objects',
    schedule_interval='@daily',
    catchup=False
) as dag:

    # Define the ETL task
    etl_task = PythonOperator(
        task_id='run_asteroid_etl',
        python_callable=run_full_etl,
    )
    # Define the Report task
    report_task = PythonOperator(
        task_id='generate_asteroid_report',
        python_callable=run_report,
    )

    # Set task dependencies
    etl_task >> report_task