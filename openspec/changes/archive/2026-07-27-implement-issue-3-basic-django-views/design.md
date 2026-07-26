## Context

The project already has a Django foundation, project URL configuration, and a `reservations` app with persistent models. Booking workflows, reservation forms, view functions, templates, and authentication pages are not implemented yet. Issue #3 only needs minimal callable pages and route names for the first reservation flow.

## Goals / Non-Goals

**Goals:**
- Add simple Django function-based views for home, reservation list, reservation form, reservation processing, and reservation completion.
- Expose each view through named URL patterns that can be resolved and reversed in tests.
- Keep responses minimal, using direct `HttpResponse` content or minimal templates.
- Make reservation submission processing redirect to the completion page when called with `POST`.
- Add unit tests for URL resolution, accepted methods, response status/content, and redirect behavior.

**Non-Goals:**
- No booking logic, table assignment, availability checking, closest-timeslot suggestions, persistence from public forms, or concurrency handling.
- No authentication, registration, login, or reservation-history access control.
- No HTMX behavior, CSS styling, or production page design.
- No model or migration changes.

## Decisions

- Use function-based views in the `reservations` app rather than class-based views. This is the smallest implementation that matches the requested callable views and keeps the flow understandable for a university project.
- Add a reservation app `urls.py` and include it from the project URL configuration. This keeps route ownership near the app while preserving project-level mounting through Django's standard URL dispatcher.
- Use stable URL names: `home`, `reservation_list`, `reservation_create`, `reservation_process`, and `reservation_complete`. These names are explicit enough for tests and later templates without introducing a larger routing convention.
- Use direct `HttpResponse` content unless an implementation finds existing template conventions that make tiny templates cheaper. This satisfies the requirement for minimal templates or responses and avoids premature page structure.
- Treat `reservation_process` as a `POST` endpoint that redirects to `reservation_complete`. Non-POST requests should not process a reservation and should return a method-not-allowed response.

## Risks / Trade-offs

- Hard-coded responses will be replaced later -> Keep content intentionally minimal and cover only the route contract in tests.
- Public views may look like a complete booking flow despite no persistence -> Keep labels and spec language clear that processing is placeholder behavior only.
- URL names chosen now may constrain later templates -> Use conventional, descriptive names that can survive a later fuller implementation.
- Method handling could accidentally accept GET processing -> Add tests proving `POST` redirects and non-POST processing is rejected.
