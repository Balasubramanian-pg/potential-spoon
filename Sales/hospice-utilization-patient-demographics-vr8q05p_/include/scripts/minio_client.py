import os
import json
import logging
import requests
import pandas as pd
from io import BytesIO

logger = logging.getLogger(__name__)

def get_minio_client():
    from minio import Minio
    endpoint = os.getenv('MINIO_ENDPOINT', 'localhost:9000')
    access_key = os.getenv('MINIO_ACCESS_KEY', 'minioadmin')
    secret_key = os.getenv('MINIO_SECRET_KEY', 'minioadmin')
    secure = os.getenv('MINIO_SECURE', 'false').lower() == 'true'
    return Minio(endpoint, access_key=access_key, secret_key=secret_key, secure=secure)

def ensure_bucket_exists(client, bucket_name='healthcare-raw'):
    found = cli