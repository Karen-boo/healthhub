#!/bin/sh

# Wait for database to be ready
echo "Waiting for MariaDB..."
while ! nc -z db 3306; do
  sleep 1
done

echo "MariaDB started. Running Seeder..."
python seed.py

echo "Starting FastAPI Server..."
exec uvicorn main:app --host 0.0.0.0 --port 8000