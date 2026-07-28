## Why

Authenticated users can create account-owned reservations, but they do not yet have a private page to review those reservations. Adding reservation history completes the account flow promised by the roadmap and makes saved user reservations visible without exposing guest or other-user data.

## What Changes

- Add an authenticated reservation history page that lists only reservations owned by the current user.
- Require login before viewing reservation history and redirect unauthenticated visitors through the existing login flow.
- Show reservation details useful to a diner, including date, timeslot, guest count, and assigned table.
- Display a clear empty state when an authenticated user has no reservations.
- Add an account-aware navigation link to reservation history for authenticated users.
- Do not add reservation cancellation, editing, pagination, account profiles, guest reservation lookup, or admin-only history features.

## Capabilities

### New Capabilities
- `reservation-history`: Authenticated users can access a private list of their own reservations, including empty-state and access-control behavior.

### Modified Capabilities
- `user-authentication`: Account-aware navigation exposes reservation history to authenticated users.

## Impact

- Affects Django reservation URLs, views, templates, and shared navigation.
- Adds tests for authenticated access, unauthenticated redirects, user scoping, ordering, empty state, and navigation visibility.
- Uses the existing `Reservation.user` relationship; no new database tables or third-party dependencies are required.
