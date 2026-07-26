## Context

The repository is a Python 3.13 scaffold with no Django dependency, settings module, database configuration, or application models. This change creates the minimum Django foundation and persistent data model needed for later reservation features while keeping the application free of HTTP booking behavior.

## Goals / Non-Goals

**Goals:**

- Provide a runnable Django project configured for a local SQLite database.
- Model restaurant tables, dated timeslots, and reservations owned by Django users.
- Enforce basic data integrity in the database and expose the models through Django admin.
- Establish migrations and automated tests for the initial schema.

**Non-Goals:**

- Reservation creation or availability workflows, including table assignment and timeslot suggestions.
- Forms, views, templates, URLs, HTMX, login pages, or other user-facing endpoints.
- Production deployment settings, seed data, or a custom user model.

## Decisions

### Use Django's built-in user model

`Reservation` will reference `settings.AUTH_USER_MODEL` with a foreign key. This preserves compatibility with Django's default `User` while avoiding a hard-coded user-model import that would prevent a future custom user model. A custom user model is not needed for this initial schema and would add migration complexity.

### Keep the reservation app focused on persistent records

`RestaurantTable` will store a unique table number and positive seating capacity. `Timeslot` will store a unique start time. `Reservation` will link one user, table, and timeslot, store a reservation date and positive guest count, and prevent two reservations from claiming the same table, date, and timeslot. These fields express the minimum durable state required for later booking logic without embedding assignment or availability services in the model layer.

Keeping the date on `Reservation` and time on `Timeslot` makes date-range querying straightforward while reusing the restaurant's standard service times. Storing a single datetime was considered but would make the product's date-and-timeslot concepts less explicit.

### Use standard Django project conventions

The Django project package will reside under `src/` alongside the existing Python package, with a dedicated reservation app included in `INSTALLED_APPS`. The standard `manage.py` entry point will run migrations, tests, admin, and the development server. SQLite is appropriate for local development and requires no external service.

### Test model behavior through Django's test runner

Tests will verify model persistence, relationships, string representations, and database constraints. Django's test database exercises the migrations and ORM behavior more directly than isolated unit tests without database setup.

## Risks / Trade-offs

- [SQLite does not mirror all production database behavior] -> Keep database-specific logic out of this change; later deployment work can add a production database configuration.
- [A unique table-timeslot constraint does not assign tables or offer alternatives] -> Reserve those decisions for a dedicated booking workflow change while retaining the foundational integrity guarantee.
- [The initial fields may not cover later operational needs] -> Additive migrations can introduce fields such as reservation status or contact details when their requirements are accepted.

## Migration Plan

1. Synchronize dependencies and install Django.
2. Create the project and reservation app, then create and apply the initial migration to the local SQLite database.
3. Validate migrations, tests, quality checks, and a startup-only development-server smoke check.
4. If rollback is required before dependent features are deployed, remove the new application migration and Django setup in the same release; after deployment, use a forward migration rather than editing the committed initial migration.

## Open Questions

None. Reservation status, contact information, booking validation, and availability behavior are intentionally deferred.
