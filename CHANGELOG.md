# Changelog

## [1.0.0] - 2026-12-21

### Added
- Seven modes for project-specific commit and branch conventions.
- Optional human-readable configuration with strictly parsed deterministic settings.
- Optional POSIX commit-msg hook and on-demand branch validation.
- Cross-agent installation documentation, fictional examples and validation fixtures.

### Fixed
- Exit successful conventional validation explicitly and disconnect unused AWK stdin to prevent waiting for EOF in interactive/open-pipe environments.
- Reject nonregular message/config inputs and add bounded subprocess tests, open-stdin regressions and timeout descendant-cleanup coverage.
- Reject malformed/unsupported regex configuration before matching, and normalize native AWK failures to exit 2 without exposing engine diagnostics.
- Preserve full-match semantics without wrapping configured expressions in anchor groups; explicitly check interval support and portable syntax.
- Expand malformed-regex, data-only, custom-pattern and runtime-error regression tests, with optional installed-AWK selection for maintainers.

This version is prepared locally; the GitHub repository has not yet been published.
