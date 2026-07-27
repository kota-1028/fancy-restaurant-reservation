## MODIFIED Requirements

### Requirement: Accessible reservation form presentation
The system SHALL present visible labels and required-input guidance for reservation controls. Unauthenticated visitors SHALL see guest-name, guest-count, reservation-date, and timeslot controls. Authenticated users SHALL see guest-count, reservation-date, and timeslot controls without a guest-name control. When a submitted form has field or non-field validation errors, the page SHALL display understandable error feedback associated with the relevant control or form submission.

#### Scenario: Unauthenticated visitor views the reservation form
- **WHEN** an unauthenticated visitor requests the new-reservation page
- **THEN** the page displays labels for guest name, guest count, reservation date, and timeslot
- **AND** the page identifies each required input

#### Scenario: Authenticated user views the reservation form
- **WHEN** an authenticated user requests the new-reservation page
- **THEN** the page displays labels for guest count, reservation date, and timeslot
- **AND** the page does not display a guest name field

#### Scenario: Visitor submits invalid reservation data
- **WHEN** a visitor submits invalid reservation data
- **THEN** the page displays the existing validation feedback
- **AND** each field error is associated with its invalid form control

#### Scenario: No table is available
- **WHEN** a visitor submits otherwise valid reservation data for an unavailable date and timeslot
- **THEN** the page displays the existing no-table-available error in the form feedback area
