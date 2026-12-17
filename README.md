# Django Portfolio (black & white minimalist)

Stack: Django · SQLite · HTML/CSS/JS · WhiteNoise · Gunicorn

## 1. Run on localhost
Windows: double-click/run `setup.bat`  |  Linux/macOS: `./setup.sh`

It creates a virtualenv, installs packages, migrates the DB, adds placeholder content and asks you to create an admin user, then starts the server.
- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/  (also the **Admin Login →** button in the top menu)

Next time: activate the venv and run `python manage.py runserver`.

## 2. Add your details
Log in to `/admin/` → edit **Profile** (name, photo, CV PDF, links, about), then **Skills**, **Projects**, **Experiences**. Messages from the contact form appear under **Contact messages**. Use the `order` field to arrange items.

## 3. Host on the internet

### Option A — PythonAnywhere (free, easiest, keeps SQLite + uploads)
1. Create an account at pythonanywhere.com → Bash console: upload/unzip the project.
2. `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
3. Web tab → Add new web app → Manual configuration → set the virtualenv path.
4. In the WSGI file add:
   ```python
   import os, sys
   sys.path.insert(0, "/home/YOURNAME/portfolio")
   os.environ["DJANGO_SETTINGS_MODULE"] = "portfolio_site.settings"
   os.environ["DJANGO_DEBUG"] = "0"
   os.environ["DJANGO_SECRET_KEY"] = "put-a-long-random-string-here"
   os.environ["DJANGO_ALLOWED_HOSTS"] = "YOURNAME.pythonanywhere.com"
   os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = "https://YOURNAME.pythonanywhere.com"
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
5. In the console: `python manage.py migrate && python manage.py seed_demo && python manage.py createsuperuser && python manage.py collectstatic`
6. Web tab → Static files: map `/static/` → `/home/YOURNAME/portfolio/staticfiles`. Reload.

### Option B — Render.com (free tier, from GitHub)
Push to GitHub → New **Web Service** → Build: `./build.sh` → Start: `gunicorn portfolio_site.wsgi`.
Env vars: `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY=<random>`, `DJANGO_ALLOWED_HOSTS=<yourapp>.onrender.com`, `DJANGO_CSRF_TRUSTED_ORIGINS=https://<yourapp>.onrender.com`.
Free instances have an ephemeral disk: SQLite data and uploaded images reset on redeploy. Attach a paid persistent disk (mount it and point the DB/media there) or use PythonAnywhere for permanence.

### Option C — Quick public link from your own PC
Run the site locally, then `ngrok http 8000` (or `cloudflared tunnel --url http://localhost:8000`) and add the given hostname to `DJANGO_ALLOWED_HOSTS` and `https://hostname` to `DJANGO_CSRF_TRUSTED_ORIGINS`.

## Environment variables
| Name | Default | Purpose |
|---|---|---|
| DJANGO_DEBUG | 1 | set 0 in production |
| DJANGO_SECRET_KEY | dev key (debug only) | required when DEBUG=0 |
| DJANGO_ALLOWED_HOSTS | localhost,127.0.0.1 | comma separated |
| DJANGO_CSRF_TRUSTED_ORIGINS | — | comma separated, with https:// |
| DJANGO_HTTPS | 1 | with DEBUG=0 forces HTTPS; set 0 to test production mode on http locally |
| DJANGO_TIME_ZONE | Asia/Kolkata | |

Generate a key: `python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"`

## Tests
`python manage.py test`
