# Optional GIT-CONVENTIONS.md

Copy and adapt the following prose to the project; this is a proposal, not an installed configuration. Existing documentation can remain canonical instead.

````markdown
# Git conventions

## Commit messages
Use Conventional Commits: `<type>(<scope>): <description>`.
Allowed types: feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert.
Require a meaningful scope; use English lowercase imperative descriptions.
Recommend a 72-character complete subject; no final period.
Use `!` and/or BREAKING CHANGE footers for incompatible changes.
Omit redundant ticket/version references unless the release policy requires them.

## Branches
Pattern: `{type}/{description}`. Description: concise English kebab-case.
No ticket or namespace required. Protected branches: main and release/*.
If tickets or namespaces become required, document their source and exact format.
Document optional segments, capitalization, custom placeholders and exceptions here.
Ticketing system: none required; provider choice does not determine naming.

## Branch scope and ticket lifecycle (semantic policy)
Related tasks may share a feature/initiative branch. Unrelated tasks may share it
only when explicitly requested or permitted by this project's workflow.
A differing ticket ID alone does not require a new branch; respect an explicit
choice to continue. Never automatically rename when scope grows or an ID arrives.
Ticket states: known, unknown, none, pending, multiple; distinguish an unknown
existing ID from an ID that does not exist yet. Multiple-ticket naming follows
this project's documented group/primary-ticket rule, not arbitrary ID selection.
No-reference naming policy: omit. The ticket-free form is `{type}/{description}`.
Fallback identifier: not configured (define an exact literal only for fallback).
For none/pending, development before ticket creation is permitted by this example
workflow. Request a missing existing ID only if a required output needs it.
Adapt these project choices; required/fallback/omit/custom are conceptual policies,
not extra machine keys or provider defaults.

## Task drafts (semantic preferences)
Task title language: English. Task description language: English.
Configure these independently; explicit task-language requests take precedence.
Title format: concise summary; prefer at most 80 characters (recommendation).
Description: short context and requested/completed work; label plans, assumptions
and verified implementation separately. Terminology: use the project's glossary.
Optional template: reuse an existing project task template if documented.
Acceptance criteria: optional; include only supplied/agreed or applicable documented
criteria. Do not invent missing fields, repro steps or results to fill a template.
Bug: observed/expected behavior and verified evidence, where available.
Feature: requested goal and scope. Technical task: known motivation/constraints.
Draft text only; external ticket creation needs separate explicit authorization.

## Tags and versioning (optional semantic policy)
Tags used: follow this project's established policy; no universal requirement.
Proactive tag suggestions: disabled. Installation does not enable them.
Explicit TAG requests remain available independently of this proactive setting.
Versioning scheme: use the project's SemVer, CalVer or custom definition; do not
infer a scheme or impose one if it is unspecified.
Version metadata sources: identify the actual canonical file(s)/package scope.
Tag pattern: reuse the documented prefix/version/package mapping; otherwise
present a naming proposal for explicit approval rather than imposing a v-prefix.
Tag type: follow project policy (annotated/lightweight/signed); absent a policy,
propose annotated. Annotation format/language: reuse project convention or propose
one for the requested tag. Do not silently override signing settings.
Release branches/merges: follow existing requirements; none introduced by the skill.
Readiness: establish the completed version from project-required implementation,
checks, metadata/changelog and any release records. A metadata edit alone is not
a completed release. Historical targets need exact verified IDs and confidence.
Prereleases: document allowed channels, numbering, readiness and final promotion.
Optional release docs: reuse existing docs; create/update only when authorized.
Tag creation, tag push and release publication each need separate explicit approval.
Never automatically replace/delete/move tags, force-push them or rewrite history.

## Deterministic settings
```git-conventions
commit_format=conventional
types=feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert
scope=required
description_regex=[a-z][^A-Z]*
subject_limit=72
length_policy=warn
generated_messages=allow
branch_regex=(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)/[a-z0-9]+(-[a-z0-9]+)*
```

Semantic review additionally checks imperative mood, meaningful scope, ticket
validity, protected branches, atomicity and correspondence to the actual changes.
````

## Settings grammar

Exactly one fence opened by literal ` ```git-conventions` (without the leading space) and closed by literal ` ``` ` (without surrounding spaces) is supported. Inside: `key=value`, no spaces around keys or equals; blank lines and lines beginning with optional whitespace then `#` are ignored. Values are literal, unquoted, single-line data. Duplicate/unknown keys, empty values, missing/unterminated/multiple blocks and invalid enum values fail with exit 2. Prose outside the block is for agent review, not executable configuration. An explicit config path must name a readable regular file; symlinks to regular files are supported. FIFOs, devices and directories are rejected with exit 2. Auto-discovered nonregular or dangling-symlink configuration is also an error. The validator never consumes inherited stdin. Without an explicit path the script uses repository-root GIT-CONVENTIONS.md if present, otherwise announces skill defaults; it does not search other documentation or infer precedence. The agent must resolve documented rules first and pass an approved settings file when necessary. Never apply script defaults against known conflicting project rules.

| Key | Supported values / default |
|---|---|
| commit_format | conventional (default), regex |
| types | Full type POSIX ERE; default types above |
| scope | required (default), optional |
| description_regex | Full description POSIX ERE; default `[a-z][^A-Z]*` |
| subject_limit | Positive integer; default 72 |
| length_policy | warn (default), error, off |
| generated_messages | allow (default), validate, reject |
| commit_subject_regex | Required full-subject POSIX ERE for regex format |
| branch_regex | Full branch-name POSIX ERE; default above |

Regex format replaces conventional header/description checks; length and generated-message policy still apply. Use it for any custom commit style, including different capitalization, scopes, ticket placement and allowed types. In that mode encode all required syntax in commit_subject_regex. Settings for the other format do not enforce additional checks. Regexes use the portable ERE subset below, not PCRE. All configured regexes are checked eagerly, including settings inactive in the current mode and before generated-message exceptions. Invalid/unsupported patterns return exit 2 with the setting name; they are configuration errors, not ordinary nonmatches. No raw regex or subject is echoed. Never place secrets in settings. C locale makes length byte-based; multibyte character counts require semantic/project tooling review.

## Portable regular expressions

Supported: literals, `.`, groups, nonempty alternatives, `*`, `+`, `?`, ordinary bracket sets/ranges, negation and standard POSIX classes such as `[[:digit:]]`. Use `[0-9]` instead of `\d`. Optional fields use groups and `?`; groups and alternative branches must not be empty. Backreferences, lookarounds, noncapturing groups, lazy/repeated quantifiers, unknown escapes and locale-specific collating/equivalence elements are unsupported.

Full matching checks `match()` position and `RLENGTH` against the input length, without adding anchors/groups to the expression. Existing explicit anchors are accepted: `^` at a branch start and `$` at a branch end. Mid-branch anchors such as `$(touch file)` are rejected before reaching the native compiler. To match shell-looking text literally, escape regex metacharacters, for example `\$\(touch marker\)`; it remains data and is never executed.

Outside brackets, backslash may escape regex punctuation (`\`, `.`, `^`, `$`, `[`, `]`, `(`, `)`, `|`, `*`, `+`, `?`, `{`, `}`) or `/`. Inside brackets, backslash escapes are excluded because behavior differs across implementations: put a literal `-` first or last, a literal `]` first (after optional negation), and a literal `[` in `[[]`. Ranges use ascending C-locale character order. Standard POSIX class names are supported; class-based range endpoints are not.

Intervals `{n}`, `{n,m}` and `{n,}` require a runtime capability probe. Older mawk builds without interval support report exit 2 instead of interpreting them literally. Explicit bounds must be between 0 and 255 and ordered; larger bounds are outside this validator's portable subset. Prefer `+`, `*` or `?` when the required rule allows them.

A literal syntax scan catches known malformed/undefined constructs; the native compiler still handles the supported expression. Any remaining native compiler/runtime failure, regardless of AWK exit code, becomes a generic validation error with exit 2. The shell accepts an explicit result record from a successful AWK process to distinguish nonmatches (exit 1) from errors; it never assumes a native AWK exit 1 means a convention violation. The conflict-checking subprocess follows the same error rule. Engine resource/time limits remain platform-dependent; this wrapper is not a resource sandbox. See [executed platform coverage](validation.md).

Unsupported prose requirements are not enforced by the script. Unknown machine keys fail rather than being ignored. Model complicated optional fields in branch_regex with groups and `?`, or keep them for semantic/existing-tool review. No template interpolation, shell expansion, includes or arbitrary executable rules exist.

## Semantic preferences versus machine settings

The branch-scope, ticket-state/no-reference, task-draft and tag/version sections above are
human-readable policies interpreted by the agent. Keep them outside the strict
settings fence; do not add keys such as ticket_policy, task_title_language, tag_regex or proactive_tags to it.
The validator rejects unsupported keys. There is no new parser or schema version.
See [task context](task-context.md) for the single policy/state definition and
[task drafting](task-drafting.md) for drafting behavior. Existing documentation can
remain canonical instead of this optional file.

The existing branch_regex may encode the project's allowed known/fallback/omitted
or custom name shapes, including literal placeholders and optional separators.
Use [the examples](examples.md) to adapt those shapes. Regex acceptance cannot
select a policy, authorize a state transition or determine whether unrelated tasks
belong together. Task language, title preferences and description semantics are
AI/project-review concerns, not commit-msg hook checks.

Tag/version policy uses prose and the [shared TAG workflow](tags-and-versioning.md),
not additional parser keys. The commit-msg hook/branch validator does not enforce
release readiness, version increments, tag types/signatures or historical targets.
Tag ref syntax can be checked with Git's native read-only ref validation when
permitted; semantic release review still needs evidence. Enabling proactive branch/
commit suggestions never implicitly enables proactive tag suggestions.
