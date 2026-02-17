"""Data extraction tasks for the ETL pipeline."""
import pandas as pd
import requests
import boto3
from sqlalchemy import create_engine


def extract_from_api(url, headers=None):
    """Extract data from a REST API endpoint."""
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    return pd.DataFrame(response.json())


def extract_from_s3(bucket, key, aws_region='us-east-1'):
    """Extract data from an S3 bucket."""
    s3 = boto3.client('s3', region_name=aws_region)
    obj = s3.get_object(Bucket=bucket, Key=key)
    if key.endswith('.csv'):
        return pd.read_csv(obj['Body'])
    elif key.endswith('.json'):
        return pd.read_json(obj['Body'])
    elif key.endswith('.parquet'):
        return pd.read_parquet(obj['Body'])
    else:
        raise ValueError(f"Unsupported file format: {key}")


def extract_from_database(connection_string, query):
    """Extract data from a SQL database."""
    engine = create_engine(connection_string)
    return pd.read_sql(query, engine)
