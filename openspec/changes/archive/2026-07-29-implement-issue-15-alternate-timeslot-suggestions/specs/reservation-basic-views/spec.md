## ADDED Requirements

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
