## Context

The application uses Django's built-in authentication middleware and user model, and reservation processing already associates a signed-in request user with a reservation. The shared template has no account controls, and the project exposes no registration, login, or logout routes. This change adds those entry points without changing the reservation data model or its authorization behavior.

## Goals / Non-Goals

**Goals:**

- Provide session-backed registration, login, and logout with Django's built-in authentication components.
- Make the account state clear in the shared navigation.
- Preserve a requested local `next` destination through successful login while rejecting unsafe redirect targets.
- Keep form validation errors accessible and consistent with the existing server-rendered interface.

**Non-Goals:**

- Password reset, email verification, social authentication, role management, and a custom user model.
- Reservation history or restricting the existing public reservation list.
- Migrating existing guest reservations to newly created accounts.

## Decisions

### Use Django's built-in `UserCreationForm`, `AuthenticationForm`, session login, and logout

The application already includes Django authentication infrastructure, so the built-in forms and `login()`/`logout()` APIs provide password hashing, credential validation, and session rotation without new dependencies or custom password handling. A custom account model or bespoke credential form would add unnecessary security-sensitive code.

### Register users into an authenticated session immediately

After a valid registration, the system will log the new user in and send them to the home page. This removes a redundant login step and ensures their next reservation uses the existing authenticated-user flow. Requiring a separate login was considered but provides no benefit for this small application.

### Keep account endpoints in the reservations app and render project templates

The reservation app already owns public views, URLs, templates, and shared navigation. Adding lightweight account views and templates there avoids a new app for a small, cohesive interface change. Django's generic authentication views were considered, but explicit views make the registration flow, authenticated-user redirect, and safe `next` handling clear and testable.

### Only honor safe local post-login destinations

The login form will preserve `next` only when Django's allowed-host validation accepts it for the current request. Invalid or external destinations fall back to the home page, preventing open redirects.

### Use POST for logout with CSRF protection

The navigation will use a CSRF-protected form for logout rather than a GET link, so a cross-site navigation cannot end a user's session. The user is redirected to the home page after logout.

## Risks / Trade-offs

- [Built-in username rules may be less user-friendly than email-based accounts] -> Use Django's standard username and password guidance and avoid adding unverified email identity.
- [Authenticated visitors might be confused by account forms] -> Redirect already authenticated users from login and registration to the home page.
- [Untrusted `next` values can enable phishing redirects] -> Validate destinations with Django's host-and-scheme safety check and use a fixed fallback.
- [Logout form adds navigation markup] -> Reuse the shared navigation's styles and test that a POST logs out while a GET does not mutate the session.

## Migration Plan

No schema migration is required because the built-in Django user and session tables are already provided by the project's existing migrations. Deploy the route, form, template, and navigation changes together. Rollback consists of removing the application routes and navigation controls; existing user records and reservations remain valid.

## Open Questions

None.
