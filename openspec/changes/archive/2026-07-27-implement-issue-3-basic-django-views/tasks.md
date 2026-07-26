## 1. Tests First

- [x] 1.1 Add view tests for `GET /`, `GET /reservations/`, `GET /reservations/new/`, and `GET /reservations/complete/` returning HTTP 200 with minimal identifying content.
- [x] 1.2 Add processing tests proving `POST /reservations/create/` redirects to `/reservations/complete/` and `GET /reservations/create/` returns HTTP 405.
- [x] 1.3 Add URL tests proving `home`, `reservation_list`, `reservation_create`, `reservation_process`, and `reservation_complete` reverse to the specified paths and resolve to the intended view functions.

## 2. View And URL Implementation

- [x] 2.1 Add function-based reservation views for home, reservation list, reservation form page, reservation processing, and reservation completion with only minimal hard-coded responses or minimal templates.
- [x] 2.2 Add a reservation app URL configuration containing the named URL patterns for `/reservations/`, `/reservations/new/`, `/reservations/create/`, and `/reservations/complete/`.
- [x] 2.3 Wire the home page and reservation app URLs into the project URL configuration so the specified paths are callable.
- [x] 2.4 Ensure reservation processing accepts only `POST`, ignores placeholder form payload details, and redirects by URL name to `reservation_complete` without creating or validating a persisted reservation.

## 3. Documentation And Verification

- [x] 3.1 Update the OpenSpec project specification with each callable URL, accepted HTTP method, arguments, returned response, and redirect behavior.
- [x] 3.2 Run `uv sync`.
- [x] 3.3 Run `uv run ruff format --check .`.
- [x] 3.4 Run `uv run ruff check .`.
- [x] 3.5 Run `uv run pytest`.
- [x] 3.6 Run `uv run python manage.py check`.
