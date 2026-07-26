---
name: project-maintenance
description: Maintain repository documentation, local tooling, ignore rules, and quality configuration without implementing application features.
---

# Project Maintenance

## Use

Use this skill for recurring maintenance of repository instructions, README
content, `pyproject.toml` quality-tool settings, `.gitignore`, and local
development workflow. Do not use it for Django application implementation,
OpenSpec change planning, or code review; use the existing Django, OpenSpec,
and review skills instead.

## Canonical References

- Read `AGENTS.md` for repository conventions and maintenance boundaries.
- Read `openspec/config.yaml` for project-level OpenSpec context.
- Treat `openspec/specs/` as the accepted behavior source.
- Read the applicable artifact in `openspec/changes/` before implementing an
  active change.
- Keep `README.md` accurate as the developer setup and command reference.

## Workflow

1. Inspect the relevant configuration and current repository layout before
   editing documentation or ignore rules.
2. Keep documentation aligned with executable configuration and avoid adding
   dependencies, runtime configuration, or product behavior for maintenance
   work.
3. Run `uv sync`, `uv run ruff format --check .`, `uv run ruff check .`, and
   `uv run pytest` in order when the applicable tools are available.
4. Confirm generated caches and reports are ignored and review Git status for
   unintended artifacts.
