## Purpose

Define the private, account-owned reservation history page for authenticated users.

## Requirements

### Requirement: Authenticated reservation history access
The system SHALL expose a reservation-history page at `/reservations/history/` with URL name `reservation_history`. The page SHALL require an authenticated user. Unauthenticated visitors SHALL be redirected to the login page with a safe local `next` parameter that returns to the reservation-history page after successful login.

#### Scenario: Authenticated user opens reservation history
- **WHEN** an authenticated user sends `GET /reservations/history/`
- **THEN** the system returns HTTP 200
- **AND** the response identifies the reservation history page

#### Scenario: Unauthenticated visitor is redirected to login
- **WHEN** an unauthenticated visitor sends `GET /reservations/history/`
- **THEN** the system redirects to the login page
- **AND** the redirect includes a local `next` parameter for `/reservations/history/`

### Requirement: User-scoped reservation history content
The reservation-history page SHALL list only reservations associated with the authenticated request user. The page SHALL NOT display guest reservations or reservations associated with any other user. Each listed reservation SHALL show the reservation date, timeslot, guest count, and assigned table.

#### Scenario: User sees own reservations
- **WHEN** an authenticated user with an account-owned reservation opens the reservation-history page
- **THEN** the response includes that reservation's date, timeslot, guest count, and assigned table

#### Scenario: User does not see another user's reservations
- **WHEN** an authenticated user opens the reservation-history page
- **AND** another user has an account-owned reservation
- **THEN** the response does not include the other user's reservation

#### Scenario: User does not see guest reservations
- **WHEN** an authenticated user opens the reservation-history page
- **AND** a guest reservation exists without an associated user
- **THEN** the response does not include the guest reservation

### Requirement: Reservation history empty state
The reservation-history page SHALL display a clear empty-state message when the authenticated user has no account-owned reservations.

#### Scenario: User has no reservation history
- **WHEN** an authenticated user with no account-owned reservations opens the reservation-history page
- **THEN** the response explains that no reservations are available in the user's history

### Requirement: Reservation history ordering
The reservation-history page SHALL order reservations by reservation date descending, then timeslot start time descending. Records with the same date and timeslot SHALL use a deterministic final ordering.

#### Scenario: User history is ordered newest first
- **WHEN** an authenticated user with multiple account-owned reservations opens the reservation-history page
- **THEN** later reservation dates appear before earlier reservation dates
- **AND** later timeslots appear before earlier timeslots on the same reservation date
