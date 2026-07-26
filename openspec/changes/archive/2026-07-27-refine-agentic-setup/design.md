## Context

The repository is a Python 3.13 scaffold managed with uv. It has Ruff, pytest, and pytest-cov configured, one smoke test, OpenSpec planning guidance, and several installed specialist skills. `AGENTS.md` and `openspec/config.yaml` describe the intended Django application, while the README only partially documents the current tools and commands. This change prepares contributors and coding agents for future work without implementing the application.

## Goals / Non-Goals

**Goals:**

- Establish one accurate and discoverable workflow for human contributors and coding agents.
- Keep authoritative instructions, current tooling configuration, generated-file exclusions, and README commands consistent.
- Provide narrowly scoped local skills for recurring repository maintenance and quality review.
- Make the full validation sequence easy to run before future changes are accepted.

**Non-Goals:**

- Adding Django, application dependencies, models, views, templates, migrations, or reservation behavior.
- Adding CI, deployment infrastructure, external services, or mandatory coverage thresholds.
- Replacing OpenSpec, uv, Ruff, pytest, pytest-cov, or existing specialist skills.

## Decisions

### Retain a concise instruction hierarchy

`AGENTS.md` will remain the repository-level operational guide and will direct agents to `openspec/config.yaml` for project context and `openspec/specs/` for accepted behavior. `README.md` will serve developers with setup and command reference rather than duplicate agent-specific instructions. This makes the scope and source of truth clear without introducing another documentation system.

Alternative considered: Consolidate all instructions into the README. This would make agent constraints less discoverable and dilute the README's developer-facing purpose.

### Add focused project-local skills instead of a broad orchestration layer

The local skill set will be reviewed for relevance and supplemented only where repeatable project work lacks guidance, such as documentation/tooling maintenance or quality validation. Skill instructions will point to existing commands and canonical documents, avoiding new frameworks or scripts.

Alternative considered: Add a general autonomous-project-management skill. It would overlap with OpenSpec and existing specialist skills while increasing maintenance burden.

### Make tooling configuration the executable source for checks

`pyproject.toml` will define formatter, linter, pytest, and coverage behavior; documentation will cite commands that exercise that configuration. `.gitignore` will exclude their generated local artifacts, including future Django-local runtime artifacts where appropriate. The README and agent instructions will document the same ordered checks.

Alternative considered: Put all quality commands in shell scripts. This is unnecessary for the current small project and would add an additional interface to maintain.

### Validate the setup without adding product tests

Implementation will run the documented formatting, linting, and test commands, and will verify that the proposal's documentation, skill, and configuration files are internally consistent. Existing smoke tests remain unchanged unless a tooling configuration requires a targeted adjustment.

Alternative considered: Add application-level test coverage now. That conflicts with the explicit non-goal of not implementing application features.

## Risks / Trade-offs

- [Documentation can drift after future changes] -> Require feature changes to update relevant OpenSpec specifications, `AGENTS.md`, and README commands when their behavior or workflow changes.
- [Additional skills can create overlapping guidance] -> Keep skills narrowly scoped, refer to canonical instructions, and avoid duplicating existing Django or OpenSpec skills.
- [Ignoring future Django local artifacts before Django exists] -> Limit additions to standard local-only files and directories; do not add Django dependencies or runtime configuration.
- [Quality commands may generate local files] -> Document the outputs and ignore them rather than committing generated coverage or cache artifacts.
