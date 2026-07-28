## Purpose

Define account registration, session login/logout, safe redirects, and account-aware navigation for the restaurant reservation application.

## Requirements

### Requirement: User account registration
The system SHALL provide a registration page at `/accounts/register/` for unauthenticated visitors. The page SHALL collect a username and password confirmation using Django's built-in user creation validation. A valid submission SHALL create a Django user, authenticate that user in the current session, and redirect to the home page. An invalid submission SHALL return the registration page with understandable field-specific validation feedback and SHALL not create a user. Authenticated users requesting or submitting the registration page SHALL be redirected to the home page.

#### Scenario: Visitor registers successfully
- **WHEN** an unauthenticated visitor submits an unused valid username and matching valid passwords to `/accounts/register/`
- **THEN** the system creates the user, authenticates the user for the current session, and redirects to the home page

#### Scenario: Visitor submits invalid registration details
- **WHEN** an unauthenticated visitor submits an existing username, invalid password, or mismatched password confirmation
- **THEN** the system returns the registration page with validation feedback and does not create a new user

#### Scenario: Authenticated user requests registration
- **WHEN** an authenticated user requests `/accounts/register/`
- **THEN** the system redirects the user to the home page

### Requirement: User session login
The system SHALL provide a login page at `/accounts/login/` for unauthenticated visitors. The page SHALL accept a username and password and establish an authenticated Django session only when the credentials are valid. Invalid credentials SHALL return the login page with understandable validation feedback and SHALL not authenticate the visitor. Authenticated users requesting or submitting the login page SHALL be redirected to the home page. A valid local `next` parameter SHALL be retained as the post-login destination; an absent or unsafe `next` parameter SHALL redirect to the home page.

#### Scenario: Visitor logs in successfully
- **WHEN** an unauthenticated visitor submits valid credentials to `/accounts/login/`
- **THEN** the system authenticates the visitor and redirects to the home page

#### Scenario: Visitor logs in with a local destination
- **WHEN** an unauthenticated visitor submits valid credentials with a valid local `next` parameter
- **THEN** the system authenticates the visitor and redirects to that local destination

#### Scenario: Visitor submits invalid credentials
- **WHEN** an unauthenticated visitor submits an invalid username or password to `/accounts/login/`
- **THEN** the system returns the login page with validation feedback and does not authenticate the visitor

#### Scenario: Visitor supplies an unsafe destination
- **WHEN** an unauthenticated visitor submits valid credentials with an external or otherwise unsafe `next` parameter
- **THEN** the system authenticates the visitor and redirects to the home page

### Requirement: User session logout
The system SHALL provide logout at `/accounts/logout/` and SHALL accept logout only through a CSRF-protected POST request from an authenticated user. A successful logout SHALL end the authenticated session and redirect to the home page. A GET request to the logout URL SHALL not end a session.

#### Scenario: Authenticated user logs out
- **WHEN** an authenticated user sends a valid CSRF-protected POST request to `/accounts/logout/`
- **THEN** the system ends the user's session and redirects to the home page

#### Scenario: Logout URL is requested with GET
- **WHEN** an authenticated user sends a GET request to `/accounts/logout/`
- **THEN** the system does not end the user's session

### Requirement: Account-aware navigation
The shared site navigation SHALL show registration and login links to unauthenticated visitors. It SHALL show the authenticated username, a reservation-history link, and a CSRF-protected logout control to authenticated users. Account controls SHALL use visible text and keyboard-accessible HTML controls.

#### Scenario: Unauthenticated visitor views navigation
- **WHEN** an unauthenticated visitor renders a page using the shared site template
- **THEN** the navigation includes links to registration and login and does not include a logout control
- **AND** the navigation does not include a reservation-history link

#### Scenario: Authenticated user views navigation
- **WHEN** an authenticated user renders a page using the shared site template
- **THEN** the navigation displays the user's username, a reservation-history link, and a logout control
- **AND** the navigation does not include registration or login links
