# Changelog

All notable changes to this project are documented in this file.

## [Unreleased]

## [0.7.0] - 2026-12-23

### Changed

- **Nornir 3.7.0 or later in the 3.x series is now required.** If your project pins
  an earlier version, update the constraint to `nornir>=3.7.0,<4` and refresh your
  lockfile. Existing inventory and synchronous task calls still work.
  ([#127](https://github.com/nornir-automation/nornir_napalm/pull/127))

### Added

- Python 3.15 support. **0.7.0 is the last release of nornir_napalm to support Python 3.10.**
  Move to Python 3.11 or later before your next upgrade.
  ([#127](https://github.com/nornir-automation/nornir_napalm/pull/127))
- All seven NAPALM tasks now declare their result types so editors and type checkers
  can infer the type of `multi.result` after `nr.run()` or `task.run()`.
  ([#126](https://github.com/nornir-automation/nornir_napalm/pull/126))

### Fixed

- When a host has no platform, `ModuleImportError` now identifies the host and tells
  you to set `platform` on the host or in `connection_options.napalm`.
  ([#126](https://github.com/nornir-automation/nornir_napalm/pull/126))

### Known limitation

- mypy 2.4.1 infers `Any` for the results of `napalm_get`, `napalm_cli`, `napalm_ping`,
  and `napalm_validate`. `ty` infers the declared types for all seven tasks.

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
