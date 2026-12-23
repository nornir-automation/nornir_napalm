# Changelog

All notable changes to this project are documented in this file.

## [Unreleased]

## [0.7.0] - 2026-12-23

**0.7.0 is the last release of nornir_napalm to support Python 3.10.** Upgrade to
Python 3.11 or later before installing the next release.

### Added

- Added support for Python 3.15. The supported versions are Python 3.10 through 3.15.

### Changed

- **Requires [Nornir 3.7.0](https://github.com/nornir-automation/nornir/releases/tag/v3.7.0)
  or later in the 3.x series.** You can keep your existing inventory and synchronous task calls.
- All seven NAPALM tasks now declare their result types. For example, when you run
  `napalm_rollback` with `nr.run()` or `task.run()`, your type checker can infer that
  `multi.result` is a string. Check `multi.failed` first, since failures can return error text.
  `ty` infers all seven result types. mypy 2.4.1 infers `Any` for `napalm_get`,
  `napalm_cli`, `napalm_ping`, and `napalm_validate`.
- Updated mypy from 1.9.0 to 2.4.1 and enabled checks against NAPALM's type annotations.

### Fixed

- If a host has no platform, the `ModuleImportError` message now names the host and
  explains where to set `platform` in the inventory.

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

[Unreleased]: https://github.com/nornir-automation/nornir_napalm/compare/v0.7.0...main
[0.7.0]: https://github.com/nornir-automation/nornir_napalm/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/nornir-automation/nornir_napalm/compare/v0.5.0...v0.6.0
