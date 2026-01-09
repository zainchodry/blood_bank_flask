# Blood Bank Flask

Simple blood bank management web app built with Flask, demonstrating user roles, donations, requests and basic inventory management.

## Features

- User registration and login (roles: admin, staff, doctor, donor, requester)
- Donate blood and list donations
- Staff approval workflow that updates blood stock
- Basic templates for dashboard, donations, requests and authentication

## Quickstart

Requirements: Python 3.8+ and a virtual environment.

1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies (create a `requirements.txt` if you like):

```bash
pip install flask flask-login flask-sqlalchemy werkzeug
```

3. Run the app (from project root):

```bash
export FLASK_APP=run.py
flask run
```

Open http://127.0.0.1:5000

## Important files

- [run.py](run.py): Application entry point.
- [app/**init**.py](app/__init__.py): Flask app factory and blueprint registration.
- [app/routes](app/routes): Route blueprints for auth, admin, staff, donor, requester, doctor.
- [app/models.py](app/models.py): SQLAlchemy models.
- [app/utils.py](app/utils.py): Helper functions and access control (role checks).
- [templates/](templates): Jinja2 templates used by the app.

## Notes & recent fixes

- The `role_required` decorator was updated to accept multiple roles so views visible to several roles do not return HTTP 403 unexpectedly. See `app/utils.py`.
- The `donations` view in `app/routes/staff_routes.py` is exposed to `staff`, `admin`, and `doctor` (approval remains restricted to `staff`).
- Template link `/staff/approve/{{ d.id }}` works, but it's recommended to use `url_for('staff.approve_donation', id=d.id)` in `templates/donations.html` for better URL generation.

## Database

This project uses SQLAlchemy (`Flask-SQLAlchemy`). Configure your database in `config.py` (for example, `sqlite:///instance/app.db`), then create the DB (or use Flask-Migrate if you add migrations).

## Next steps / Suggestions

- Create a `requirements.txt` and consider using `Flask-Migrate` for schema migrations.
- Replace hardcoded links in templates with `url_for` calls.
- Add tests and a basic CI workflow.

## Contributing

PRs are welcome. Create issues for bugs or feature requests.

## License

This project is provided as-is for learning purposes.
