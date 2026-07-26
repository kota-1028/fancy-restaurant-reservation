## Why

Issue #3 needs the Django application to expose a minimal set of reservation pages so the project has callable URLs for the first user-facing reservation flow. This establishes the routing and view contract without implementing full booking behavior.

## What Changes

- Add basic Django view functions for the home page, reservation list, reservation form page, reservation submission processing, and reservation completion page.
- Connect the views with named URL patterns.
- Add only minimal templates or HTTP responses required for the views to return valid responses.
- Document the callable URLs, accepted HTTP methods and arguments, return values, and redirect behavior in the project specification.
- Add unit tests covering view responses, URL names, accepted methods, and redirects.
- Keep hard-coded response content acceptable for this change.
- Do not implement full booking logic, table assignment, availability checking, authentication pages, HTMX behavior, or CSS styling.

## Capabilities

### New Capabilities
- `reservation-basic-views`: Minimal callable Django reservation views, named URLs, response methods, and redirect behavior for the initial reservation page flow.

### Modified Capabilities
- `reservation-data-model`: Update the existing Django foundation requirements to acknowledge that the project now exposes minimal reservation view endpoints instead of starting without booking endpoints.

## Impact

- Affects the reservation Django app's views, URL configuration, and minimal templates or direct HTTP responses.
- Affects project-level URL inclusion if the reservation app URLs are not already mounted.
- Adds unit tests for Django views and URL resolution.
- Updates accepted specifications for endpoint behavior only; no database schema, migration, business-rule, authentication, HTMX, or styling changes are in scope.
