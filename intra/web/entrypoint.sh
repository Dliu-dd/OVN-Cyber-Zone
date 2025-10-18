#!/bin/sh

python3 /app/test.py
exec gunicorn -b 0.0.0.0:80 --access-logfile=- app:app
