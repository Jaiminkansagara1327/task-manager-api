#!/bin/bash

# Exit on error
set -o errexit

# Install dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --no-input

# Run database migrations
python manage.py migrate

# Start gunicorn server
gunicorn core.wsgi:application --bind 0.0.0.0:$PORT
