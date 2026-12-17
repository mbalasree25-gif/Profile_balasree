#!/usr/bin/env bash
# Used by Render (or any PaaS): installs, collects static files, migrates.
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py seed_demo
