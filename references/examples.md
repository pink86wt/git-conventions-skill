# Fictional project examples

All project names, ticket identifiers and developer namespaces below are fictional. Provider names identify optional contextual sources only. Any project can choose any pattern.

| Project | Context source | Project-defined pattern | Example |
|---|---|---|---|
| Cloud Orchard | Jira | `{type}/{ticket}/{description}` | feat/CO-417/add-map-filter |
| Harbor Lantern | Azure DevOps | `{namespace}/{type}-{ticket}-{description}` | dev-example/fix-8201-resolve-search |
| Paper Comet | Jira | `{ticket}/{description}` | PC-62/update-readme |
| Quiet Meadow | Manual | `feature/{ticket}` | feature/QM-38 |
| Cedar Atlas | GitHub Issues | `{type}/{description}` | docs/update-readme |
| Silver Finch | Azure DevOps | `users/{namespace}/{ticket}` | users/dev-sample/9302 |

Harbor Lantern joins all components after the namespace with hyphens.

Example branch_regex for Cloud Orchard:

```text
(feat|fix|refactor)/CO-[0-9]+/[a-z0-9]+(-[a-z0-9]+)*
```

For Harbor Lantern (namespace configurable, never a skill constant):

```text
[a-z][a-z0-9-]*/(feat|fix|refactor)-[0-9]+-[a-z0-9]+(-[a-z0-9]+)*
```

Document the required namespace source separately. Checking its shape does not establish that it belongs to the developer. Optional ticket example: `(feat|fix)/(CO-[0-9]+/)?[a-z0-9]+(-[a-z0-9]+)*`; prose must state when omission is permitted.

Custom commit example, independent of ticket provider:

```git-conventions
commit_format=regex
commit_subject_regex=PC-[0-9]+ (Add|Fix|Document): .+
length_policy=off
```

Default messages: `feat(skill): add branch naming support`, `fix(audit): improve token detection`, `docs(readme): update installation guide`, `refactor(auth): simplify token validation`.

Missing namespace or an unknown existing ID: ask only when the applicable policy needs it. For confirmed none/pending, use the permitted project no-reference rule and do not repeatedly request an ID; see [task context](task-context.md). Never invent required values. Conflicting docs (`{ticket}/{description}` versus `{type}/{ticket}`) with mixed history: report both sources and ask which applies. An integration being available does not settle the conflict.

## Ordinary development examples

These use the skill defaults only when the project has no documented alternatives. No explicit skill invocation is needed; see the [proactive workflow](proactive-workflow.md) for staging scope and approval decisions.

| Ordinary request / context | Lightweight suggestion |
|---|---|
| Add a settings page; a topic branch is useful | Before work: **Suggested branch:** `feat/add-settings-page`; after inspected completed changes: **Suggested commit:** `feat(settings): add settings page` |
| Fix expired-session acceptance on an appropriate existing branch | No new branch suggestion; after completion: **Suggested commit:** `fix(auth): reject expired sessions` |
| Clarify the installation guide | After completion: **Suggested commit:** `docs(readme): clarify installation guide` |
| Implement Paper Comet task PC-62; its project pattern is `{ticket}/{description}` | **Suggested branch:** `PC-62/add-map-filter`, independent of the ticket provider |
| Explain the authentication flow without changing files | No unsolicited Git suggestion |

A project requiring topic branches before edits makes the branch decision a blocker; the suggestion alone is never authorization to create/switch. A repeated summary with unchanged task content should not repeat the message. Distinct completed responsibilities use atomic messages with associated files/hunks; pre-existing unrelated edits remain excluded.

## No-reference patterns and branch grouping

The following fictional projects define their own rules, independent of provider.
Each text block is an example branch_regex value, not executable configuration or
a complete GIT-CONVENTIONS.md. State eligibility is defined once in [task context](task-context.md).

### Fallback — Maple Forge

Known: `feat/MF-123/add-service`. None/pending: `feat/NO-REF/add-service`.
This project explicitly configures NO-REF as a placeholder, not a real identifier:

```text
(feat|fix)/(MF-[0-9]+|NO-REF)/[a-z]+(-[a-z]+)*
```

### Omit — Amber Harbor

Known: `dev-example/fix-12345-search`. None/pending:
`dev-example/fix-search`. The documented optional segment includes its hyphen:

```text
[a-z]+(-[a-z]+)*/(feat|fix)(-[0-9]+)?-[a-z]+(-[a-z]+)*
```

### Ticket-free — Cedar Atlas

No ticket required: `feat/add-dark-mode`. This shape also works when future ticket
creation is permitted, without inventing a placeholder:

```text
(feat|fix)/[a-z]+(-[a-z]+)*
```

### Custom — Lumen Grove

Known: `feat/LG-42/add-service`. Its documented no-reference alternative is an
initiative name, for example `initiative/service-rollout`:

```text
(feat/LG-[0-9]+/[a-z]+(-[a-z]+)*|initiative/[a-z]+(-[a-z]+)*)
```

### Required — Slate Brook

This project requires an existing reference, for example `fix/SB-17/search`:

```text
(feat|fix)/SB-[0-9]+/[a-z]+(-[a-z]+)*
```

This shape rejects fallback/omitted forms; none/pending needs an explicit project
exception or deferral, not an invented ID. All of these patterns validate syntax
only, not whether a reference/policy is real.

An initiative branch may contain related service and UI tasks with separate atomic
commits. A user can explicitly group an unrelated documentation fix there if the
applicable workflow permits or their instruction resolves the naming policy.
A branch named `feat/MF-123/add-service` can host MF-124 follow-up work when
appropriate; that mismatch alone does not require creation or renaming. Later
creating MF-125 for earlier pending work does not rename a NO-REF branch.

## Task drafts from evidence

- Prospective request: "Add a dark-mode toggle". Title: `Add a dark-mode toggle`.
  Description: `Planned work: add a dark-mode toggle.` Do not invent persistence,
  device support or acceptance criteria that were not supplied.
- Retrospective request after a verified expired-session fix: title
  `Reject expired sessions`; description `Completed: reject expired sessions.`
  Mention tests only if their execution/results are available.
- Independently configured English title / Italian description, from the same
  verified fix: title `Reject expired sessions`; description
  `Completato: rifiutare le sessioni scadute.` Commit defaults remain English.
- Explicit "Prepare a task in Italian": title `Rifiutare le sessioni scadute`;
  description `Completato: rifiutare le sessioni scadute.` No provider is needed.
- Investigation with an unverified caching hypothesis: separate observed symptoms
  from `Hypothesis: caching may be involved`; do not present a confirmed root cause.

TASK can group related changes when requested without forcing one commit, and can
prepare future work without a repository. A pending-ticket draft is copyable text,
not an automatically created Jira/Azure DevOps/GitHub Issues item.
