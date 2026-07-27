## Why

The current reservation flow only persists reservations for authenticated users, which blocks walk-up public booking from the existing unauthenticated reservation form. Supporting both guest and authenticated-user reservations lets visitors complete the public flow now while preserving user ownership for future account history.

## What Changes

- Allow unauthenticated visitors to submit the reservation form and create a reservation using a required guest name.
- Continue attaching reservations to `request.user` when the submitter is authenticated, without requiring or saving a guest name.
- Update reservation persistence so a reservation can represent either an authenticated user or a named guest.
- Add guest-name validation and accessible form presentation only for unauthenticated visitors.
- Preserve existing date, guest-count, timeslot, smallest-fit table assignment, and conflict-prevention behavior.
- Do not add registration, login, logout, account management, or reservation-history pages in this change.

## Capabilities

### New Capabilities


### Modified Capabilities

- `reservation-data-model`: Reservation records may be owned by an authenticated user or identified by a guest name.
- `reservation-basic-views`: Reservation form and processing behavior must support unauthenticated guest submissions and authenticated user submissions.
- `reservation-interface`: The public form must present the guest-name input and related validation feedback accessibly.

## Impact

- Affected code: `Reservation` model, new migration, reservation form, reservation-processing view, templates, admin display, and reservation tests.
- Database impact: make the reservation user relation optional and add a blank/default guest-name field for guest reservations.
- API/URL impact: no route changes; existing named URLs and paths remain in place.
- Dependency impact: no new runtime dependencies beyond the existing Django stack.
