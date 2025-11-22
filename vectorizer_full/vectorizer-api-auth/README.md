# vectorizer-api-auth
FastAPI API with authentication (JWT), user roles and vectorization endpoint.

## Features
- Register / Login (JWT)
- Roles: user, admin
- Credits system (1 vectorization = 1 credit)
- Endpoint: POST /vectorizar (form 'file') -> returns SVG
- Example input included from your upload: /mnt/data/wd.svg

## Quick start (development)
1. Create virtualenv and install:
   pip install -r requirements.txt

2. Copy `.env.example` to `.env` and set SECRET_KEY.

3. Run migrations (uses SQLite for dev):
   alembic upgrade head

4. Start server:
   uvicorn main:app --reload --port 8000

## Deployment
- Dockerfile included
- CI/CD: GitHub Actions workflow provided to push to Railway
