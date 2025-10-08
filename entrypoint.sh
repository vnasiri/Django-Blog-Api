#!/bin/bash

# Apply database migrations
echo "Apply database migrations"
python3 manage.py makemigrations
python3 manage.py migrate 

# Collect all static files to the root directory
python3 manage.py collectstatic --no-input

python3 manage.py fill_db

# Start server
echo "Starting server"
gunicorn --bind 0.0.0.0:8000 --workers 3 myblog.wsgi:application