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

### Running with Docker Compose

* Copy `.env.example` to `.env` (`cp .env.example .env`) and fill in your values for `JWT_SECRET`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, and `DATABASE_URL`.
* Start the `web` and `db` containers with `docker compose up --build` (add `-d` to run in detached mode).
* Run database migrations inside the container with `docker compose exec web flask --app plant_tracker db upgrade`.
* Verify the API is healthy by visiting or running `curl http://localhost:8000/simple/health`.
* Test the full flow by registering a user (`POST /auth/register`), logging in (`POST /auth/login`), and creating a plant (`POST /plants`).
* Confirm data persistence by running `docker compose down` and `docker compose up -d`, then calling `GET /plants` to verify your saved plant is still there.