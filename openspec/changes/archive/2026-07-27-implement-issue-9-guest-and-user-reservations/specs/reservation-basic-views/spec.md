## MODIFIED Requirements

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

#### Scenario: Authenticated visitor submits a valid reservation request
- **WHEN** an authenticated user sends `POST /reservations/create/` with positive guest count, a reservation date within the allowed booking window, and an existing timeslot
- **THEN** the system redirects to `/reservations/complete/`
- **AND** the system saves a `Reservation` for that user
- **AND** the system saves an empty guest name on the reservation

#### Scenario: Unauthenticated visitor submits a valid reservation request
- **WHEN** an unauthenticated visitor sends `POST /reservations/create/` with non-blank guest name, positive guest count, a reservation date within the allowed booking window, and an existing timeslot
- **THEN** the system redirects to `/reservations/complete/`
- **AND** the system saves a `Reservation` without an associated user
- **AND** the system saves the submitted guest name on the reservation

#### Scenario: Visitor uses an unsupported method
- **WHEN** a visitor sends `GET /reservations/create/`
- **THEN** the system returns HTTP 405

#### Scenario: Visitor submits invalid reservation input
- **WHEN** a visitor sends `POST /reservations/create/` with missing or invalid reservation form data
- **THEN** the system returns HTTP 200 with the reservation form
- **AND** the response includes validation errors for the invalid fields

### Requirement: Reservation form validation
The system SHALL validate reservation form submissions before treating them as accepted. Guest count, reservation date, and timeslot SHALL be required for all reservations. Guest name SHALL be required only for unauthenticated visitors and SHALL contain non-whitespace text when required. Guest name SHALL not be required for authenticated users, and submitted guest-name values from authenticated users SHALL be ignored. Guest count SHALL be a positive integer. Reservation date SHALL be no earlier than the current date and no later than 14 days from the current date. Timeslot SHALL reference an existing `Timeslot` record.

#### Scenario: Missing required fields are rejected for unauthenticated visitors
- **WHEN** an unauthenticated visitor submits the reservation form without required field values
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
