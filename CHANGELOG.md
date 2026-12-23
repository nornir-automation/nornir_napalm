# Changelog

All notable changes to this project are documented in this file.

## [Unreleased]

### Changed

- **Requires nornir 3.7.0b1 or later.** The tasks now declare the type of their result
  (`Result[...]`), which nornir 3.7 uses to type the result of `nr.run()` and `task.run()`.
  `napalm_rollback` and `napalm_confirm_commit` return `Result[str]`, `napalm_configure`
  returns `Result[None]`, and `napalm_ping`, `napalm_validate` and `napalm_cli` use the types
  that napalm declares for the matching driver methods.
- Development: mypy 1.9.0 -> 2.4.1, as recommended by nornir 3.7. mypy now reads napalm's
  annotations (`follow_untyped_imports`) instead of skipping every module without type
  information (`ignore_missing_imports`).

### Fixed

- Opening a napalm connection for a host without a platform now raises `ModuleImportError` with a
  message that names the host and says to set `platform`. Before, napalm raised the same
  exception with "Please provide a valid driver name."

## [0.6.0] - 2026-08-03

### Changed

- **Dropped support for Python 3.8 and 3.9.** The minimum supported version is now Python 3.10.
- Added Python 3.13 and 3.14 to the supported versions (3.10 - 3.14).
- Migrated packaging and dependency management from Poetry to [uv](https://docs.astral.sh/uv/),
  using the `uv_build` backend. Nothing changes for consumers installing from PyPI.
- Replaced `black` and `pylama` with [ruff](https://docs.astral.sh/ruff/) for formatting and
  linting. Source files were reformatted accordingly (no behaviour change).

### Added

- `py.typed` marker, so type checkers now pick up the inline type annotations shipped with the
  package ([#85](https://github.com/nornir-automation/nornir_napalm/pull/85)).

### Fixed

- Refreshed the CI workflows, `Makefile` and `Dockerfile` to build and test against the current
  Python versions.
- Numerous transitive development dependency bumps.

[0.6.0]: https://github.com/nornir-automation/nornir_napalm/compare/v0.5.0...v0.6.0
