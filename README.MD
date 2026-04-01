# Customer Data Pipeline

A 3-service Docker pipeline: Flask mock server → FastAPI ingestion → PostgreSQL storage.

## Prerequisites
- Docker Desktop (running)
- Git

## How to Run
```bash
# Start all services
docker-compose up -d

# Wait ~10 seconds for services to be ready, then test:

# 1. Health checks
curl http://localhost:5000/api/health
curl http://localhost:8000/api/health

# 2. Get customers from Flask (mock server)
curl "http://localhost:5000/api/customers?page=1&limit=5"

# 3. Trigger data ingestion into PostgreSQL
curl -X POST http://localhost:8000/api/ingest

# 4. Get customers from FastAPI (from database)
curl "http://localhost:8000/api/customers?page=1&limit=5"

# 5. Get a single customer
curl http://localhost:5000/api/customers/C001
curl http://localhost:8000/api/customers/C001
```

## Services
| Service | Port | Description |
|---------|------|-------------|
| Flask Mock Server | 5000 | Serves customer JSON data |
| FastAPI Pipeline | 8000 | Ingests data, exposes DB queries |
| PostgreSQL | 5432 | Stores customer records |

## Stop all services
```bash
docker-compose down
```
```

---

## STEP 7: Final Folder Check

Your structure should look exactly like this:
```
customer-pipeline/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/
│   │   └── customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models/
    │   ├── __init__.py
    │   └── customer.py
    ├── services/
    │   ├── __init__.py
    │   └── ingestion.py
    ├── Dockerfile
    └── requirements.txt