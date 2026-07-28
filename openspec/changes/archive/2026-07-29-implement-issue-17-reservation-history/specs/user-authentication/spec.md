## MODIFIED Requirements

### Requirement: Account-aware navigation
The shared site navigation SHALL show registration and login links to unauthenticated visitors. It SHALL show the authenticated username, a reservation-history link, and a CSRF-protected logout control to authenticated users. Account controls SHALL use visible text and keyboard-accessible HTML controls.

#### Scenario: Unauthenticated visitor views navigation
- **WHEN** an unauthenticated visitor renders a page using the shared site template
- **THEN** the navigation includes links to registration and login
- **AND** the navigation does not include a reservation-history link or logout control

#### Scenario: Authenticated user views navigation
- **WHEN** an authenticated user renders a page using the shared site template
- **THEN** the navigation displays the user's username
- **AND** the navigation includes a reservation-history link and a logout control
- **AND** the navigation does not include registration or login links
