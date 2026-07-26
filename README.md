# Fancy Restaurant Reservation System

## Status

This repository is a Python 3.13 scaffold for a future Django restaurant
reservation application. It currently provides a small Python package, a
smoke test, and local quality tooling. Django, database configuration, models,
views, templates, migrations, and reservation behavior are not implemented.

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
├── tests/                             # pytest suite
├── openspec/                          # Specifications and change artifacts
├── AGENTS.md                          # Coding-agent workflow
├── pyproject.toml                     # Package and quality-tool configuration
├── uv.lock                            # Locked dependencies
└── README.md                          # Developer documentation
```

For contribution conventions and specification ownership, see `AGENTS.md` and
`openspec/config.yaml`.
