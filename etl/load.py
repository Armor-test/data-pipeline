"""Data loading tasks for the ETL pipeline."""
import pandas as pd
import boto3
from sqlalchemy import create_engine


def load_to_database(df, connection_string, table_name, if_exists='append'):
    """Load a DataFrame into a SQL database table."""
    engine = create_engine(connection_string)
    df.to_sql(table_name, engine, if_exists=if_exists, index=False)
    return len(df)


def load_to_s3(df, bucket, key, aws_region='us-east-1'):
    """Load a DataFrame to S3 as CSV or Parquet."""
    s3 = boto3.client('s3', region_name=aws_region)
    if key.endswith('.parquet'):
        buffer = df.to_parquet(index=False)
    else:
        buffer = df.to_csv(index=False).encode('utf-8')
    s3.put_object(Bucket=bucket, Key=key, Body=buffer)
    return len(df)
