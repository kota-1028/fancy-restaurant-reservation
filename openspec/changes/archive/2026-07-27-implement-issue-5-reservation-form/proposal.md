## Why

The reservation flow currently exposes placeholder endpoints but does not provide a usable Django form for collecting reservation details. Issue 5 moves the project from callable pages toward a real booking workflow by adding form rendering and server-side validation for reservation input.

## What Changes

- Add a Django reservation form for guest count, reservation date, and timeslot input.
- Render the form from the existing `/reservations/new/` page using available `Timeslot` records.
- Validate submitted reservation data on the server, including positive guest count, required fields, existing timeslot selection, and reservation date within the allowed 14-day booking window.
- Select the smallest available `RestaurantTable` that can accommodate the requested guest count.
- Save valid submissions as `Reservation` records using the authenticated request user as `Reservation.user`.
- Return the form with validation errors for invalid submissions instead of redirecting unconditionally.
- Redirect valid submissions to the existing reservation completion page without implementing authentication pages, HTMX, CSS, unavailable-timeslot suggestions, or reservation history in this change.

## Capabilities

### New Capabilities

- None.

### Modified Capabilities

- `reservation-basic-views`: Replace the placeholder reservation form and unconditional submit behavior with a real Django form page and validated form submission flow.

## Impact

- Affects reservation view code, URL-backed form processing, tests, and possibly templates, a `forms.py` module, or a small service in the `reservations` app.
- Uses the existing Django dependency, `Timeslot`, `RestaurantTable`, `Reservation`, authenticated request user, and current named URLs.
- Does not change database schema, migrations, authentication pages, HTMX behavior, CSS, unavailable-timeslot suggestions, or reservation history.
