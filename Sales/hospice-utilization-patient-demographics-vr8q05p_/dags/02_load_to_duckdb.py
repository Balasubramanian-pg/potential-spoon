from datetime import datetime, timedelta
import os
import pandas as pd
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.datasets import Dataset

HEALTHCARE_RAW_DATASET = Dataset("minio://healthcare-raw")
HEALTHCARE_DUCKDB_STG_DATASET = Dataset("duckdb://stg_tables")

default_args = {
    'owner': 'healthcare_data_ops',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=2)
}

def load_data_into_duckdb():
    from include.scripts.duckdb_client import load_staging_data

    hospice_path = 'include/data/staged_hospice_demographics.parquet'
    