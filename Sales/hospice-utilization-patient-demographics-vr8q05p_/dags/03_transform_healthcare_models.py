from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.datasets import Dataset

HEALTHCARE_DUCKDB_STG_DATASET = Dataset("duckdb://stg_tables")
HEALTHCARE_MART_DATASET = Dataset("duckdb://analytical_marts")

default_args = {
    'owner': 'healthcare_data_ops',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=2)
}

def run_analytical_transforms():
    from include.scripts.duckdb_client import execute_transformations
    execute_transformations()
    print("Refreshed analytical marts: fct_hospice_discharges, agg_annual_hospice_trends, agg_demographic_distribution, agg_county_hospice_utilization")

with DAG(
    dag_id=