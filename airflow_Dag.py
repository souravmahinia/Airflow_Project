from datetime import timedelta, datetime
from airflow import DAG
from airflow.operators.python import PythonOperator  # Use old import path on 2.6
from news_etl_airflow import news_scrap , news_read

default_args = {
    'owner': 'airflow_ec2_sourav',
    'depends_on_past': False,
    'start_date': datetime(2024, 11, 8),
    'email': ['airflow@example.com'],
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

dag = DAG(
    'news_dag',
    default_args=default_args,
    description='Our first DAG with ETL process!',
    schedule_interval='@daily',  # Use schedule_interval in Airflow 2.6
    catchup=False,
    max_active_runs=1,
)

run_etl_1 = PythonOperator(
    task_id='news_scraping_and_uploading',
    python_callable=news_scrap,
    dag=dag,
)

run_etl_2 = PythonOperator(
    task_id='complete_news_reading',
    python_callable=news_read,
    dag=dag,
)

run_etl_1>>run_etl_2