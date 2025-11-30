# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Repository overview

- Current contents: this repository only contains the `.git` directory; no application code, configuration, or documentation has been committed yet.
- Project name suggests this repo is intended for an "mlops pipeline orchestrator", but the actual tech stack, frameworks, and tooling are not yet defined in the codebase.
- Before assuming any particular language or framework, re-scan the repo for files like `README.md`, `pyproject.toml`, `requirements.txt`, `Dockerfile`, `Makefile`, or a `src/` directory, as these may be added later.

## Common commands

At the moment, there are no project-specific build, lint, or test commands defined in this repository (no `README`, `pyproject.toml`, `requirements.txt`, `Makefile`, `package.json`, or test configuration files are present).

Use these generic git commands while the project is being set up:

- Show repository status: `git status`
- View recent commits without paging: `git --no-pager log --oneline --graph --decorate`

Once build, lint, and test tooling is added (for example via `pyproject.toml`, `requirements.txt`, or other configuration files), add the canonical commands here (e.g. how to run the full test suite and a single test) and keep them in sync with the README.

## Architecture and structure

Because there is no source code or configuration yet, there is no established architecture or directory layout to describe.

When project structure is added, summarize the high-level architecture here. Focus on:

- Top-level directories (for example: `src/`, `tests/`, `infra/`, `docs/`) and their responsibilities.
- How the orchestrator is structured (for example: pipeline definitions, DAGs/workflows, task operators, configuration management, and deployment/runtime layer), once those concepts exist in the code.
- Where integration points live (for example: cloud providers, data warehouses, model registries, or orchestration backends) after they are implemented.

Update this file as the codebase evolves so future Warp instances can quickly understand how the project is organized and how to run its tooling.
