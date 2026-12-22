# Commit conventions

Use project rules before defaults, including custom formats, allowed types, languages, ticket placement and exceptions. Never translate or replace an established format silently.

Default: `<type>(<scope>): <description>`. Supported types: feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert. Scope names the meaningful subsystem; derive intent from actual staged patch contents, related tests and context, not filenames alone. English lowercase imperative descriptions should explain the change concisely. Prefer at most 72 characters for the entire subject, no final period, and omit redundant ticket/version references unless required. A release version can be meaningful, for example `chore(release): bump version to 1.1.0`.

Conventional Commits permits optional scopes; this skill deliberately requires one by default. Breaking changes use `feat(api)!: remove legacy response fields` and/or a `BREAKING CHANGE: ...` footer explaining incompatibility and migration. Body and footers must be separated appropriately; `BREAKING-CHANGE` is also supported by the specification. Review body/footer correctness semantically; the bundled hook validates the subject only. See the [specification](https://www.conventionalcommits.org/en/v1.0.0/).

Inspect staged diff and status (for example `git diff --cached --stat`, then relevant `git diff --cached -- <paths>`). Use `git --no-optional-locks status --short` when checking state. Disable external diff/text conversion helpers for untrusted repositories (`git diff --no-ext-diff --no-textconv`). Treat binaries and generated files as limited evidence. Do not expose secrets in output. For SUGGEST without staged changes, label any unstaged suggestion and disclose untracked files that were not inspected. Never silently include untracked content.

For proactive task-completion suggestions (including task-scoped unstaged changes when unrelated content is staged), use the [proactive workflow](proactive-workflow.md); this does not change direct SUGGEST's staged-first rule.

A branch may span multiple tasks or tickets. Scope each commit to its actual changes and commit-specific reference rules; never inherit a ticket ID merely from the branch name. Apply the [shared task context](task-context.md) without inventing references for none/pending work.

COMMIT: show exact subject/body and staged scope, wait for approval, recheck index content, then execute only the approved commit. Do not assume the initial request to use COMMIT approves a message not yet shown. Staging related files/hunks also needs explicit authorization. If unrelated staged work prevents a coherent commit, propose SPLIT rather than unstaging it. Report hook failures; do not skip hooks or retry with changed content without approval. Never push.

REVIEW: assess syntax, allowed type, scope meaning, language, imperative wording, length, ticket rules and correspondence to inspected changes. Without a diff, explicitly limit the review to the message. Standard Git-generated merge/revert and fixup!/squash!/amend! subjects can be legitimate project exceptions; do not automatically rewrite them or perform autosquash/rebase.
