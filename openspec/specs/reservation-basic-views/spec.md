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

The view SHALL accept `GET` requests without required arguments and SHALL return an HTTP 200 response containing a minimal reservation form page. Form values MAY be hard-coded or represented by placeholder inputs.

#### Scenario: Visitor opens the reservation form page
- **WHEN** a visitor sends `GET /reservations/new/`
- **THEN** the system returns HTTP 200
- **AND** the response identifies the new reservation page

### Requirement: Reservation processing view
The system SHALL expose a reservation-processing view at `/reservations/create/` with URL name `reservation_process`.

The view SHALL accept `POST` requests with optional form arguments. The current implementation SHALL NOT create or validate a persisted reservation. After receiving a valid `POST` request, the view SHALL redirect to the URL named `reservation_complete`.

The view SHALL reject `GET` requests with HTTP 405.

#### Scenario: Visitor submits a simple reservation request
- **WHEN** a visitor sends `POST /reservations/create/` with any form payload
- **THEN** the system redirects to `/reservations/complete/`
- **AND** no reservation record is required to be created

#### Scenario: Visitor uses an unsupported method
- **WHEN** a visitor sends `GET /reservations/create/`
- **THEN** the system returns HTTP 405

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
