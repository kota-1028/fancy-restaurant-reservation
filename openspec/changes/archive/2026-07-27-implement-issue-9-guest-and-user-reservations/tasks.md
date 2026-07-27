## 1. Data Model

- [x] 1.1 Update `Reservation` so `user` is optional and `guest_name` is stored for reservation display/contact identity.
- [x] 1.2 Add a Django migration that preserves existing rows while adding `guest_name` and allowing guest-only reservations.
- [x] 1.3 Update model string/admin behavior to identify authenticated reservations by username and guest reservations by guest name.

## 2. Reservation Form And Processing

- [x] 2.1 Add a `ReservationForm` option such as `require_guest_name` that adds and requires guest name only for unauthenticated users, with whitespace-only validation and accessible widget metadata.
- [x] 2.2 Update `reservation_process` to accept unauthenticated valid POSTs, save guest-only reservations, attach `request.user` only when authenticated, and ignore submitted guest names from authenticated users.
- [x] 2.3 Preserve existing smallest-fit table assignment, duplicate timeslot protection, invalid-form rendering, and GET 405 behavior.

## 3. Templates And Interface

- [x] 3.1 Render the guest-name control, help text, required-state guidance, and field errors only when the form includes the field.
- [x] 3.2 Ensure invalid guest-name submissions display accessible feedback consistently with existing form fields.

## 4. Tests And Documentation

- [x] 4.1 Update model tests for authenticated and guest reservation persistence and readable labels.
- [x] 4.2 Update form tests for the guest-name field, required validation, whitespace-only rejection, and widget accessibility attributes.
- [x] 4.3 Update view tests for unauthenticated successful reservations, authenticated user association, invalid submissions, and existing table-assignment behavior.
- [x] 4.4 Update README or other developer documentation if the documented project status changes.

## 5. Verification

- [x] 5.1 Run `uv sync`.
- [x] 5.2 Run `uv run ruff format --check .`.
- [x] 5.3 Run `uv run ruff check .`.
- [x] 5.4 Run `uv run pytest`.
