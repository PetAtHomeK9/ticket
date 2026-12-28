# Skyward

Django flight-search and itinerary interface.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
$env:DJANGO_DEBUG = "true"
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Render

Push this repository to GitHub, create a Render Web Service, and select the repository. Render can use `render.yaml`, or configure:

- Build: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
- Start: `gunicorn flight_demo.wsgi:application`

Set `DJANGO_SECRET_KEY` in Render. `DJANGO_ALLOWED_HOSTS` can be left unset for `*.onrender.com`, or set to a comma-separated host list.

This project uses SQLite by default. Render's local filesystem is ephemeral, so bookings and database changes may be lost when the service restarts or redeploys. Use a managed database for persistent production data.
