#!/bin/bash
set -e

DB_HOST="${DB_HOST:-database}"
DB_USER="${DB_USER:-admin}"
DB_PWD="${DB_PWD:-klnFe5oVOI1c6dn3Aub6hkBeI}"
DB_NAME="${DB_NAME:-mangawelt}"
DB_PORT="${DB_PORT:-5432}"

echo "Waiting for database to be ready..."
until python -c "import psycopg2; psycopg2.connect(host='${DB_HOST}', user='${DB_USER}', password='${DB_PWD}', dbname='${DB_NAME}', port='${DB_PORT}')" 2>/dev/null; do
  echo "Database is unavailable - sleeping"
  sleep 1
done

echo "Database is ready!"

echo "Running makemigrations..."
python manage.py makemigrations --noinput

echo "Running migrate..."
python manage.py migrate --noinput

echo "Starting cron..."
cron

echo "Starting Django server..."
exec python manage.py runserver 0.0.0.0:8000
