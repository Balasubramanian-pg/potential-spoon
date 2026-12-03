from datetime import datetime, timedelta
import subprocess
import os
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.datasets import Dataset

HEALTHCARE_MART_DATASET = Dataset("duckdb://analytical_marts")

default_args = {
    'owner': 'healthcare_data_ops',
    'depe