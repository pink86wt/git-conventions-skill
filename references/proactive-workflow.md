# Proactive workflow across modes

Use this guidance during repository-changing feature, fix, ticket, refactoring and documentation tasks, including completion/review of their resulting changes. No explicit skill invocation is required for proactive checks; they complement the selected mode. Explicit TASK can also draft from requirements or notes without repository changes. The primary task continues to own implementation, testing and reporting; this skill adds relevant Git suggestions and useful task drafts. For an explicit Git request, keep the selected mode and its scope (especially staged-first SUGGEST). Never infer COMMIT or branch-operation authorization from ordinary implementation requests.

## Before implementation

Inspect the current repository, branch and working state read-only and resolve documented conventions using the shared precedence. Keep enough task-start context in the conversation to distinguish pre-existing edits later; do not write a hidden tracking file or expose sensitive diffs. Respect monorepo scope, protected branches and documented trunk/topic-branch workflows. A branch named main is not automatically protected; use actual project evidence. Handle detached HEAD or absent Git metadata explicitly, without initializing Git or changing branches.

Before proposing a new branch, apply the [shared task context](task-context.md) to branch suitability, task grouping, ticket lifecycle and no-reference policies. Evaluate purpose and explicit user intent, not ticket equality; an initiative branch or a single-ticket branch with expanded scope may already serve the work. Do not propose a new branch merely because the task continues, another skill loads, or implementation has several steps. For read-only code review, explanation or exploration, make no unsolicited branch/commit suggestions; explicit Git REVIEW remains available. When reviewing work completed as part of an implementation task, a final commit suggestion is still appropriate if that unit is complete.

If a dedicated branch is useful, resolve the project's actual pattern and required fields with the [branch rules](branch-conventions.md). Reuse available task/ticket/namespace context rather than repeating an integration lookup. Providers never choose patterns. Ask ordinary grouped chat questions for missing mandatory values or contradictory rules; do not invent a ready-to-use name. Validate syntax and local/cached-ref conflicts before presenting a usable name; disclose unavailable checks, and never fetch automatically. An existing matching branch may be a reuse candidate, not a reason to create a duplicate; switching still needs authorization.

Present one concise line when possible:

**Suggested branch:** `feat/add-settings-page`

Pause before dependent implementation when project instructions require a branch decision, changes would violate a protected-branch workflow, or the branch choice otherwise determines whether work is authorized. Explain the specific blocker and wait for the user to select an authorized action or perform it manually. Required values needed for that decision remain pending until answered. If branching is optional and implementation on the current branch is permitted, a suggestion or question need not stop independent authorized work: keep the current branch and do not infer consent to change it. Never silently override a protected workflow. Once a choice is declined/resolved, do not repeat it without a relevant change.

## After a meaningful unit

Inspect actual staged and unstaged diffs, status and relevant untracked content against task-start context. Attribute files/hunks to the completed task rather than selecting all current changes or inferring intent from names. Use available primary-skill/test results to judge completeness; do not run unrelated checks just to create a Git report. If work is incomplete, blocked or failing required checks, defer its commit suggestion; a separately complete independent unit can still qualify. No changes or a read-only task means no unsolicited Git message; explicit TASK drafts from supplied evidence remain available.

Use [commit rules](commit-conventions.md) for intent and conventions, but scope proactive suggestions to the completed task even if unrelated changes are staged. Inspect relevant untracked files before including them; do not assume all new files belong to this task. If task attribution is ambiguous, ask rather than claiming ownership. Preserve the staging area, worktree and unrelated work.

Include a concise final-summary line:

**Suggested commit:** `feat(settings): add settings page`

Briefly state whether its scope is staged, unstaged, untracked or mixed, and identify excluded unrelated work when needed (paths/hunks, not sensitive content). For mixed staging, make clear the message covers the task's inspected staged and unstaged portions, not necessarily the current index alone. Do not call it ready to commit until the actual staging scope agrees. Use [atomic-commit guidance](atomic-commits.md) for distinct completed responsibilities; list short messages with their files/hunks. Pre-existing unrelated edits never become an extra proposed commit merely because they are present. Task-specific atomic messages remain independent of ticket references in the branch name. Do not automatically stage or commit even if all changes are related.

Avoid duplicate suggestions using the conversation's task scope, relevant content, conventions and prior suggestions, not filenames alone. Do not repeat a suggestion in status updates or subsequent summaries when its relevant content has not changed, unless the user asks for it. If work was committed manually and nothing remains, omit it. No persistent cache, new hook or global setting is needed. A fresh session with no prior context cannot reliably know which suggestions were already shown; do not imply cross-session deduplication guarantees.

For meaningful work with a pending ticket, consider a concise title/description alongside the commit suggestion using [TASK drafting](task-drafting.md). Reuse known preferences and suppress repeated or declined drafts; confirmed ticket-free work does not imply a desire to create a ticket. Follow the shared context rather than re-asking for IDs that do not yet exist.

## Optional release-tag suggestions

Proactive branch/commit/task behavior does not enable proactive tags. They remain
off unless explicitly enabled by applicable project policy. For a release-completion
context, use [tags and versioning](tags-and-versioning.md) for target evidence,
readiness, existing-tag checks and deduplication; a version edit alone never
qualifies. Skip ordinary feature work and incomplete/already-tagged releases.
Explicit TAG requests bypass the proactive opt-in requirement, not safety gates.

## Coexistence and approvals

Use existing implementation/testing/review/UI/ticket/documentation skills when applicable, but require none of them. Reuse their evidence and combine Git suggestions with the normal progress/final messages; do not launch a separate Git workflow or verbose audit by default. Report consequential conflicts with applicable instructions instead of overriding them silently. Explicit restrictions such as no Git operations take precedence; if inspection is prohibited, omit an unverified suggestion rather than inventing evidence.

Suggestion permission is not mutation permission. Every staging, branch, tag or other Git mutation requires explicit user authorization. For COMMIT, show the exact message and staged scope and wait for approval as before. Branch creation and switching are separate authorized operations. Never push automatically, force-push, discard changes, change credentials/global Git or global agent configuration, or install dependencies/hooks automatically. Never rewrite history. Tag creation, tag publication and release publication require separate authorizations; never automatically move/replace/delete tags or publish GitHub Releases. Project instruction integration is optional and separately approved for each file; see [integration](project-integration.md).
