## Context

Reservation submission currently validates input through `ReservationForm`, then `reservation_process` finds the smallest available fitting `RestaurantTable` for the submitted date and timeslot. If no table is available, the view adds a generic non-field error and re-renders the form.

The app also exposes an HTMX-backed `available_times` endpoint that calculates which timeslots have at least one suitable table for a given date and guest count. That availability concept should remain consistent with reservation submission so users are not shown suggestions that cannot actually be reserved.

## Goals / Non-Goals

**Goals:**

- Suggest nearby available timeslots when a submitted reservation date, guest count, and requested timeslot are valid but no table is available at the requested time.
- Keep suggestions deterministic and easy to explain: closest by `Timeslot.start_time`, with earlier times before later times when the distance is equal.
- Reuse one availability rule for submitted reservations, HTMX available-time filtering, and alternate suggestions.
- Render suggestions in the existing reservation form without adding a new route or changing the successful reservation flow.

**Non-Goals:**

- Do not automatically rebook or mutate the user's selected timeslot.
- Do not introduce waitlists, multi-day searching, table combining, deposits, or staff overrides.
- Do not change data models, migrations, URL names, authentication behavior, or booking-window validation.
- Do not implement concurrent-booking prevention beyond the existing unique database constraint.

## Decisions

- Add small availability helpers in reservation application code rather than embedding more queryset logic in the view.
  - Rationale: the same availability test is needed by `reservation_process`, alternate suggestions, and `available_times`.
  - Alternative considered: keep all logic in `views.py`; rejected because it would duplicate availability rules and make suggestion behavior easier to drift from booking behavior.
- Determine alternate suggestions only after `ReservationForm.is_valid()` succeeds and the requested timeslot has no available fitting table.
  - Rationale: invalid date, guest count, or timeslot submissions should continue to show field validation errors, not suggestions based on untrusted input.
  - Alternative considered: compute suggestions for partially valid input; rejected to keep the behavior simple and aligned with existing form validation.
- Suggest available timeslots on the same reservation date and for the same guest count, excluding the originally requested unavailable timeslot.
  - Rationale: users asked for a specific date and party size, and the feature is about alternate timeslots rather than alternate dates or party sizes.
  - Alternative considered: search adjacent dates; rejected as broader product behavior outside this issue.
- Order suggestions by closest absolute time difference from the requested `Timeslot.start_time`, breaking ties by earlier start time first.
  - Rationale: this matches “closest available timeslot” while staying deterministic for tests and users.
  - Alternative considered: database-only ordering; rejected because absolute time distance is simpler and clearer to implement in Python for the small seeded timeslot set.
- Limit rendered suggestions to a small number, such as three.
  - Rationale: a short list is useful without overwhelming the form feedback area.
  - Alternative considered: show all available timeslots; acceptable but less focused on “closest” suggestions.

## Risks / Trade-offs

- Duplicate availability semantics could produce inconsistent UI and booking outcomes if helper extraction is incomplete -> Use tests for both POST suggestions and the HTMX available-times endpoint.
- Python-side sorting of timeslots is less efficient than database ranking -> Acceptable for the small university-project dataset and seeded daily timeslot count.
- Suggestions may become stale before the user resubmits -> Existing reservation creation still checks availability before saving, so stale suggestions fail safely.
- Non-field errors plus suggestions could be unclear to assistive technology users -> Render suggestions in the existing alert/feedback area with plain text and preserve field-level error associations.

## Migration Plan

No database migration is required. Deploy as a code and template change. Rollback is a normal code rollback because no persisted schema or data format changes are introduced.

## Open Questions

- Should implementation use an explicit constant for the suggestion limit, and if so should the limit be three? The design assumes three unless implementation constraints suggest otherwise.
