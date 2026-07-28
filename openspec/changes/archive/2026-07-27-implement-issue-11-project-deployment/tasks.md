## 1. Production Runtime Configuration

- [x] 1.1 Add Gunicorn, Uvicorn, WhiteNoise, PostgreSQL, and database-URL
  parsing runtime dependencies, then update the lockfile.
- [x] 1.2 Update Django settings to use environment-driven secret, debug,
  allowed-host, CSRF trusted-origin, database, static-root, and WhiteNoise
  configuration while retaining SQLite defaults for local development.
- [x] 1.3 Add focused tests for local SQLite defaults, valid production
  configuration including CSRF settings, and missing required production
  settings.

## 2. Render Deployment Assets

- [x] 2.1 Add an executable Render build script that runs migrations and
  collects static files non-interactively.
- [x] 2.2 Add a `render.yaml` Blueprint that provisions PostgreSQL, supplies
  the database URL and required production environment variables, and starts
  Gunicorn with the Uvicorn worker on Render's port.
- [x] 2.3 Verify the build script and Render start command against the Django
  project configuration without committing generated secrets or database data.

## 3. Documentation And Validation

- [x] 3.1 Document Render Blueprint creation, required environment variables,
  local-versus-production database behavior, no-uploaded-media scope,
  deployment commands, and public URL verification in the README.
- [x] 3.2 Run `uv sync`, `uv run ruff format --check .`, `uv run ruff check .`,
  `uv run pytest`, and Django's production deployment check with representative
  environment variables.
- [x] 3.3 Create the configured Render service, deploy it, and verify that the
   public reservation page opens and Render logs show successful migration and
   static-file collection.

## 4. Initial Deployment Data

- [x] 4.1 Add a reversible data migration that idempotently creates initial
  restaurant tables and ordered timeslots without changing reservation behavior.
- [x] 4.2 Add focused seed-data coverage, document the deployed inventory, and
  run the migration and project validation checks.
