## 1. Form Implementation

- [x] 1.1 Add a `ReservationForm` in the reservations app with only `guest_count`, `reservation_date`, and `timeslot` fields.
- [x] 1.2 Validate required fields, positive guest count, existing timeslot selection, and reservation date from today through 14 days from today.
- [x] 1.3 Ensure timeslot choices are loaded from `Timeslot` records ordered by start time.

## 2. View and Template Flow

- [x] 2.1 Update `reservation_create` to instantiate and render the reservation form for `GET /reservations/new/`.
- [x] 2.2 Update `reservation_process` to return HTTP 403 for unauthenticated `POST /reservations/create/` submissions before creating any `Reservation`, without adding login redirects, authentication pages, registration pages, or authentication URL configuration.
- [x] 2.3 For authenticated submissions, update `reservation_process` to bind submitted data, use `request.user` as `Reservation.user`, select the smallest available `RestaurantTable` that can fit `guest_count`, save a valid `Reservation`, redirect valid submissions to `reservation_complete`, and render invalid submissions with errors.
- [x] 2.4 Add minimal accessible template markup for the reservation form and validation errors without adding HTMX or CSS.

## 3. Tests and Documentation

- [x] 3.1 Add form unit tests for valid input and each validation failure path, asserting the form exposes only `guest_count`, `reservation_date`, and `timeslot`.
- [x] 3.2 Update reservation view tests for unauthenticated form rendering, available timeslot options, smallest-fit table selection, reservation persistence with the authenticated user, valid submission redirect, invalid submission errors, unauthenticated POST returning HTTP 403 without creating a `Reservation`, and existing `GET` rejection behavior. Valid submission tests must authenticate a test user with Django test client `force_login()`.
- [x] 3.3 Update README or developer notes only if the implemented workflow changes documented setup, commands, or current status.
- [x] 3.4 Run `uv sync`, `uv run ruff format --check .`, `uv run ruff check .`, and `uv run pytest`.
