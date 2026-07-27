## Context

The application already has a Django reservation model and public reservation form, but submissions currently require authentication and every reservation must have a user. The accepted roadmap includes visitors entering their name and also supports future authenticated account features. This change bridges those needs by letting the existing public form create named guest reservations while preserving authenticated-user ownership when a logged-in user submits the same form.

## Goals / Non-Goals

**Goals:**

- Represent reservations made by either an authenticated user or an unauthenticated named guest.
- Allow unauthenticated visitors to complete the existing reservation form successfully.
- Preserve table assignment, date validation, timeslot validation, and duplicate table/date/timeslot protection.
- Keep the change small and suitable for the existing Django app structure.

**Non-Goals:**

- Add registration, login, logout, account-profile, or reservation-history pages.
- Add email, phone number, payment, cancellation, or confirmation-code behavior.
- Change existing route names or paths.
- Implement unavailable-timeslot suggestions beyond the existing available-timeslot partial behavior.

## Decisions

- Store a nullable/blank `Reservation.user` and a blank/default `guest_name` string on every reservation. Authenticated submissions set `user` and save `guest_name=""`; unauthenticated submissions set `user=None` and save the submitted `guest_name`. This keeps future user history queryable through `user` while making guest reservations independent of account records. Alternative considered: create synthetic Django users for guests; rejected because it adds account-management complexity and pollutes authentication data.
- Add `guest_name` to `ReservationForm` only when the caller passes `require_guest_name=True`. Unauthenticated visitors see and must submit a non-whitespace guest name. Authenticated users do not see the field, do not need it, and any posted `guest_name` value is ignored. This keeps the beginner-friendly form logic explicit while preventing authenticated reservations from storing party names in this change.
- Keep `Reservation.user.on_delete=models.CASCADE`. Alternative considered: `SET_NULL`; rejected because preserving current deletion behavior is required for this change.
- Remove the authentication gate from the processing view and keep all other validation and table-selection behavior unchanged. This is the smallest behavioral change and avoids introducing authentication URLs outside scope.
- Add a new migration instead of editing the committed initial migration. Existing development data can be migrated by adding `guest_name` with a default for the schema migration and then enforcing application-level non-blank validation for new submissions.

## Risks / Trade-offs

- Existing reservations need a `guest_name` value during migration -> use `default=""` so authenticated reservations and existing rows do not need a name.
- Nullable `user` means code must not assume every reservation has an account owner -> update string/admin/tests to use a display name derived from `guest_name` or `user`.
- Authenticated users cannot enter a party name in this change -> intentional to keep account-owned reservations identified by username.
- Guest reservations cannot be shown in future account history -> expected because no authenticated account owns them.

## Migration Plan

1. Add `guest_name` to `Reservation` with `blank=True` and `default=""`.
2. Alter `Reservation.user` to allow `NULL`/blank while keeping `CASCADE` deletion behavior.
3. Update form, view, template, admin/model display, and tests.
4. Verify Django checks, model/form/view tests, and the repository quality workflow.

Rollback would require restoring user-required reservations and deciding how to handle guest-only rows; because this is development-stage data, rollback can delete guest-only reservations before reversing the migration if needed.

## Open Questions

- None for this change; richer guest contact details and account history remain future capabilities.
