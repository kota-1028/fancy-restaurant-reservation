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
The system SHALL persist `Reservation` records that associate one `RestaurantTable`, one `Timeslot`, a reservation date, a positive guest count, an optional Django user, and a guest name string. `Reservation.user` SHALL allow `NULL` and blank values while keeping `on_delete=models.CASCADE`. `Reservation.guest_name` SHALL use `blank=True` and `default=""`. Guest reservations SHALL have `user=None` and a non-blank guest name supplied by form validation. Authenticated-user reservations SHALL have `user` set and `guest_name=""`. The database SHALL prevent more than one reservation for the same table, date, and timeslot.

#### Scenario: Authenticated user reservation is created
- **WHEN** the system creates a reservation with an existing user, table, timeslot, reservation date, positive guest count, and no guest name
- **THEN** the reservation record is persisted with those values and relationships
- **AND** the reservation guest name is empty

#### Scenario: Guest reservation is created
- **WHEN** the system creates a reservation without a user and with an existing table, timeslot, reservation date, positive guest count, and non-blank guest name
- **THEN** the reservation record is persisted with no user and with the supplied guest name

#### Scenario: Conflicting table reservation is rejected
- **WHEN** an administrator attempts to persist a second reservation for the same table, date, and timeslot
- **THEN** the database rejects the conflicting reservation

### Requirement: Model administration and identification
The system SHALL register `RestaurantTable`, `Timeslot`, and `Reservation` in Django admin. Each model SHALL provide a readable string representation that identifies its stored record to an administrator. Reservation labels SHALL identify the username for authenticated reservations, the guest name for guest reservations, and the reserved table, date, and timeslot.

#### Scenario: Administrator inspects registered models
- **WHEN** an administrator opens Django admin after applying migrations
- **THEN** restaurant tables, timeslots, and reservations are available for management and displayed with readable labels

#### Scenario: Administrator inspects a guest reservation label
- **WHEN** an administrator views a reservation that has no associated user
- **THEN** the reservation is labeled with the guest name, table, reservation date, and timeslot

#### Scenario: Administrator inspects an authenticated reservation label
- **WHEN** an administrator views a reservation that has an associated user
- **THEN** the reservation is labeled with the username, table, reservation date, and timeslot
