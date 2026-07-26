## Purpose

Define the initial Django project foundation and persistent reservation data model for restaurant tables, timeslots, and reservations.

## Requirements

### Requirement: Runnable Django project
The system SHALL provide a Django project and installed reservation application that use a local SQLite database by default. The project SHALL expose Django's standard management entry point, SHALL start the development server without an application configuration error, and SHALL include the minimal reservation view endpoints defined by the reservation basic views capability.

#### Scenario: Developer starts the development server
- **WHEN** a developer runs the Django development server with the configured project settings
- **THEN** Django starts successfully and listens for requests without an application configuration error

#### Scenario: Developer opens an initial reservation endpoint
- **WHEN** a developer requests one of the minimal reservation view endpoints
- **THEN** Django routes the request to the matching reservation view without requiring booking logic, authentication pages, HTMX behavior, or styling

### Requirement: Restaurant table records
The system SHALL persist `RestaurantTable` records with a unique table number and a positive seating capacity.

#### Scenario: Restaurant table is created
- **WHEN** an administrator creates a table with an unused number and positive capacity
- **THEN** the table record is persisted with those values

#### Scenario: Duplicate table number is rejected
- **WHEN** an administrator attempts to persist a table using an existing table number
- **THEN** the database rejects the duplicate value

### Requirement: Timeslot records
The system SHALL persist `Timeslot` records with a unique start time.

#### Scenario: Timeslot is created
- **WHEN** an administrator creates a timeslot with a start time not already represented
- **THEN** the timeslot record is persisted with that value

#### Scenario: Duplicate timeslot is rejected
- **WHEN** an administrator attempts to persist a timeslot with an existing start time
- **THEN** the database rejects the duplicate value

### Requirement: Reservation records
The system SHALL persist `Reservation` records that associate one Django user, one `RestaurantTable`, and one `Timeslot`, and record a reservation date and positive guest count. The database SHALL prevent more than one reservation for the same table, date, and timeslot.

#### Scenario: Reservation is created
- **WHEN** an administrator creates a reservation with an existing user, table, timeslot, reservation date, and positive guest count
- **THEN** the reservation record is persisted with those values and relationships

#### Scenario: Conflicting table reservation is rejected
- **WHEN** an administrator attempts to persist a second reservation for the same table, date, and timeslot
- **THEN** the database rejects the conflicting reservation

### Requirement: Model administration and identification
The system SHALL register `RestaurantTable`, `Timeslot`, and `Reservation` in Django admin. Each model SHALL provide a readable string representation that identifies its stored record to an administrator.

#### Scenario: Administrator inspects registered models
- **WHEN** an administrator opens Django admin after applying migrations
- **THEN** restaurant tables, timeslots, and reservations are available for management and displayed with readable labels
