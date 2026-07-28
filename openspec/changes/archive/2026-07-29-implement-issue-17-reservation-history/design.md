## Context

The application already supports account registration, login, logout, and account-owned reservations through `Reservation.user`. Guest reservations intentionally remain anonymous to accounts. The missing piece is an authenticated page where users can see the reservations they created while logged in.

## Goals / Non-Goals

**Goals:**

- Add a private reservation history page for authenticated users.
- Scope history results to `Reservation.user == request.user` so users cannot see guest reservations or another user's reservations.
- Keep the view template-backed, accessible, and consistent with existing shared navigation.
- Reuse the existing reservation data model without adding persistence changes.

**Non-Goals:**

- Add reservation cancellation, editing, detail pages, pagination, exports, or filtering.
- Link guest reservations to accounts after the fact.
- Change reservation creation, table assignment, authentication, or admin behavior beyond adding a history navigation link.

## Decisions

- Implement history as a normal Django view protected by `login_required`, using the existing login URL and `next` redirect behavior. This is simpler than custom access-control code and stays aligned with Django's session authentication.
- Query reservations directly through the ORM with `filter(user=request.user)`, joining `table` and `timeslot` for display. Alternative considered: a service layer for history retrieval; rejected for now because the behavior is a small read-only query and no cross-view reuse is expected.
- Order reservations by newest reservation date first, then latest timeslot first, then newest creation/order surrogate if available. This makes the page useful as a history view while keeping ordering deterministic. If the current model lacks a creation timestamp, use descending primary key as the final tie-breaker.
- Render the history in a semantic template with an empty state. Alternative considered: returning the existing reservation list page with conditional filtering; rejected because the public list page has different scope and should not become account-specific implicitly.
- Add a reservation-history link only for authenticated users in shared navigation. This avoids presenting unauthenticated visitors with a protected destination as a primary action while still allowing direct protected URL access to redirect through login.

## Risks / Trade-offs

- Users may expect guest reservations made before login to appear in history -> mitigate with account-only scoping that matches existing ownership rules.
- Large histories could become slow later -> acceptable for the course-sized app; pagination can be added when requirements exist.
- The generic `/reservations/` page and private history page could confuse users if labels are unclear -> use distinct route text and page headings.

## Migration Plan

No database migration is required. Implementation can add the URL, view, template, navigation link, and tests. Rollback removes those additions without data changes.

## Open Questions

- None.
