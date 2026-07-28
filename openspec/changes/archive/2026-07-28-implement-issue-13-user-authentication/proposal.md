## Why

Visitors can make guest reservations, but cannot create an account or sign in to associate reservations with themselves. Adding a small, session-based authentication flow enables the existing authenticated reservation behavior without expanding the reservation domain.

## What Changes

- Add account registration using Django's built-in user model and password validation.
- Add login and logout endpoints backed by Django's session authentication.
- Add accessible registration and login pages with validation feedback.
- Update shared navigation to expose account actions appropriate to the current authentication state.
- Redirect authenticated users away from registration and login pages, and redirect users to a safe local destination after login when supplied.
- Do not add password reset, email verification, social sign-in, custom user fields, authorization roles, or reservation-history pages.

## Capabilities

### New Capabilities
- `user-authentication`: Account registration, session login/logout, validation, redirects, and navigation behavior.

### Modified Capabilities

None.

## Impact

- Affects Django URL configuration, reservation app views, templates, and shared navigation styles.
- Adds forms and tests for Django's built-in authentication system; no new third-party dependency or custom user model is required.
