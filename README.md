# Data Pipeline

Python ETL pipeline and scheduler with intentionally vulnerable dependencies for Harness CI security scanning demo.

## Services
- **etl**: Extract-Transform-Load pipeline (pandas, SQLAlchemy, boto3)
- **scheduler**: Celery Beat scheduler for periodic ETL jobs

## Vulnerable Dependencies
- `PyYAML@5.4` - Arbitrary code execution
- `Pillow@8.3.1` - Heap buffer overflow
- `cryptography@3.4.7` - OpenSSL CVEs
- `requests@2.25.1` + `urllib3@1.26.5` - CRLF injection
- `paramiko@2.7.2` - Authentication bypass
- `Jinja2@3.0.1` - Sandbox escape

## Docker
```bash
docker build -f Dockerfile.etl -t data-pipeline-etl .
docker build -f Dockerfile.scheduler -t data-pipeline-scheduler .
```
