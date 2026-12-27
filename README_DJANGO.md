# SpendSmart Django backend

A Django 5-compatible REST backend for the existing SpendSmart frontend. It uses PostgreSQL when `DATABASE_URL` is a PostgreSQL URL and automatically falls back to SQLite for local development and tests. Session authentication is enabled by default; the auth endpoints are registration, login, logout, and profile.

## Setup

```bash
cd django_backend
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

The site root `/` returns a service landing response. The API is rooted at `/api/`; health is available at `/health/`. Main endpoints include `/api/auth/register/`, `/api/auth/login/`, `/api/auth/profile/`, `/api/transactions/`, `/api/budgets/`, `/api/savings-goals/`, `/api/recurring-expenses/`, `/api/dashboard/`, `/api/transactions/export/`, `/api/calculators/interest/`, and `/api/assistant/`.

The assistant is intentionally a safe deterministic stub. Replace its implementation in `finance/views.py` with an approved LLM provider integration. Never commit `.env` or production secrets.

Run checks with `python manage.py check` and tests with `python manage.py test`.

For production, set `DEBUG=False`, provide a strong `SECRET_KEY`, set `ALLOWED_HOSTS`, configure a PostgreSQL `DATABASE_URL`, run `python manage.py migrate && python manage.py collectstatic --noinput`, and start with the included `Procfile` (`gunicorn config.wsgi:application`).

### Vercel deployment

Vercel automatically sets `VERCEL=1`. The settings accept `*.vercel.app` and `*.now.sh` hostnames automatically, so the `DisallowedHost` error for a Vercel deployment URL is handled by this package. Redeploy after uploading the updated files. Add `DATABASE_URL`, `SECRET_KEY`, `DEBUG=False`, and any custom `ALLOWED_HOSTS` values in Vercel Project Settings → Environment Variables.
