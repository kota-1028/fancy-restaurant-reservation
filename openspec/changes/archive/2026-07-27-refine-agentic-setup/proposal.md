## Why

The project has baseline agent guidance and Python tooling, but the operational documentation and local automation setup do not yet provide a complete, consistent workflow for future Django development. Refining them now prevents agents and contributors from relying on stale commands, incomplete quality checks, or undocumented local conventions before application implementation begins.

## What Changes

- Align `AGENTS.md` and `openspec/config.yaml` so they describe the same current repository state, documentation hierarchy, validation workflow, and boundaries for non-feature maintenance.
- Add a small, project-local skill setup for recurring repository maintenance and quality-review work, while retaining the existing Django and OpenSpec skills.
- Rewrite the README as an accurate developer entry point with prerequisites, setup, current commands, quality checks, project layout, and a clear distinction between the current scaffold and planned application behavior.
- Refine `pyproject.toml`, `.gitignore`, and test tooling configuration to make formatting, linting, tests, coverage, and generated artifacts reproducible and appropriately excluded.
- Document a single verification sequence for changes that affect documentation, tooling, or future application code.
- Explicitly exclude Django application features, data models, reservation logic, user interfaces, and deployment configuration from this change.

## Capabilities

### New Capabilities
- `project-agentic-workflow`: Consistent project instructions, local agent skills, developer documentation, ignore rules, and quality-tool workflow for contributors and coding agents.

### Modified Capabilities

None.

## Impact

Affected files include `AGENTS.md`, `openspec/config.yaml`, `README.md`, `pyproject.toml`, `.gitignore`, project-local skill definitions, and test/tooling configuration. No application APIs, dependencies for Django, reservation behavior, or runtime features will be added.
