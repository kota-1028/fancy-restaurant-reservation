# Agent Guide

## Current State

Fancy Restaurant Reservation System is a Python 3.13 scaffold. It contains
the `src/fancy_restaurant_reservation` package, a smoke test in `tests`, and
uv, Ruff, pytest, and pytest-cov configuration. Django is not installed or
initialized; do not assume Django settings, models, views, forms, templates,
or migrations exist.

The planned product is a Django application for restaurant reservations. Its
accepted behavior will include guest and 14-day date validation, smallest-fit
table assignment, unavailable-timeslot suggestions, authentication, history,
and concurrent-booking prevention. `RestaurantTable` is the intended model
name. Treat these as planned behavior until a relevant accepted specification
and implementation exist.

## Sources And Documentation

- `openspec/specs/` is the canonical source for accepted technical and runtime
  behavior.
- `openspec/changes/` contains proposed and in-progress changes; read the
  applicable change artifacts before implementing their tasks.
- `openspec/config.yaml` supplies project-level OpenSpec context and
  conventions.
- `README.md` is the developer entry point for prerequisites, setup, commands,
  generated artifacts, and repository layout.
- This file is the repository-level operational guide for coding agents.

Use `openspec/notes/` only for non-normative ideas and backlog notes. Promote
accepted decisions into specifications. Update the relevant specification,
this guide, and README when accepted behavior or the development workflow
changes.

## Working Conventions

- Examine relevant code and documentation before editing.
- Prefer small, targeted changes and reuse existing code where appropriate.
- Keep reusable Django business logic in services, keep request handlers thin,
  and use Django forms and the ORM when Django work begins.
- Use database transactions where reservation concurrency matters; never edit
  committed migrations.
- Use semantic, keyboard-accessible, responsive HTML and keep business logic
  out of templates.
- When changing a model, inspect migrations, forms, admin, services, and
  tests. When changing reservation logic, authentication, URLs, or forms,
  inspect their coupled behavior and tests.
- Add or update tests for changed behavior and run the relevant checks.

## Quality Workflow

Run this ordered workflow from the repository root:

1. `uv sync`
2. `uv run ruff format --check .`
3. `uv run ruff check .`
4. `uv run pytest`

Use `uv run ruff format .` or `uv run ruff check --fix .` only when applying
their respective automated fixes, then rerun the checks. Pytest writes the
configured terminal coverage report and `htmlcov/` report; generated caches
and reports are ignored by Git.

## Maintenance Boundary

Changes limited to instructions, documentation, local skills, ignore rules,
or development-tool configuration must not add Django dependencies, runtime
configuration, reservation models, views, templates, migrations, or other
application features.
