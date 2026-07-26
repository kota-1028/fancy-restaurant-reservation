## 1. Project Guidance

- [x] 1.1 Reconcile `AGENTS.md` and `openspec/config.yaml` with the current scaffold, canonical OpenSpec sources, documentation ownership, and non-feature maintenance boundary.
- [x] 1.2 Rewrite `README.md` with accurate prerequisites, uv setup, current command reference, generated artifacts, project layout, and planned-versus-implemented status.
- [x] 1.3 Cross-check all documented commands and paths against the repository configuration.

## 2. Local Agent Skills

- [x] 2.1 Inventory the installed project skills and identify gaps limited to recurring documentation, tooling, and quality-maintenance work.
- [x] 2.2 Add or refine only the necessary project-local skill definitions, including purpose, scope, canonical references, and validation guidance.
- [x] 2.3 Verify local skill guidance complements rather than duplicates the existing Django and OpenSpec skills.

## 3. Quality Tooling

- [x] 3.1 Review and refine `pyproject.toml` so Ruff, pytest, pytest-cov, and coverage settings support the documented local quality workflow.
- [x] 3.2 Refine `.gitignore` for generated tooling artifacts and standard local-only future Django development files without adding runtime configuration.
- [x] 3.3 Document the ordered dependency synchronization, formatting, linting, test, and coverage commands in the canonical guidance.

## 4. Verification

- [x] 4.1 Run `uv run ruff format --check .` and resolve any formatting issues in the maintenance files.
- [x] 4.2 Run `uv run ruff check .` and resolve applicable lint failures.
- [x] 4.3 Run `uv run pytest` and confirm the existing test suite passes with the configured coverage report.
- [x] 4.4 Review the final documentation, configuration, skills, and Git status to confirm no application features or generated artifacts were introduced.
