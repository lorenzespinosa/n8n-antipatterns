# Changelog

All notable changes to this project are documented here. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the
project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- CI workflow that runs the offline link checker and its self test on
  every push to main and every pull request, plus weekly update checks for
  the workflow's actions.

### Changed

- README: why the catalog exists, a quick start, sample output,
  limitations, related tools, and support and contact. The source count
  now reads 40 cited sources, matching the catalog (it said 39).
- sources.md: the n8n-lint reference now names every rule id the catalog
  cites and points at version 3.0.0.
- ERR-2: the BP-05 note no longer lists only two of the settings the rule
  accepts.

## [0.1.0] - 2026-11-07

### Added

- Initial catalog of 30 recurring n8n workflow mistakes across 7
  categories: error handling (5), credentials and secrets (4),
  performance and memory (5), workflow structure and naming (4),
  expressions (4), CI and version control (4), security (4).
- sources.md listing 39 fetched public sources with fetch dates.
- scripts/check-links.zsh, an offline link validator with a self test.
- README with review checklist usage and the n8n-lint rule mapping.
- MIT license.
