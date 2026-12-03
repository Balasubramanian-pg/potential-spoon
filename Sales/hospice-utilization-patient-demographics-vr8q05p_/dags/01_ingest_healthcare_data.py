from datetime import datetime, timedelta
import os
import pandas as pd
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.datasets import Dataset

HEALTHCARE_RAW_DATASET = Dataset("minio://healthcare-raw")

default_args = {
    'owner': 'healthcare_data_ops',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=2)
}

def extract_and_stage_hospice_records():
    dataset_path = 'hospice-demographics-18-23-dataset.xlsx'
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"Missing hospice dataset: {dataset_path}")
    
    df = pd.read_excel(dataset_path)
    os.makedirs('include/data', exist_ok=True)
    staged_path = 'include/data/staged_hospice_demographics.parquet'
    df.to_parquet(staged_path, index=False)
    print(f"Extracted {len(df)} rows from California HCAI hospice demographics.")

    try:
        from include.scripts.minio_client import upload_dataframe_to_minio
        upload_dataframe_to_minio(df, 'hospice_demographics.csv')
    except Exception as e:
        print(f"MinIO upload skipped (local fallback active): {e}")

def extract_and_stage_fda_events():
    from include.scripts.api_fetcher import fetch_openfda_adver