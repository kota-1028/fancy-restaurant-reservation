## Purpose

Define the shared, semantic, responsive, and accessible presentation for the existing public reservation pages.

## Requirements

### Requirement: Shared semantic reservation page structure
The system SHALL render the home page, reservation list page, reservation form page, and reservation completion page from Django templates that extend one shared base template. The base template SHALL provide a semantic `header`, `nav`, `main`, and `footer`, and its navigation SHALL include links to the home page, reservation list page, and new-reservation page using the existing named URLs.

#### Scenario: Visitor opens an existing reservation page
- **WHEN** a visitor requests the home page, reservation list page, reservation form page, or reservation completion page
- **THEN** the response contains the shared semantic header, navigation, main content area, and footer
- **AND** the response identifies the requested page in its main content

#### Scenario: Visitor uses primary navigation
- **WHEN** a visitor follows a navigation link in the shared page header
- **THEN** the link resolves to its existing named route
- **AND** no new route is required

### Requirement: External responsive presentation
The system SHALL load one external application stylesheet from the shared base template. The stylesheet SHALL keep presentation rules out of page HTML, provide a layout usable on small screens, and provide a visible keyboard focus indicator for interactive controls and links.

#### Scenario: Visitor loads a reservation page
- **WHEN** a visitor requests any page using the shared base template
- **THEN** the response links to the external application stylesheet

#### Scenario: Keyboard user navigates an interactive control
- **WHEN** a visitor focuses a navigation link, form control, or button with the keyboard
- **THEN** the focused element has a visible focus indicator

#### Scenario: Visitor uses a small screen
- **WHEN** a visitor views a shared reservation page on a small screen
- **THEN** the page layout and primary navigation remain readable and usable without horizontal scrolling

### Requirement: Accessible reservation form presentation
The system SHALL present visible labels and required-input guidance for reservation controls. Unauthenticated visitors SHALL see guest-name, guest-count, reservation-date, and timeslot controls. Authenticated users SHALL see guest-count, reservation-date, and timeslot controls without a guest-name control. When a submitted form has field or non-field validation errors, the page SHALL display understandable error feedback associated with the relevant control or form submission.

#### Scenario: Unauthenticated visitor views the reservation form
- **WHEN** an unauthenticated visitor requests the new-reservation page
- **THEN** the page displays labels for guest count, reservation date, and timeslot
- **AND** the page identifies each required input

#### Scenario: Authenticated user views the reservation form
- **WHEN** an authenticated user requests the new-reservation page
- **THEN** the page displays labels for guest count, reservation date, and timeslot
- **AND** the page does not display a guest name field

#### Scenario: Visitor submits invalid reservation data
- **WHEN** an authenticated visitor submits invalid reservation data
- **THEN** the page displays the existing validation feedback
- **AND** each field error is associated with its invalid form control

#### Scenario: No table is available
- **WHEN** an authenticated visitor submits otherwise valid reservation data for an unavailable date and timeslot
- **THEN** the page displays the existing no-table-available error in the form feedback area
