## Why

The project is currently only a Python scaffold, so it has no runnable Django foundation or persistent representation of restaurant inventory and reservations. Establishing the project and initial schema enables subsequent reservation features to build on a tested, inspectable data model.

## What Changes

- Add Django as a project dependency and create a runnable Django project with a reservation application.
- Define and migrate `RestaurantTable`, `Timeslot`, and `Reservation` models, with reservations associated with Django's built-in user model.
- Provide readable model string representations and Django admin registration for the initial data model.
- Add unit tests for the schema behavior and update the accepted project specification.
- Exclude reservation forms, views, HTMX, login pages, and booking workflows.

## Capabilities

### New Capabilities
- `reservation-data-model`: Defines the runnable Django project and persistent restaurant table, timeslot, and reservation records.

### Modified Capabilities

None.

## Impact

- Affects Python dependencies, project configuration, the application package, migrations, tests, and developer documentation.
- Adds a Django SQLite development database and Django admin access to the initial models.
- Does not add user-facing reservation or authentication endpoints.
