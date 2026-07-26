## 1. Django Foundation

- [x] 1.1 Add Django to the project dependencies and synchronize the environment with uv.
- [x] 1.2 Create the Django project and reservation application under `src/`, configure the app, SQLite database, root URLs, and standard management entry point.
- [x] 1.3 Confirm Django system checks pass and the development server starts with the configured settings.

## 2. Reservation Data Model

- [x] 2.1 Implement `RestaurantTable` with unique table number, positive seating capacity, and a readable string representation.
- [x] 2.2 Implement `Timeslot` with a unique start time and a readable string representation.
- [x] 2.3 Implement `Reservation` with user, table, reservation date, timeslot, and positive guest-count fields; add the table-date-timeslot uniqueness constraint and readable string representation.
- [x] 2.4 Register all reservation models in Django admin and create the initial migration.

## 3. Tests And Documentation

- [x] 3.1 Add Django database tests covering model persistence, relationships, string representations, and uniqueness constraints.
- [x] 3.2 Update the accepted `reservation-data-model` project specification with the implemented requirements.
- [x] 3.3 Update README setup and command documentation for Django database migration and development-server use.

## 4. Verification

- [x] 4.1 Run `uv sync`.
- [x] 4.2 Run `uv run ruff format --check .` and `uv run ruff check .`.
- [x] 4.3 Run `uv run pytest` and Django migration/system checks.
- [x] 4.4 Run a startup-only development-server smoke check and confirm it starts without configuration errors.
