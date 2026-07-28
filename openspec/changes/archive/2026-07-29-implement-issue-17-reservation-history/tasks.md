## 1. Reservation History Tests

- [x] 1.1 Add URL/view tests that authenticated users can open `/reservations/history/` with URL name `reservation_history`.
- [x] 1.2 Add access-control tests that unauthenticated visitors are redirected to login with a local `next` parameter.
- [x] 1.3 Add content-scope tests covering own reservations, other-user reservations, guest reservations, required reservation fields, empty state, and newest-first ordering.
- [x] 1.4 Add shared-navigation tests covering authenticated history-link visibility and unauthenticated absence.

## 2. Reservation History Implementation

- [x] 2.1 Add the `reservation_history` route at `/reservations/history/`.
- [x] 2.2 Add a login-required view that queries only `Reservation` records for `request.user` and applies deterministic newest-first ordering.
- [x] 2.3 Add a semantic reservation-history template that shows reservation date, timeslot, guest count, assigned table, and an empty state.
- [x] 2.4 Update shared navigation to show the reservation-history link only to authenticated users.

## 3. Documentation And Verification

- [x] 3.1 Update README or relevant documentation if public routes or implemented behavior summaries mention reservation history.
- [x] 3.2 Run `uv sync`.
- [x] 3.3 Run `uv run ruff format --check .`.
- [x] 3.4 Run `uv run ruff check .`.
- [x] 3.5 Run `uv run pytest`.
