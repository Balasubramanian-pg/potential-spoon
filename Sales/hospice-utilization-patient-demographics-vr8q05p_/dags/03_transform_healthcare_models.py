from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.datasets import Dataset

HEALTHCARE_DUCKDB_STG_DATASET = Dataset("duckdb://stg_tables")
HEALTHCARE_MART_DATASET = Dataset("duckdb://analytical_marts")

default_args = {
    'owner': 'healthcare_data_ops',
    'depends_on_past': False,
    'start_date': date