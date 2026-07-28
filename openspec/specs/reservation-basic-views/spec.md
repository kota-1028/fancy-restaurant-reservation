## Purpose

Define the minimal callable Django reservation views, named URLs, response methods, and redirect behavior for the initial reservation page flow.

## Requirements

### Requirement: Home page view
The system SHALL expose a home page view at `/` with URL name `home`.

The view SHALL accept `GET` requests without required arguments and SHALL return an HTTP 200 response containing minimal content that identifies the Fancy Restaurant Reservation System.

#### Scenario: Visitor opens the home page
- **WHEN** a visitor sends `GET /`
- **THEN** the system returns HTTP 200
- **AND** the response contains content identifying the restaurant reservation system

### Requirement: Reservation list view
The system SHALL expose a reservation-list view at `/reservations/` with URL name `reservation_list`.

The view SHALL accept `GET` requests without required arguments and SHALL return an HTTP 200 response containing a minimal reservation-list page. The page MAY use hard-coded placeholder content because complete reservation retrieval behavior is outside the scope of this change.

#### Scenario: Visitor opens the reservation list
- **WHEN** a visitor sends `GET /reservations/`
- **THEN** the system returns HTTP 200
- **AND** the response identifies the reservation list page

### Requirement: Reservation form page view
The system SHALL expose a reservation form page at `/reservations/new/` with URL name `reservation_create`.

The view SHALL accept `GET` requests without required arguments or authentication and SHALL return an HTTP 200 response containing a Django-backed reservation form. For unauthenticated visitors, the form SHALL collect guest name, positive guest count, reservation date, and timeslot input. For authenticated users, the form SHALL collect positive guest count, reservation date, and timeslot input without displaying guest name. The timeslot input SHALL be populated from existing `Timeslot` records.

#### Scenario: Visitor opens the reservation form page
- **WHEN** an unauthenticated visitor sends `GET /reservations/new/`
- **THEN** the system returns HTTP 200
- **AND** the response contains form controls for guest name, guest count, reservation date, and timeslot

#### Scenario: Authenticated user opens the reservation form page
- **WHEN** an authenticated user sends `GET /reservations/new/`
- **THEN** the system returns HTTP 200
- **AND** the response contains form controls for guest count, reservation date, and timeslot
- **AND** the response does not contain a guest name control

#### Scenario: Unauthenticated visitor opens the reservation form page
- **WHEN** an unauthenticated visitor sends `GET /reservations/new/`
- **THEN** the system returns HTTP 200
- **AND** the response contains the reservation form

#### Scenario: Available timeslots are shown
- **WHEN** a `Timeslot` record exists
- **AND** a visitor sends `GET /reservations/new/`
- **THEN** the response includes that timeslot as a selectable option

### Requirement: Reservation processing view
The system SHALL expose a reservation-processing view at `/reservations/create/` with URL name `reservation_process`.

The view SHALL accept `POST` requests with reservation form arguments. After receiving a valid `POST` request from an unauthenticated visitor, the view SHALL create and persist a `Reservation` using no user, submitted guest name, submitted guest count, submitted reservation date, submitted timeslot, and the smallest available `RestaurantTable` that can accommodate the guest count. After receiving a valid `POST` request from an authenticated user, the view SHALL create and persist a `Reservation` using the authenticated request user, `guest_name=""`, submitted guest count, submitted reservation date, submitted timeslot, and the smallest available `RestaurantTable` that can accommodate the guest count. Posted guest-name values from authenticated users SHALL be ignored. After saving the reservation, the view SHALL redirect to the URL named `reservation_complete`.

The view SHALL reject `GET` requests with HTTP 405.

#### Scenario: Visitor submits a valid reservation request
- **WHEN** an authenticated user sends `POST /reservations/create/` with positive guest count, a reservation date within the allowed booking window, and an existing timeslot
- **THEN** the system redirects to `/reservations/complete/`
- **AND** the system saves a `Reservation` for that user

#### Scenario: Unauthenticated visitor submits a valid reservation request
- **WHEN** an unauthenticated visitor sends `POST /reservations/create/` with non-blank guest name, positive guest count, a reservation date within the allowed booking window, and an existing timeslot
- **THEN** the system redirects to `/reservations/complete/`
- **AND** the system saves a `Reservation` without an associated user
- **AND** the system saves the submitted guest name on the reservation

#### Scenario: Visitor uses an unsupported method
- **WHEN** a visitor sends `GET /reservations/create/`
- **THEN** the system returns HTTP 405

#### Scenario: Authenticated visitor submits invalid reservation input
- **WHEN** an authenticated visitor sends `POST /reservations/create/` with missing or invalid reservation form data
- **THEN** the system returns HTTP 200 with the reservation form
- **AND** the response includes validation errors for the invalid fields

### Requirement: Reservation form validation
The system SHALL validate reservation form submissions before treating them as accepted. Guest count, reservation date, and timeslot SHALL be required for all reservations. Guest name SHALL be required only for unauthenticated visitors and SHALL contain non-whitespace text when required. Guest name SHALL not be required for authenticated users, and submitted guest-name values from authenticated users SHALL be ignored. Guest count SHALL be a positive integer. Reservation date SHALL be no earlier than the current date and no later than 14 days from the current date. Timeslot SHALL reference an existing `Timeslot` record.

#### Scenario: Missing required fields are rejected
- **WHEN** a visitor submits the reservation form without required field values
- **THEN** the system rejects the submission
- **AND** validation errors identify the missing fields

