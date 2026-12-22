# Changelog

## [1.1.0] - 2026-12-22

### Added
- Proactive, context-aware branch and commit suggestions during ordinary repository development without requiring explicit invocation.
- Shared lifecycle guidance for branch suitability, required decisions, task-scoped mixed-staging suggestions, atomic changes and avoiding repeated or premature suggestions.
- Propose-only proactive AGENTS.md/CLAUDE.md integration template with separate per-file approval and documented automatic activation limitations.
- Ordinary development examples and static walkthrough coverage for lifecycle, mixed changes, interoperability and authorization scenarios.

### Changed
- Broadened skill discovery description and OpenAI UI metadata while retaining implicit invocation and all seven existing modes.
- Clarified explicit staging authorization and kept direct SUGGEST staged-first behavior, project precedence and optional integrations unchanged.
- Updated version metadata and the packaging regression assertion to 1.1.0. Runtime validators/hooks and their portability fixes are unchanged.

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

