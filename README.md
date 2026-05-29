# EcoVolt Platform

EcoVolt is a full-stack AI-powered E-Waste Management Ecosystem built with Flask, MySQL, and a modern frontend architecture.

## Backend Architecture

- `backend/` - Flask backend package
  - `app.py` - application factory, blueprint registration, logging, and error handling
  - `config.py` - environment-driven configuration
  - `extensions.py` - shared Flask extensions (SQLAlchemy, LoginManager)
  - `models/` - automatic MySQL table reflection and model mapping
  - `auth/` - authentication routes, services, role-based decorators
  - `routes/` - dashboard, notifications, reports, workflow routes
  - `api/` - REST API endpoints for mobile and future integrations
  - `services/` - domain services for notifications, reports, pickups, rewards
  - `ai/` - AI chat and future ML integration placeholder
  - `templates/` - Jinja2 views for auth and dashboards
  - `static/` - CSS and JS assets

## Getting Started

1. Copy `.env.example` to `.env` in `backend/` and update your values.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application from the project root:

```bash
python backend/run.py
```

4. Open `http://127.0.0.1:5000/auth/login`

## Environment Variables

- `SECRET_KEY`
- `SECURITY_PASSWORD_SALT` (for token generation)
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`
- `DB_NAME`
- `DB_DRIVER`
- `ECOVOLT_ENV`
- `SQLALCHEMY_DATABASE_URI` (optional advanced override)
- `MAIL_SERVER`, `MAIL_PORT`, `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_USE_TLS`
- `FRONTEND_URL` (optional, used in email links)

## Notes

- The backend uses SQLAlchemy automap to reflect existing tables prefixed with `evdb_` in `ecovolt_db`.
- Authentication is handled with hashed passwords, sessions, and role-based decorators.
- Blueprints are structured for scale and future mobile API expansion.
- Error handling and logging are configured for production readiness.
