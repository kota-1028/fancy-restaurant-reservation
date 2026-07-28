## 1. Authentication Backend

- [x] 1.1 Add registration and login forms using Django's built-in user creation and authentication validation.
- [x] 1.2 Add registration, login, and POST-only logout views with authenticated-user redirects and safe local `next` handling.
- [x] 1.3 Register `/accounts/register/`, `/accounts/login/`, and `/accounts/logout/` routes in the project URL configuration.

## 2. Account Interface

- [x] 2.1 Create accessible registration and login templates that render bound fields, CSRF tokens, validation feedback, and local `next` values.
- [x] 2.2 Update shared navigation and styles to show registration/login links to guests and username/logout controls to authenticated users.

## 3. Verification and Documentation

- [x] 3.1 Add tests for successful and invalid registration, authenticated-user registration redirects, successful and invalid login, safe and unsafe post-login destinations, and POST-only logout.
- [x] 3.2 Add template/navigation tests for guest and authenticated account controls.
- [x] 3.3 Update README status and usage documentation for registration, login, and logout.
- [x] 3.4 Run `uv sync`, `uv run ruff format --check .`, `uv run ruff check .`, and `uv run pytest`.
