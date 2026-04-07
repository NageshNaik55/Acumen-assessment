# Backend Data Pipeline (Production Ready)

## Features
- Flask mock API with pagination
- FastAPI ingestion with validation (Pydantic)
- PostgreSQL with SQLAlchemy ORM
- Upsert logic
- Clean API responses
- Dockerized

## Run
```bash
docker-compose up --build
```

## Test
Flask:
http://localhost:5000/api/customers?page=1&limit=5

Ingest:
curl -X POST http://localhost:8000/api/ingest

FastAPI:
http://localhost:8000/api/customers?page=1&limit=5
