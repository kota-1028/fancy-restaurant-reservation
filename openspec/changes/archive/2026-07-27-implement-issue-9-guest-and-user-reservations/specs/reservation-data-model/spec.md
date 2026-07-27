## MODIFIED Requirements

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