#### Scenario: Blank guest name is rejected
- **WHEN** an unauthenticated visitor submits a guest name that contains only whitespace
- **THEN** the system rejects the submission
- **AND** validation errors identify the guest name field

#### Scenario: Authenticated user guest name is ignored
- **WHEN** an authenticated user submits a guest name value with otherwise valid reservation data
- **THEN** the system accepts the submission
- **AND** the saved reservation guest name is empty

#### Scenario: Non-positive guest count is rejected
- **WHEN** a visitor submits a guest count less than one
- **THEN** the system rejects the submission
- **AND** validation errors identify the guest count field

#### Scenario: Past reservation date is rejected
- **WHEN** a visitor submits a reservation date before the current date
- **THEN** the system rejects the submission
- **AND** validation errors identify the reservation date field

#### Scenario: Date beyond booking window is rejected
- **WHEN** a visitor submits a reservation date more than 14 days after the current date
- **THEN** the system rejects the submission
- **AND** validation errors identify the reservation date field

#### Scenario: Unknown timeslot is rejected
- **WHEN** a visitor submits a timeslot value that does not reference an existing `Timeslot` record
- **THEN** the system rejects the submission
- **AND** validation errors identify the timeslot field

### Requirement: Reservation table assignment and persistence
The system SHALL select a `RestaurantTable` for each valid reservation by choosing the smallest available table that can accommodate the submitted guest count. Availability SHALL be determined for the submitted reservation date and timeslot. A table with capacity lower than the guest count SHALL NOT be selected. A table that already has a `Reservation` for the submitted reservation date and timeslot SHALL NOT be selected. Among eligible tables, lower capacity SHALL be preferred, with table number used as a deterministic tie-breaker.

#### Scenario: Smallest available table is selected
- **WHEN** an authenticated user submits a valid reservation request for 3 guests
- **AND** available tables exist with capacities 2, 4, and 6
- **THEN** the system saves the reservation using the table with capacity 4

#### Scenario: Booked table is skipped
- **WHEN** an authenticated user submits a valid reservation request for a date and timeslot
- **AND** the smallest fitting table already has a reservation for that date and timeslot
- **AND** another fitting table is available
- **THEN** the system saves the reservation using the next-smallest available fitting table

#### Scenario: No available table is rejected
- **WHEN** an authenticated user submits an otherwise valid reservation request
- **AND** no `RestaurantTable` is available that can accommodate the guest count for the submitted date and timeslot
- **THEN** the system returns HTTP 200 with the reservation form
- **AND** the response includes a validation error explaining that no table is available

### Requirement: Unavailable timeslot suggestions
When a reservation submission has valid form data but no suitable table is available for the submitted date and timeslot, the system SHALL return the reservation form with the existing no-table-available validation error and SHALL include alternate timeslot suggestions when available. Suggested timeslots SHALL be on the same reservation date, SHALL be able to accommodate the submitted guest count using the same availability rules as reservation table assignment, and SHALL exclude the originally requested unavailable timeslot. Suggestions SHALL be ordered by closest start time to the requested timeslot, with earlier start times before later start times when the distance is equal.

#### Scenario: Nearby available timeslots are suggested
- **WHEN** an authenticated user submits otherwise valid reservation data for a date and timeslot with no available fitting table
- **AND** other timeslots on the submitted date have available fitting tables for the submitted guest count
- **THEN** the system returns HTTP 200 with the reservation form
- **AND** the response includes the no-table-available validation error
- **AND** the response includes the available alternate timeslots ordered by closeness to the requested timeslot
- **AND** the system does not create a `Reservation`

#### Scenario: Requested unavailable timeslot is not suggested
- **WHEN** an authenticated user submits otherwise valid reservation data for a date and timeslot with no available fitting table
- **AND** the requested timeslot is unavailable for the submitted guest count
- **THEN** the response includes alternate timeslot suggestions only for other available timeslots
- **AND** the response does not list the requested unavailable timeslot as a suggestion

#### Scenario: No alternate timeslot is available
- **WHEN** an authenticated user submits otherwise valid reservation data for a date and timeslot with no available fitting table
- **AND** no other timeslot on the submitted date has an available fitting table for the submitted guest count
- **THEN** the system returns HTTP 200 with the reservation form
- **AND** the response includes the no-table-available validation error
- **AND** the response does not include alternate timeslot suggestions
- **AND** the system does not create a `Reservation`

#### Scenario: Invalid reservation input does not show suggestions
- **WHEN** a visitor submits missing or invalid reservation form data
- **THEN** the system returns HTTP 200 with the reservation form
- **AND** the response includes validation errors for the invalid fields
- **AND** the response does not include alternate timeslot suggestions

### Requirement: Reservation completion view
The system SHALL expose a reservation-completion view at `/reservations/complete/` with URL name `reservation_complete`.

The view SHALL accept `GET` requests without required arguments and SHALL return an HTTP 200 response containing a minimal completion message.

#### Scenario: Visitor opens the completion page
- **WHEN** a visitor sends `GET /reservations/complete/`
- **THEN** the system returns HTTP 200
- **AND** the response identifies the reservation completion page

### Requirement: Named URL routing
The Django URL configuration SHALL provide the following named routes:

- `home` -> `/`
- `reservation_list` -> `/reservations/`
- `reservation_create` -> `/reservations/new/`
- `reservation_process` -> `/reservations/create/`
- `reservation_complete` -> `/reservations/complete/`

#### Scenario: Application reverses named routes
- **WHEN** Django reverses each required URL name
- **THEN** it returns the corresponding documented path
