# 1639f0c0-4f07-4c84-ac48-b607852ca66d

Generated Django application from legacy system modernization.

## Setup

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## API

API available at: http://localhost:8000/api/

## Admin

Admin available at: http://localhost:8000/admin/

## Testing

```bash
pytest
```

## Docker

```bash
docker-compose up