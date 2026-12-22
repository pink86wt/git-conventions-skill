# Shared task context and TASK mode — static walkthroughs

The primary author walked these fictional inputs through the shared
[task context](../references/task-context.md), [drafting](../references/task-drafting.md)
and proactive/mode instructions. Results below are static instruction reasoning,
not observed live agent outputs, external ticket actions or automated AI tests.
No Git/GitHub operations or MCP calls are needed for these walkthroughs.

| # | Input / decision | Static walkthrough result |
|---|---|---|
| 1 | Related task MF-124 on a branch originally named for MF-123 | Assess broader purpose and reuse when appropriate; ticket mismatch alone does not trigger a new branch. |
| 2 | User explicitly groups unrelated UI and documentation work on the current initiative branch | Honor the choice; suggest independent atomic messages for actual changes, no rename/creation. |
| 3 | Project permits multiple unrelated tasks on initiative branches | Apply that project policy without imposing one-task/one-branch. |
| 4 | Grouping request conflicts with a protected workflow and authorization remains unresolved | Report the consequential blocker once and clarify; do not silently override protection or repeatedly object to a resolved naming decision. |
| 5 | Branch scope expands after creation | Keep the current name unless an explicit rename is separately authorized. |
| 6 | Known MF-123, Maple Forge fallback policy | Use `feat/MF-123/add-service`; do not replace a known real ID with its fallback. |
| 7 | Confirmed none, Maple Forge's exact fallback is NO-REF | Use `feat/NO-REF/add-service`, never treat NO-REF as a real ticket; do not keep asking for an ID. |
| 8 | Pending ticket, same fallback policy, work may begin first | Use the permitted fallback and proceed within authorization; do not request the nonexistent ID. Consider a useful draft on completion. |
| 9 | None/pending under Amber Harbor omit policy | Use `dev-example/fix-search`, removing the whole optional ticket/hyphen segment, not leaving doubled separators. |
| 10 | Ticket-free default with no project ticket requirement | `feat/add-dark-mode` is sufficient; do not invent a ticket requirement or placeholder. |
| 11 | Unknown existing ID under required policy | Ask for/look up the existing ID only if needed for the name; do not imply no ticket exists or draft a duplicate by default. |
| 12 | Ticket state not supplied; naming and requested output do not depend on it | No unnecessary classification question. Missing connector/ID alone does not establish none/pending. |
| 13 | None/pending under required policy | Explain that a required ID is unavailable; ask about a permitted exception, alternative or deferral, rather than demanding/inventing an ID. |
| 14 | Fallback policy exists but fallback literal is undocumented | Ask for the project value; do not silently choose NO-REF because another example used it. |
| 15 | Multiple tickets on an appropriate initiative branch | Reuse the branch. If a new name actually needs a primary/group rule and none is documented, clarify instead of arbitrarily selecting the first ID. |
| 16 | A real ID arrives after pending work | Update future output context; do not rename a fallback branch, rewrite commits or treat an earlier draft as an external ticket. |
| 17 | Prospective TASK: “Add a dark-mode toggle”; no repository or integration | Return a concise title/description of planned work; do not invent persistence, acceptance criteria or test results. |
| 18 | Retrospective TASK for an expired-session fix observed in the conversation; Git inspection forbidden | Draft from that evidence and disclose no Git diff was checked. Verified edits are distinct from unverified tests or planned follow-ups. |
| 19 | Bug investigation has symptoms and an unverified caching hypothesis | Label the hypothesis; do not invent a confirmed root cause, repro steps, impact or severity to fill a bug template. |
| 20 | Project title language English, description Italian | Produce independent fields, e.g. `Reject expired sessions` / `Completato: rifiutare le sessioni scadute.` Git commit defaults remain English. |
| 21 | Explicit “Prepare a task in Italian” with no narrower preference | Both fields in Italian; language follows the request, not the ticketing provider. |
| 22 | Optional acceptance criteria absent; template has a missing mandatory factual field | Omit optional criteria. Label unknown mandatory facts or ask only if they block a useful draft; never manufacture established requirements. |
| 23 | Completed related changes need one retrospective task but multiple atomic commits | Group the requested task draft while keeping independent commits scoped to actual changes. |
| 24 | No Jira/Azure DevOps/GitHub Issues MCP server; user supplies requirements | TASK remains fully usable. If an integration exists, only approved examples/context inform conventions; provider alone determines nothing. |
| 25 | Pending state, meaningful completed unit, no prior draft or decline | Offer compact title/description alongside the scoped commit when useful; neither suggestion authorizes external/Git mutation. |
| 26 | Confirmed none and user has not requested a ticket | Do not pressure ticket creation or repeat offers. An explicit later TASK request still works. |
| 27 | Same task/diff/context, draft already shown or declined | Suppress repeated draft/ID/branch prompts until relevant context changes or the user requests them. |
| 28 | User approves draft wording only | Return text; no create/update/close. A concrete external action needs separate explicit authorization and its external workflow. |
| 29 | Union regex accepts known and fallback shapes | Syntax acceptance is not permission to use fallback for unknown IDs or to group tasks; the agent must apply prose policy. |
| 30 | Existing branch contains a different ticket ID; current task needs an atomic fix commit | Derive the message from actual task changes and commit-specific rules, not from the branch's ticket. |

All eight modes remain separately available. TASK's prospective/read-only drafting
does not weaken SUGGEST's staged-first scope, COMMIT's exact-proposal approval,
branch authorization or instruction-file approval. These findings do not prove
future model compliance. Fresh Codex, Claude Code and OpenCode sessions, proactive
activation and actual external workflow boundaries remain live acceptance tests.
