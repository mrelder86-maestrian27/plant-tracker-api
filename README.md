# Plant Tracker API

A Flask REST API for tracking plants.

## Setup

1. Create and activate a virtual environment:
    python3 -m venv venv
    source venv/bin/activate

2. Install dependencies (use `pip install -r requirements.txt` if present, or install directly):
    pip install flask flask-sqlalchemy flask-migrate python-dotenv

3. Create your local `.env` file from `.env.example`:
    cp .env.example .env

4. Start the Flask development server :
    flask --app plant_tracker run

## Environment Variables

Configure these keys in your local `.env` file (see `.env.example`):
- `JWT_SECRET` - Secret key used by the app (for example, `changeme` locally)
- `DATABASE_URL` - Optional database URI (defaults to `sqlite:///dev.db` in development)

## Migrations

No database migrations yet; nothing to run.