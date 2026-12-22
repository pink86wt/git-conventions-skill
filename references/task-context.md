# Shared task, ticket and branch context

Resolve context from explicit user instructions, applicable project documentation,
evidence-backed repository practice, then skill defaults. This reference is shared
by BRANCH, TASK and proactive suggestions; it defines no new executable settings.
Ticketing providers never determine naming, language, branch scope or task format.

## Ticket state

| State | Meaning | Consequence when relevant |
|---|---|---|
| known | Existing ticket, identifier available | Use the verified/user-supplied identifier according to project rules; do not invent or silently substitute another. |
| unknown | Existing ticket, identifier not yet known | Ask/look up only if the identifier affects the requested output or required branch decision. Do not imply the ticket does not exist or draft a duplicate by default. |
| none | Work intentionally has no ticket | Apply the project's allowed no-reference rule. Do not repeatedly request an ID or propose creating a ticket against that decision. |
| pending | Ticket will be created later | Use the allowed no-reference rule while work proceeds; do not ask for a nonexistent ID. A prospective or retrospective draft may help. |
| multiple | Work relates to more than one ticket | Reuse an appropriate grouped branch. For new names use the documented primary/multi-ticket/group rule, not an arbitrarily selected identifier. Ask only if that choice affects naming. |

Do not infer none or pending merely because no ID/MCP server is available. If
state is not established, clarify only when the distinction affects the applicable
rule or requested draft. Remember confirmed none/pending within the task context;
ask again only if the user/context changes. A draft does not change pending to
known. When an ID later arrives, use it where required in future output without
automatically renaming/switching branches or rewriting earlier commits.

## Project-defined no-reference naming

The following are conceptual policies, recorded in prose in the project's
canonical conventions. No new keys are accepted in the deterministic settings
block. Document how none and pending are handled, and whether a temporarily
unknown existing ID may use a no-reference rule.

| Policy | Resolution |
|---|---|
| required | A valid identifier is needed for a new name. For unknown, request the ID if necessary; for none/pending, explain the policy conflict and ask about an exception, approved alternative or deferral. Do not demand an ID that does not exist or invent one. |
| fallback | Insert the exact project-defined placeholder in the documented ticket position. A missing fallback value needs clarification; the placeholder is not a real ticket. |
| omit | Use the documented ticket-free form, removing the whole ticket segment and its associated separators. Do not guess punctuation by arbitrary string replacement. |
| custom | Follow an explicitly documented alternate pattern or decision rule; clarify an absent/ambiguous alternative rather than inventing one. |

Without a project ticket requirement, the skill default `{type}/{description}`
works without a ticket; do not introduce a requirement. A new-name policy does not
by itself invalidate an existing branch's documented broader purpose.

## Branch scope and task grouping

Evaluate existing branch suitability before proposing another branch: consider
its actual purpose, initiative, intended grouping, user decisions and project
multi-task policy. Related tasks may share a broader feature/initiative branch;
unrelated tasks may share a branch when explicitly requested or permitted by
project conventions. A branch originally named for one ticket can expand to
additional work. A differing ticket ID alone is not evidence of unsuitability.

Honor an explicit decision to continue on the current branch; do not repeat
new-branch suggestions after that choice. Report a consequential documented-policy
conflict once and clarify only unresolved authorization/protected-workflow issues.
Never silently override protection or interpret continuing work as permission for
any Git mutation. Do not automatically rename a branch when scope expands or a
ticket is created. If a new branch is genuinely needed, apply the existing naming,
conflict checks and authorization gates in [branch conventions](branch-conventions.md).

Keep atomic commits scoped to actual task changes independently of any ID in the
branch name. Do not copy its ticket into every commit or combine unrelated task
changes to match the branch label. Use separate atomic messages for independent
completed responsibilities on the same branch; exclude unrelated pre-existing
edits. Commit references obey commit-specific project rules, not branch inference.

## Deterministic limits

The existing branch_regex/commit_subject_regex can validate full-name shapes,
including exact fallback literals, optional segments and alternate patterns; see
[examples](examples.md). They cannot determine ticket state/existence, whether an
unknown ID may be omitted, whether a placeholder is authorized, branch suitability,
user intent, task cardinality or when to draft a task. A union regex accepting two
forms does not authorize either form in every state. Those are semantic decisions
for the agent/project workflow. No configuration is sourced or executed.
