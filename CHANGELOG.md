# Changelog

## [1.2.0] - Unreleased

### Added
- TAG as the ninth mode: project-specific tag review/suggestions, historical release identification, missing/inconsistent tag findings, manual commands and requested version-increment proposals.
- Optional SemVer, CalVer or custom versioning/tag policies in human-readable project documentation, including tag type/annotation, readiness, release branches, prereleases and optional release notes.
- Proactive tag suggestions explicitly disabled by default, with project opt-in, completed-release evidence, conflict checks and deduplication.
- Historical-target evidence/confidence guidance, separate creation/publication approvals, command-only safeguards and static release scenarios.

### Changed
- Version metadata and packaging assertion updated to 1.2.0; all eight original modes, task context/drafting and existing approval gates retained.
- Runtime validators/hooks and deterministic configuration keys remain unchanged. No mandatory release workflow, signing tool, external integration or dependency was added.

## [1.1.0] - 2026-12-22

### Added
- Proactive project-specific branch/commit suggestions throughout repository development, without requiring explicit invocation or taking over the primary workflow.
- Shared task/ticket context: known, unknown, none, pending and multiple; project-defined required/fallback/omit/custom naming, broader multi-task branches and independent atomic commits.
- TASK as the eighth mode, drafting prospective or retrospective titles/descriptions with independent language preferences, approved templates and evidence/assumption boundaries; no automatic external ticket creation.
- Propose-only proactive AGENTS.md/CLAUDE.md integration with separate per-file approval, automatic activation limitations and optional pending-ticket drafts.
- Fictional no-reference naming/multilingual task examples, semantic configuration guidance, static scenarios and regex-only pattern checks.

### Changed
- Broadened skill description and OpenAI UI metadata while preserving implicit invocation, all seven original modes, strict authorization gates and direct SUGGEST's staged-first behavior.
- Respect current-branch grouping decisions; avoid ticket-ID equality assumptions, repeated requests for absent/pending IDs, duplicate drafts and automatic branch renames.
- Keep lifecycle/task preferences in human-readable project prose and reuse existing regex settings; no new runtime parser, dependencies or hook installation.
- Version remains 1.1.0 for this coherent update. Runtime validators/hooks and their portability fixes are unchanged.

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

