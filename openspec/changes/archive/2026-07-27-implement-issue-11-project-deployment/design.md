## Context

The Django project currently hard-codes an insecure development secret, enables
debug mode, uses SQLite, and has no production static-file configuration.
Issue 11 requires a small Render-based deployment while preserving the current
local development workflow and excluding infrastructure outside Render.

## Goals / Non-Goals

**Goals:**

- Provide a Render Blueprint and build command that install dependencies, run
  migrations, and collect static files.
- Configure the existing settings module from environment variables so local
  development defaults to SQLite and production uses Render PostgreSQL.
- Run the existing Django WSGI application through Gunicorn's Uvicorn worker
  and serve collected static files through WhiteNoise.
- Document provisioning, environment configuration, deployment, and basic
  verification steps.

**Non-Goals:**

- Docker, Nginx, CI/CD, custom domains, cloud media storage, or application
  feature changes.
- Automated backups or zero-downtime deployments.

## Decisions

### Keep one environment-driven settings module

`settings.py` will read `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`,
`CSRF_TRUSTED_ORIGINS`, and `DATABASE_URL` from the environment. Without a
database URL it will retain the current SQLite configuration and enable debug
mode for local use. When a database URL is set, production configuration will
require its secret, hosts, and trusted origins, disable debug mode by default,
and reject insecure defaults.

Separate settings modules were considered, but a single small module avoids
duplicated configuration and a second settings entry point for this course
project.

### Use Render's PostgreSQL connection string

The Render Blueprint will provision a PostgreSQL database and pass its internal
connection string to the web service as `DATABASE_URL`. Django will parse this
URL with a maintained database URL helper and use the PostgreSQL driver at
runtime. SQLite remains the fallback only when no production database URL is
configured.

Hand-parsing database variables or using individual database settings was
considered, but Render provides a connection string and a standard parser
reduces configuration errors.

### Serve static files from the web process

WhiteNoise middleware will follow Django's security middleware and use
compressed, cache-busted static-file storage in production. The build command
will run `collectstatic` after migrations so the deployed service has all
stylesheet assets without a separate proxy or storage service.

An external static host was considered, but it is outside the issue scope and
unnecessary for the current small application.

### Start Gunicorn with a Uvicorn worker

Render's start command will bind to Render's `PORT` and run Gunicorn against
the existing ASGI application using `uvicorn.workers.UvicornWorker`, as
required. Django continues to expose its standard WSGI and ASGI entry points;
no application routing changes are needed.

Running Django's development server or deploying only Uvicorn was rejected
because neither meets the production application-server requirement.

### Seed the initial restaurant inventory in a reversible migration

The migration will use `get_or_create` to add 20 numbered tables with capacities
from two to ten and ten ordered timeslots from lunch through evening. Its reverse
operation will target only the seeded table number/capacity pairs and timeslot
start times, leaving other inventory records unchanged.

## Risks / Trade-offs

- [Missing or malformed production environment values can prevent startup] ->
  Validate required settings at import time and document every required Render
  variable.
- [Render's ephemeral web-service filesystem cannot persist SQLite data] ->
  Configure PostgreSQL through `DATABASE_URL` for Render and document SQLite
  as local-only.
- [Static assets are unavailable after a skipped build step] -> Run
  `collectstatic --noinput` in the committed build script and verify it during
  deployment.
- [Uploaded media cannot persist on Render's web-service filesystem] -> The
  application currently accepts no uploads; document that media storage is not
  configured and keep it outside this change.
- [A deployment cannot be created without repository access and Render account
  credentials] -> Automate all repository-side setup and document the manual
  dashboard steps and post-deployment URL verification.

## Migration Plan

1. Add runtime dependencies and production settings, then cover them with
   focused tests while preserving default local SQLite behavior.
2. Add the executable Render build script and `render.yaml` Blueprint that
   provisions PostgreSQL and configures the web service.
3. Add the reversible initial-data migration so newly migrated databases have
   usable restaurant inventory.
4. Create the Render Blueprint service, provide the generated secret and
   allowed host, and deploy from the repository.
5. Confirm the public reservation page loads and inspect Render logs for a
   successful migration and static-file collection.
6. To roll back, redeploy the previous successful Render release. Database
   migrations are forward-only; create a corrective migration rather than
   editing an already deployed migration.

## Open Questions

- The final Render service hostname is assigned when the service is created;
  it will be supplied through `ALLOWED_HOSTS` rather than committed.
