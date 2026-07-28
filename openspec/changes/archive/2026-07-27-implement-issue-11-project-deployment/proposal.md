## Why

The application currently runs only with development defaults, preventing it
from being safely hosted as a public service. Preparing a Render deployment now
establishes a repeatable production path for the completed reservation flow.

## What Changes

- Add environment-driven Django production settings, including CSRF trusted
  origins, while retaining SQLite as the default local-development database.
- Configure Gunicorn with a Uvicorn worker, WhiteNoise static-file serving,
  and Render PostgreSQL for production.
- Add Render build and deployment configuration that migrates the database and
  collects static files.
- Document Render setup, required environment variables, and deployment
  verification in the README.
- Add focused tests for production configuration behavior.
- Seed a newly migrated database with an initial set of restaurant tables and
  lunch-to-evening timeslots.
- Document that the application has no user-uploaded media, and exclude Docker,
  Nginx, cloud media storage, CI/CD, custom domains, and unrelated application
  features.

## Capabilities

### New Capabilities
- `project-deployment`: Configure and document a secure, repeatable Render
  deployment for the Django application.

### Modified Capabilities

None.

## Impact

Affected areas include Django settings and middleware, project dependencies,
the lockfile, Render build/deployment files, a data migration, deployment
tests, and README instructions. The deployment introduces Gunicorn, Uvicorn,
WhiteNoise, and a PostgreSQL driver as runtime dependencies; local development
remains SQLite by default.
