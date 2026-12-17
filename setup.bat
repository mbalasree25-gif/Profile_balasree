@echo off
REM One-command local setup for Windows
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
echo Create your admin login:
python manage.py createsuperuser
python manage.py runserver
