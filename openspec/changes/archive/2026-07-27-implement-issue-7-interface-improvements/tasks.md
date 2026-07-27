## 1. Shared Page Structure

- [x] 1.1 Add a reusable reservations `base.html` template with semantic header, navigation, main, and footer regions, linking existing named routes and the application stylesheet.
- [x] 1.2 Add page templates for the home, reservation list, and reservation completion pages that extend the base template and preserve their identifying content.
- [x] 1.3 Update the home, reservation list, and reservation completion views to render their page templates without changing their routes or response behavior.

## 2. Responsive Accessible Presentation

- [x] 2.1 Add one app-level external stylesheet for the shared layout, typography, navigation, form controls, visible focus states, and small-screen responsive layout.
- [x] 2.2 Update the reservation form template to extend the shared base template and render each existing field with its label, required-input guidance, help text, and associated validation errors.
- [x] 2.3 Present non-field reservation errors in a clear form feedback area while preserving the existing submission action and form behavior.

## 3. Verification And Documentation

- [x] 3.1 Update reservation view tests to cover shared semantic page structure, navigation links, stylesheet loading, form labels and required guidance, and associated invalid-submission feedback.
- [x] 3.2 Update README status and project layout documentation to reflect the implemented template and static stylesheet interface.
- [x] 3.3 Run `uv sync`, `uv run ruff format --check .`, `uv run ruff check .`, and `uv run pytest`.
