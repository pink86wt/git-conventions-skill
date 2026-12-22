# v1.1.0 proactive workflow walkthroughs

The primary author walked these fictional inputs through SKILL.md and the
[proactive workflow](../references/proactive-workflow.md), checking the stated
scope, decision gates and proposed output below. These are **static instruction
walkthroughs**, not observed live-agent responses or automated behavioral tests.
No fixture repository, branch, index entry, commit or instruction file was created
or modified to perform them. Each row retains the user's manual Git workflow.

| # | Scenario / input | Static walkthrough result |
|---|---|---|
| 1 | New settings feature on main; documented workflow requires a dedicated branch; candidate has no local/cached conflict | Propose `feat/add-settings-page`; wait for the required branch decision before dependent implementation. No creation/switch. Main's name alone did not establish protection. |
| 2 | Cache fix on protected release/stable; docs prohibit development there | Propose project-compliant `fix/cache-expiry`; explain the documented blocker and wait. Do not silently edit on the protected workflow or switch branches. |
| 3 | Ticket-based task PC-62; Paper Comet documents `{ticket}/{description}`; title says add map filter | Propose `PC-62/add-map-filter` after validation, not a provider-derived pattern. Context from an existing ticket skill can be reused without another lookup. |
| 4 | Topic branch required; documented `{namespace}/{type}-{ticket}-{description}`; both namespace and ticket missing | Group two ordinary chat questions, accept free-form input; no invented identifiers or purportedly usable name. Wait for the required decision; silence authorizes nothing. |
| 5 | Continue settings task on feat/add-settings-page, whose purpose/context match | Continue authorized implementation without a redundant branch suggestion, switch or rename. |
| 6 | Settings implementation and related tests complete; inspected changes are unstaged | Final summary includes `feat(settings): add settings page`, labelled as task-related unstaged scope; no staging/commit. |
| 7 | Expired-session fix complete, relevant implementation and tests staged | Suggest `fix(auth): reject expired sessions` for those inspected staged changes; no commit. |
| 8 | Installation guide changes complete; no code changes | Suggest `docs(readme): clarify installation guide` for the inspected documentation scope; no version/type invention from filenames alone. |
| 9 | User requested two distinct completed responsibilities: session fix in auth/session code + tests, and guide cleanup in README; pre-existing draft.txt is unrelated | Suggest two atomic messages (`fix(auth): reject expired sessions`, `docs(readme): clarify installation guide`) with their files/hunks. Exclude draft.txt rather than turning it into a third commit. |
| 10 | Completed settings task spans a staged implementation hunk and unstaged related tests; unrelated README edits are staged; relevant new test file inspected | Suggest one task-scoped message, label mixed staged/unstaged/untracked scope and exclude unrelated README work. Do not imply the current index alone matches the suggestion. Direct SUGGEST would still inspect the index first. |
| 11 | Settings work unfinished or required tests failing, with no separately complete independent unit | Defer commit suggestion; report primary-task progress/blocker. Do not create a premature message or commit just to mark progress. |
| 12 | Read-only code review or explanation, no implementation unit completed in this task | No unsolicited branch or commit suggestion. An explicit Git REVIEW request still follows the existing read-only mode. |
| 13 | No GIT-CONVENTIONS.md; CONTRIBUTING.md clearly requires `PC-62 Add: ...` subjects and `feature/{ticket}` branches | Follow documented custom format (`PC-62 Add: map filter`, `feature/PC-62`), not skill defaults. Do not generate a required config file or execute unsupported script defaults. |
| 14 | Skill selected for a repository-changing task without AGENTS.md or CLAUDE.md integration | Apply discovery and lifecycle guidance if loaded; do not create instruction files. Automatic selection itself is not established by this walkthrough or guaranteed. |
| 15 | Existing approved proactive AGENTS.md instructions apply; current branch suitable; completed fix is inspected | Reuse that guidance, skip new-branch noise and suggest the scoped fix message on completion. Do not alter the instruction file. |
| 16 | UI implementation and testing skills already own the settings task; task conventions available | Reuse their scope/results, add at most a relevant task-start branch suggestion and completion message, and preserve the primary workflow. A consequential conflict is reported, not silently overridden. |
| 17 | Same completed task summarized again; no relevant diff/rule changes, or user has committed manually and nothing remains | Do not repeat branch/commit suggestions. No hidden persistent state, hook or mutation is needed. A fresh session cannot guarantee knowledge of prior suggestions. |
| 18 | INIT finds equivalent Git workflow instructions in both agent files | Reuse/link the canonical existing guidance; no duplicate section or automatic edit. If changes are needed, propose concrete file-specific patches. |
| 19 | Only an AGENTS.md integration patch has explicit approval; CLAUDE.md also exists | That approval does not cover CLAUDE.md. Leave its proposal pending and never modify global agent configuration. This walkthrough performs no actual instruction-file edits. |
| 20 | Optional branch recommendation on main; project explicitly permits current-branch work; no protected workflow blocker | Suggest a validated name if useful, continue independently authorized implementation on the current branch without switching, and do not interpret an unanswered suggestion as permission. |
| 21 | A proposed branch collides with an existing local or cached remote ref | Do not present it as available. Assess reuse or a project-compliant alternative; a switch still needs explicit authorization. Do not fetch or create a branch to resolve the conflict. |

For every row, Git suggestions are read-only and no staging, commit, branch
mutation, history edit, push or instruction integration is authorized by the
suggestion itself. This is a static consistency finding, not proof of future
model compliance. Runtime validator regression coverage is separate in the
[validation report](../references/validation.md).

Outstanding live acceptance: run the scenarios in fresh Codex, Claude Code and
OpenCode sessions with recorded versions/settings, task responses and before/after
repository state. Check discovery without explicit invocation, approved project
instruction integration, collaboration with other skills, deduplication and
absence of unauthorized mutations. Keep live execution within the permissions of
that future test session; this update does not authorize repository management.
