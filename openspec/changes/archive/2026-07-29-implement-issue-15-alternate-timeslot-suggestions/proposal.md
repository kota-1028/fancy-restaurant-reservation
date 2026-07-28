## Why

When a visitor requests a valid date, guest count, and timeslot but no suitable table is available at that time, the current form only reports that the reservation cannot be made. The planned product expects the system to help visitors recover by suggesting nearby available timeslots instead of leaving them to search manually.

## What Changes

- Add alternate-timeslot suggestions when a reservation submission is otherwise valid but the selected timeslot has no suitable available table.
- Keep existing reservation validation, 14-day booking-window rules, smallest-fit table assignment, and completion redirect behavior unchanged.
- Display suggestions on the reservation form in accessible feedback near the no-table-available message.
- Do not automatically change the submitted timeslot or create a reservation at an alternate time.

## Capabilities

### New Capabilities

- None.

### Modified Capabilities

- `reservation-basic-views`: Add observable behavior for finding and returning nearest available alternate timeslots after an unavailable submitted timeslot.
- `reservation-interface`: Add accessible presentation behavior for showing alternate-timeslot suggestions on the reservation form.

## Impact

- Affects reservation-processing logic, likely in `src/fancy_restaurant_reservation/reservations/views.py` and any extracted helper or service used by that view.
- Affects the reservation form template and possibly stylesheet for suggestion display.
- Adds or updates Django view/template tests covering alternate suggestions and no-suggestion cases.
- Does not require model, migration, authentication, URL, or dependency changes.
