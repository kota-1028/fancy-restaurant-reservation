## ADDED Requirements

### Requirement: Alternate timeslot suggestion presentation
The system SHALL present alternate timeslot suggestions on the reservation form when an otherwise valid submitted reservation cannot be accepted because no suitable table is available at the requested timeslot and one or more alternate timeslots are available. The suggestions SHALL be understandable as alternatives to the requested time and SHALL be rendered with semantic markup in the form feedback area so visitors can find them together with the no-table-available message.

#### Scenario: Visitor sees alternate timeslot suggestions
- **WHEN** a visitor submits otherwise valid reservation data for an unavailable timeslot
- **AND** alternate timeslot suggestions are available
- **THEN** the reservation form page displays the no-table-available message
- **AND** the page displays a clear alternate-timeslot suggestion heading or label
- **AND** the page lists the suggested timeslots as selectable reservation alternatives

#### Scenario: Visitor sees no suggestion section when none exist
- **WHEN** a visitor submits otherwise valid reservation data for an unavailable timeslot
- **AND** no alternate timeslot suggestions are available
- **THEN** the reservation form page displays the no-table-available message
- **AND** the page does not display an empty alternate-timeslot suggestion list
