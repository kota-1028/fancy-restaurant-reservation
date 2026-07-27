## Why

The reservation pages currently provide functional endpoints, but their presentation is inconsistent and does not offer a clear, responsive, or accessible interface. A shared template and small stylesheet will make the existing booking flow easier to use without changing its behavior.

## What Changes

- Add a shared Django base template with semantic page regions and navigation.
- Convert the home, reservation list, reservation form, and completion pages from inline responses to templates that extend the shared base.
- Add one external stylesheet for the site layout, form presentation, responsive small-screen behavior, and visible keyboard focus states.
- Improve reservation form labels, validation-error presentation, and required-field guidance while keeping its existing fields and submission behavior.
- Keep the change presentation-only: no JavaScript, HTMX, CSS frameworks, animations, database changes, or booking-flow changes.

## Capabilities

### New Capabilities

- `reservation-interface`: Shared, semantic, responsive, and keyboard-accessible presentation for the existing reservation pages.

### Modified Capabilities

- None.

## Impact

- Affects reservation views, Django templates, static-file configuration and assets, and view tests.
- Does not add dependencies, change URLs, alter reservation validation or persistence, or introduce client-side behavior.
