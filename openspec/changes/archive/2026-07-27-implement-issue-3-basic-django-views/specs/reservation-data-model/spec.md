## MODIFIED Requirements

### Requirement: Runnable Django project
The system SHALL provide a Django project and installed reservation application that use a local SQLite database by default. The project SHALL expose Django's standard management entry point, SHALL start the development server without an application configuration error, and SHALL include the minimal reservation view endpoints defined by the reservation basic views capability.

#### Scenario: Developer starts the development server
- **WHEN** a developer runs the Django development server with the configured project settings
- **THEN** Django starts successfully and listens for requests without an application configuration error

#### Scenario: Developer opens an initial reservation endpoint
- **WHEN** a developer requests one of the minimal reservation view endpoints
- **THEN** Django routes the request to the matching reservation view without requiring booking logic, authentication pages, HTMX behavior, or styling
