## 1. Availability Logic

- [x] 1.1 Add or extract a reusable helper that returns the smallest available fitting table for a date, timeslot, and guest count using the existing assignment ordering.
- [x] 1.2 Add or extract a reusable helper that returns available timeslots for a date and guest count using the same availability rule.
- [x] 1.3 Add a helper that returns up to three alternate timeslots, excluding the requested timeslot and ordering by closest start time with earlier ties first.
- [x] 1.4 Update the existing HTMX available-times endpoint to use the shared available-timeslot helper without changing its response contract.

## 2. Reservation Flow

- [x] 2.1 Update `reservation_process` to use the shared table-assignment helper for successful reservations.
- [x] 2.2 When a valid submission has no available table at the requested timeslot, compute alternate suggestions for the same date and guest count.
- [x] 2.3 Pass alternate suggestions to the reservation form template only for valid no-table-available submissions.
- [x] 2.4 Preserve existing behavior for invalid form submissions, successful reservation redirects, authenticated guest-name handling, and unauthenticated guest reservations.

## 3. Presentation

- [x] 3.1 Render alternate suggestions in the reservation form feedback area with a clear heading or label.
- [x] 3.2 Avoid rendering an empty suggestion section when no alternates exist.
- [x] 3.3 Add minimal stylesheet updates only if needed to keep the suggestion list readable and consistent with the existing form UI.

## 4. Tests And Verification

- [x] 4.1 Add view tests for suggested alternate timeslots ordered by closeness, excluding the unavailable requested timeslot.
- [x] 4.2 Add a view test for no alternate suggestions when all suitable timeslots are unavailable.
- [x] 4.3 Add a view test confirming invalid reservation input does not display alternate suggestions.
- [x] 4.4 Update or add tests proving the HTMX available-times endpoint still returns only reservable timeslots.
- [x] 4.5 Run `uv sync`.
- [x] 4.6 Run `uv run ruff format --check .`.
- [x] 4.7 Run `uv run ruff check .`.
- [x] 4.8 Run `uv run pytest`.
