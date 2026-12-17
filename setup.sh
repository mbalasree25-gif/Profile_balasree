#!/usr/bin/env bash
# One-command local setup for Linux / macOS
set -e
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
echo "Create your admin login:"
python manage.py createsuperuser
python manage.py runserver
