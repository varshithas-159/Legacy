# legacy_java_repo (FastAPI + PostgreSQL)

Generated from the source repository. See `docs/traceability.json` for the source-to-target mapping.

## Run

    pip install -r requirements.txt
    cp .env.example .env   # then set POSTGRES_PASSWORD
    uvicorn app.main:app --reload

## Test

    pytest