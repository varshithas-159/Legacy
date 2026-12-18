# modernizeduserauthapp - Modernized FastAPI Application

Production-grade behavioral modernization preserving 100% of legacy business rules, Struts Actions, Services, FormBeans, and DAOs.

## Architecture

- **Routers (`app/routers/`)**: Struts Actions converted to FastAPI route handlers.
- **Services (`app/services.py`)**: Business domain logic converted from `*Service.java`, `*EJB.java`, and COBOL routines.
- **Schemas (`app/schemas.py`)**: FormBeans and DTOs converted to Pydantic models with field validation.
- **Repositories (`app/repositories.py`)**: DAOs converted to concrete SQLAlchemy data access repositories.
- **Security (`app/security.py`)**: JAAS Principals and Role verification (`require_role("SIE")`).
- **Database (`app/database.py`)**: SQLAlchemy session lifecycle and migration engine.

## Setup & Running

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

- API Base URL: `http://localhost:8000/api`
- Interactive OpenAPI Docs: `http://localhost:8000/docs`
- Health Check: `http://localhost:8000/health`

## Running Tests

```bash
pytest