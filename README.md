# Fancy Restaurant Reservation System

## Status

This repository provides a Django foundation for a restaurant reservation
application. It includes a local SQLite database, Django admin, and persistent
restaurant table, timeslot, and reservation models. It also includes a public
reservation form and completion flow for unauthenticated guest reservations and
authenticated-user reservations, plus a shared, responsive template and stylesheet
interface. Authentication pages and reservation history are not yet implemented.

The planned application will accept guest counts, dates within 14 days, and
timeslots; assign the smallest suitable available table; suggest nearby
timeslots when needed; and support registration, login, and reservation
history. Accepted behavior is defined in `openspec/specs/` as it is added.

## Prerequisites

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/)
- Git

## Setup

Synchronize the locked development environment from the repository root:

```bash
uv sync
```

## Commands

Run the full local quality workflow in this order:

```bash
uv sync
uv run ruff format --check .
uv run ruff check .
uv run pytest
```

Apply automated formatting or safe lint fixes when appropriate, then rerun the
checks above:

```bash
uv run ruff format .
uv run ruff check --fix .
```

Run the current package entry point with:

```bash
uv run fancy-restaurant-reservation
```

Apply the local database migrations with:

```bash
uv run python manage.py migrate
```

Run Django's system checks with:

```bash
uv run python manage.py check
uv run python manage.py test fancy_restaurant_reservation.reservations
```

Start the development server, including the Django admin at `/admin/`, with:

```bash
uv run python manage.py runserver
```

`pytest` prints a missing-lines coverage report and generates an HTML report
in `htmlcov/`.

## Generated Artifacts

Git ignores the virtual environment, Python bytecode, Ruff and pytest caches,
coverage data and `htmlcov/`, build outputs, environment files, and standard
local Django artifacts such as `db.sqlite3`, `media/`, `staticfiles/`, and
`local_settings.py`.

## Project Layout

```text
fancy-restaurant-reservation/
├── src/fancy_restaurant_reservation/  # Current Python package
│   └── reservations/                  # Django app, templates, and static CSS
├── manage.py                          # Django management entry point
├── tests/                             # pytest suite
├── openspec/                          # Specifications and change artifacts
├── AGENTS.md                          # Coding-agent workflow
├── pyproject.toml                     # Package and quality-tool configuration
├── uv.lock                            # Locked dependencies
└── README.md                          # Developer documentation
```

For contribution conventions and specification ownership, see `AGENTS.md` and
`openspec/config.yaml`.
