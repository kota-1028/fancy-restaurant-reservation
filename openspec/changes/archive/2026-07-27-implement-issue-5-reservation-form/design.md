## Context

The project already has a Django project, a `reservations` app, persistent `RestaurantTable`, `Timeslot`, and `Reservation` models, and minimal callable reservation views. The current reservation form page returns placeholder text and the processing endpoint redirects every `POST` without validating input or saving a reservation.

Issue 5 should introduce the first real form-backed reservation flow while matching the existing data model. The form collects only the fields users can provide for the current `Reservation` model: guest count, reservation date, and timeslot. The system derives `Reservation.user` from the authenticated request user and derives `Reservation.table` by selecting the smallest available `RestaurantTable` that can accommodate the guest count.

## Goals / Non-Goals

**Goals:**

- Add a Django form class for reservation input validation.
- Render the reservation form on the existing `/reservations/new/` endpoint.
- Process submissions through the existing `/reservations/create/` endpoint.
- Validate positive guest count, reservation date within the next 14 days, and an existing timeslot.
- Select the smallest available `RestaurantTable` that can accommodate the submitted guest count for the submitted date and timeslot.
- Save a valid `Reservation` with `user=request.user`, the selected table, reservation date, timeslot, and guest count only when the submission user is authenticated.
- Permit unauthenticated visitors to view the reservation form with `GET /reservations/new/`.
- Reject unauthenticated `POST /reservations/create/` submissions with HTTP 403 without creating a `Reservation`.
- Preserve the existing named URL contract and completion redirect for valid submissions.

**Non-Goals:**

- Add a guest name field or store guest names on reservations.
- Suggest alternate timeslots.
- Add authentication pages, registration, or reservation history.
- Add login redirects or authentication URL configuration.
- Change the database schema or migrations.
- Add HTMX or CSS beyond minimal accessible form markup.

## Decisions

- Use a dedicated `ReservationForm` in the `reservations` app instead of validating directly in the view. This follows the project convention to use Django forms for input validation and keeps view functions thin.
- Use a regular `forms.Form` instead of a `ModelForm`. The submitted fields are only `guest_count`, `reservation_date`, and `timeslot`; `Reservation.user` comes from `request.user`, and `Reservation.table` is selected by application logic.
- Populate timeslot choices from `Timeslot.objects.order_by("start_time")`. This validates against persisted timeslots without introducing seed data or hard-coded runtime behavior.
- Select eligible tables by filtering `RestaurantTable.capacity >= guest_count`, excluding tables already reserved for the submitted date and timeslot, and ordering by capacity then table number. The first result is the smallest available table with deterministic tie-breaking.
- Create the `Reservation` only after form validation and table selection succeed. The saved row must include `user=request.user`, the selected table, reservation date, timeslot, and guest count.
- Require an authenticated user before processing reservation creation. An unauthenticated `POST /reservations/create/` returns HTTP 403 before saving and does not redirect to a login page.
- Keep form submission on the existing `reservation_process` URL. This preserves the accepted route names while replacing only the placeholder behavior behind them.
- Render invalid submissions with HTTP 200 on the reservation form page. This is the standard Django form flow and allows tests to assert visible field errors without adding new routes.
- Keep `GET /reservations/new/` publicly accessible so visitors can see the form before authentication behavior is implemented elsewhere.

## Risks / Trade-offs

- Empty development databases may render a form with no timeslot choices -> Tests should create required `Timeslot` records, and the UI can still display validation errors when a timeslot is required.
- Empty or fully booked development databases may have no eligible table -> The submission should remain invalid and re-render the form with a non-field error instead of saving a partial reservation.
- Concurrent submissions can race between table lookup and save -> This issue uses the existing unique constraint as a safety net, but broader concurrent-booking prevention remains outside this change.
- Date validation depends on the current date -> Tests should use Django's timezone date or isolate the date window to avoid hard-coded stale dates.
