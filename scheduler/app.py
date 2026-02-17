"""Celery-based scheduler for periodic ETL jobs."""
import os
import yaml
from celery import Celery
from celery.schedules import crontab

REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')

app = Celery('scheduler', broker=REDIS_URL, backend=REDIS_URL)

app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)


def load_schedule(config_path='config/schedules.yaml'):
    """Load job schedule from YAML configuration."""
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)
    return {}


@app.task
def run_etl_job(job_name, config):
    """Execute an ETL job by name."""
    from etl.extract import extract_from_api, extract_from_database
    from etl.transform import clean_dataframe
    from etl.load import load_to_database

    source = config.get('source', {})
    if source.get('type') == 'api':
        df = extract_from_api(source['url'])
    elif source.get('type') == 'database':
        df = extract_from_database(source['connection_string'], source['query'])
    else:
        raise ValueError(f"Unknown source type: {source.get('type')}")

    df = clean_dataframe(df)

    dest = config.get('destination', {})
    rows = load_to_database(df, dest['connection_string'], dest['table'])

    return {'job': job_name, 'rows_processed': rows}


if __name__ == '__main__':
    app.start()
