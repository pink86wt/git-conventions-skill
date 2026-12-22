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

Missing ticket or namespace: ask the user for the required value/source; do not invent one. Conflicting docs (`{ticket}/{description}` versus `{type}/{ticket}`) with mixed history: report both sources and ask which applies. An integration being available does not settle the conflict.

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
