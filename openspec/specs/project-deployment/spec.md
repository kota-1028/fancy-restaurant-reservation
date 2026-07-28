## Purpose

Define the secure, repeatable Render deployment behavior for the Django
application.

## Requirements

### Requirement: Environment-driven production settings
The system SHALL retain SQLite as the default database for local development
when no production database URL is configured. When deployed with a database
URL, the system SHALL use PostgreSQL and SHALL obtain its secret key, debug
state, allowed hosts, and CSRF trusted origins from environment variables.
Production configuration SHALL not use the insecure development secret, SHALL
disable debug mode by default, and SHALL reject configuration that omits
required production settings.

#### Scenario: Developer runs locally without production variables
- **WHEN** a developer loads the default project settings without a database
  URL
- **THEN** Django uses the local SQLite database configuration
- **AND** the existing local development workflow remains runnable

#### Scenario: Render supplies production environment variables
- **WHEN** the deployed service loads settings with `DATABASE_URL`,
  `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, and
  `CSRF_TRUSTED_ORIGINS` configured
- **THEN** Django uses the PostgreSQL database URL
- **AND** debug mode is disabled
- **AND** requests for the configured production host are permitted
- **AND** POST requests from the configured trusted origin pass Django's CSRF
  origin validation

#### Scenario: Required production setting is absent
- **WHEN** production configuration is loaded without a required secret key or
  allowed host, or CSRF trusted origin
- **THEN** the application reports a configuration error instead of starting
  with insecure defaults

### Requirement: Static files are served in production
The system SHALL use WhiteNoise to serve collected static files from the Django
application in production. The production static-file configuration SHALL use
cache-busted compressed assets, and collection SHALL run without interactive
input.

#### Scenario: Deployment collects application stylesheets
- **WHEN** the Render build process runs
- **THEN** it collects static files without prompting for input
- **AND** the deployed application can serve the collected static stylesheet

### Requirement: Render deployment configuration
The system SHALL provide a Render deployment configuration that provisions a
Render PostgreSQL database and a Python web service. The web service SHALL run
migrations and static-file collection during its build, receive the database
connection string from the provisioned database, and start Django with
Gunicorn using a Uvicorn worker bound to Render's assigned port.

#### Scenario: Render creates the service from repository configuration
- **WHEN** a maintainer creates a Render Blueprint from the committed
  deployment configuration
- **THEN** Render provisions the PostgreSQL database and web service
- **AND** the service receives the database connection string as an environment
  variable
- **AND** the build runs migrations and collects static files before the web
  process starts

#### Scenario: Render starts the application
- **WHEN** the Render build succeeds and starts the web service
- **THEN** Gunicorn starts the Django application with a Uvicorn worker
- **AND** it binds to the port provided by Render

### Requirement: Deployment documentation
The README SHALL document local-versus-production database behavior, required
Render environment variables, Render Blueprint setup, deployment commands, and
how to verify the public service after deployment.

#### Scenario: Maintainer follows deployment documentation
- **WHEN** a maintainer follows the README with a Render account and repository
  access
- **THEN** they can configure the required environment variables, deploy the
  service, and verify that the public reservation page opens successfully

### Requirement: Uploaded media scope
The deployment documentation SHALL state that the application currently has no
user-uploaded files or images and therefore does not configure media storage.

#### Scenario: Maintainer reviews media guidance
- **WHEN** a maintainer reads the deployment instructions
- **THEN** they understand that uploaded-media storage is not required for the
  current application

### Requirement: Initial deployed restaurant inventory
The system SHALL seed a newly migrated database with 20 `RestaurantTable`
records with capacities from 2 through 10 and ten `Timeslot` records ordered
from lunch through evening. The data migration SHALL use `get_or_create` and
its reverse operation SHALL remove only the seeded inventory.

#### Scenario: Deployment migrates a new database
- **WHEN** the deployment build runs migrations against a new database
- **THEN** the database contains the initial restaurant tables and timeslots
- **AND** the public reservation form has inventory available for booking

#### Scenario: Deployment data migration is reversed
- **WHEN** the initial inventory migration is reversed
- **THEN** its seeded tables and timeslots are removed
- **AND** unrelated restaurant inventory remains unchanged
