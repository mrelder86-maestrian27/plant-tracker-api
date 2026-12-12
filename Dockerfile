FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD flask db upgrade && gunicorn 'plant_tracker:create_app()' --bind 0.0.0.0:${PORT:-8000}