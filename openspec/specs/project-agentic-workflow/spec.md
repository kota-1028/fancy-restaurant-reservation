## Purpose

Define the repository maintenance workflow for agent instructions, local skills, and quality tooling.

## Requirements

### Requirement: Aligned project instructions
The repository SHALL provide mutually consistent project instructions in `AGENTS.md`, `openspec/config.yaml`, and `README.md`. The instructions SHALL distinguish the current scaffold from planned Django behavior, identify `openspec/specs/` as the accepted behavior source, and state that this maintenance change does not add application features.

#### Scenario: Agent prepares a feature change
- **WHEN** a coding agent begins a feature change
- **THEN** it can identify the current project state, applicable OpenSpec documentation, and validation expectations from the repository instructions

#### Scenario: Developer follows setup documentation
- **WHEN** a developer reads the README for the current scaffold
- **THEN** the documented prerequisites, setup, commands, and project layout match the repository configuration

### Requirement: Curated local skill guidance
The repository SHALL retain relevant installed skills and SHALL provide project-local skill guidance only for recurring work not already covered by existing skills. Each project-local skill SHALL state its intended use, boundaries, canonical references, and validation expectations.

#### Scenario: Agent selects help for maintenance work
- **WHEN** an agent is asked to change repository instructions, tooling, or quality configuration
- **THEN** it can identify an applicable local skill or follow the repository instructions without treating application-feature skills as mandatory

#### Scenario: Agent selects help for Django work
- **WHEN** an agent is asked to implement Django functionality in a future change
- **THEN** the available skill guidance directs it to the existing Django and OpenSpec workflows rather than duplicating their instructions

### Requirement: Reproducible quality workflow
The project configuration and documentation SHALL define a reproducible local workflow for dependency synchronization, formatting checks, lint checks, tests, and coverage reporting. Tool-generated caches, coverage reports, and other local development artifacts SHALL be excluded from version control.

#### Scenario: Contributor validates a change
- **WHEN** a contributor runs the documented quality workflow
- **THEN** uv, Ruff, pytest, and pytest-cov execute using the configuration in `pyproject.toml`

#### Scenario: Quality tools generate artifacts
- **WHEN** formatting, linting, testing, or coverage commands generate local artifacts
- **THEN** those artifacts are not shown as untracked files by Git

### Requirement: Non-feature maintenance boundary
The agentic setup workflow SHALL explicitly limit its implementation scope to instructions, documentation, skills, ignore rules, and development-tool configuration. It SHALL NOT require Django installation or changes to application behavior.

#### Scenario: Applying the maintenance change
- **WHEN** the tasks for this change are implemented
- **THEN** no reservation models, views, templates, migrations, or user-facing application features are introduced
