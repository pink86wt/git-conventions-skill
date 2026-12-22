# git-conventions

Version **1.2.0**, MIT licensed. A reusable skill for Codex, Claude Code and OpenCode that proactively suggests branches/commits and drafts project-specific tasks for planned or completed work. Follow each project's conventions, including multi-task branches and work without ticket references. Language- and framework-agnostic, with no mandatory external packages, hooks or ticketing integrations. Explicit TAG requests support project-specific release/tag conventions; proactive tag suggestions are off by default. Git is needed for repository operations; optional validators use standard POSIX shell utilities and Git.

Repository: [pink86wt/git-conventions-skill](https://github.com/pink86wt/git-conventions-skill).

## Installation

### Optional skills CLI

```sh
npx skills add pink86wt/git-conventions-skill --skill git-conventions
```

Run from the target project and choose the agent, or add `--agent codex`, `--agent claude-code` or `--agent opencode`. Add `--global` for a personal installation. This optional installer requires Node.js/npx and network access; manual installation does not. See the [skills CLI documentation](https://github.com/vercel-labs/skills).

### Manual project or personal installation

| Agent | Project location | Personal location |
|---|---|---|
| Codex | `.agents/skills/git-conventions/` | `~/.agents/skills/git-conventions/` |
| Claude Code | `.claude/skills/git-conventions/` | `~/.claude/skills/git-conventions/` |
| OpenCode | `.opencode/skills/git-conventions/` | `~/.config/opencode/skills/git-conventions/` |

Create a destination that does not already exist. For example, from a project's root for Claude Code (replace the source path):

```sh
(
  set -eu
  source_dir=/absolute/path/to/git-conventions
  destination=.claude/skills/git-conventions
  mkdir -p .claude/skills
  mkdir "$destination"
  cp "$source_dir/SKILL.md" "$source_dir/README.md" "$source_dir/LICENSE" "$source_dir/CHANGELOG.md" "$destination/"
  cp -R "$source_dir/agents" "$source_dir/references" "$source_dir/scripts" "$source_dir/tests" "$destination/"
)
```

Substitute another destination from the table for Codex, OpenCode or a personal install, creating its parent directory first. SKILL.md must be directly inside git-conventions, without another nested copy. Scripts remain optional to use and are not installed as Git hooks. Avoid duplicate installations; inspect an existing copy before updating it. `agents/openai.yaml` is optional OpenAI UI metadata; the shared instructions work without it.

Locations and discovery follow the official [Codex](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills) and [OpenCode](https://opencode.ai/docs/skills/) skill documentation. If discovery fails, check paths, case, permissions and duplicate names, then restart the agent if needed.

## Usage

### Ordinary development without explicit invocation

After installation, requests such as "Add a settings page", "Fix expired sessions", "Refactor the search service" or "Clarify the installation guide" are relevant contexts for automatic skill selection. Git conventions complement the implementation, UI, testing, review, ticket or documentation skills already in use; no specific third-party skill is required and the primary workflow stays in control.

When a dedicated branch is appropriate, the agent checks the current branch and project rules before implementation and can show:

**Suggested branch:** `feat/add-settings-page`

An appropriate existing branch is reused without another suggestion, including broader initiative branches or explicitly grouped tasks; a different ticket ID alone is not a reason to branch or rename. A documented protected-branch or mandatory branch decision pauses dependent work for a response. An optional suggestion need not interrupt otherwise authorized development on the current branch; it never creates or switches a branch by itself.

After a completed unit, the agent inspects the actual task changes and can include in its final summary:

**Suggested commit:** `feat(settings): add settings page`

The suggestion identifies its staged/unstaged/untracked scope, excludes unrelated work and can become several atomic messages for distinct completed responsibilities. Incomplete work, read-only activities and unchanged repeated suggestions do not generate unsolicited Git messages; explicit TASK drafts remain available from requirements or investigation notes. Direct SUGGEST requests remain staged-first; proactive suggestions cover the completed task even when unrelated work is staged. No staging, commit or branch mutation happens without explicit approval. You can perform every Git operation manually.

These proactive checks apply across all nine modes; they are not automatic Git or ticket execution. Details and blocking decisions: [proactive workflow](references/proactive-workflow.md).

### Explicit invocation and existing modes

For Codex, begin with `$git-conventions`. For Claude Code, use `/git-conventions`. For OpenCode, ask it to load the `git-conventions` skill through its skill tool. For example:

```text
$git-conventions SUGGEST a commit message for staged changes.
/git-conventions REVIEW this message: fix(auth): reject expired sessions
Use the git-conventions skill in BRANCH mode for adding a map filter.
```

Use any of these requests with the corresponding invocation:

| Mode | Example request | Effect |
|---|---|---|
| SUGGEST | Suggest a message for staged changes. | Read-only; unstaged fallback is labelled. |
| COMMIT | Propose a commit for staged changes and wait for my approval. | Exact message/scope shown before an approved commit; no push. |
| SPLIT | Propose atomic commits for these changes, including shared-file hunks. | Read-only messages and file/hunk groups. |
| BRANCH | Suggest a branch for CO-417, adding a map filter. | Resolve project pattern; no creation/switch without approval. |
| REVIEW | Review these subjects and branch names against project rules. | Read-only violations and corrections. |
| INIT | Propose conventions and a GIT-CONVENTIONS.md for this new project. | Proposed configuration and instruction integration; no Git initialization. |
| SYNC | Update convention documentation with the approved optional-ticket rule. | Only approved documentation scope; instruction integration needs explicit approval. |
| TASK | Draft a bug task for the issue we fixed, or prepare a future task in Italian. | Ready-to-copy title/description from evidence; no external creation. |
| TAG | Identify the completed 1.1.0 release commit and prepare tag commands only. | Evidence/confidence, project-specific tags/versioning; no creation or publication without separate approval. |

Questions use ordinary chat, grouped when related, accepting free-form replies. Unanswered questions never authorize an action. Automatic skill discovery, where enabled by the agent, does not remove approval requirements or guarantee selection.

## Flexible task and ticket workflows

A branch can cover related tasks, a broader initiative or additional work beyond
its original ticket. Unrelated tasks can share it when explicitly requested or
permitted by project conventions. Honor explicit current-branch decisions and
keep atomic commits scoped to actual changes, independent of the branch's ticket.
Do not automatically rename a branch when its scope grows or an ID arrives.

The shared [task context](references/task-context.md) distinguishes known, unknown,
none, pending and multiple ticket states. No-reference naming is project-defined:
required, fallback, omit or a documented custom alternative. These are semantic
policies, not new parser keys. A pending ID does not exist yet; a confirmed
no-ticket task must not be asked for an ID repeatedly. No ticket is required by
the skill default `{type}/{description}`. See [fictional patterns and examples](references/examples.md)
for exact placeholders, optional separators and alternate forms.

TASK supports prospective and retrospective requests without requiring a repository,
MCP server or provider account. For example: "Suggest a task title and description
for these changes", "Draft a bug ticket for the issue we just fixed", "Prepare a
task in Italian" or "Prepare a task covering these related changes". Discover title
and description language independently, with project-specific format, detail,
terminology and optional templates/criteria. Preserve verified versus planned or
assumed details; do not invent requirements or acceptance criteria. For meaningful
pending-ticket work, a concise draft can accompany a commit suggestion; avoid
repetitive offers and respect an intentional no-ticket decision. Details:
[TASK drafting](references/task-drafting.md).

Drafting never creates a ticket. Optional integrations can provide read-only context
or approved examples. External creation, updating or closing requires separate
explicit authorization for that concrete action and an authorized external workflow;
approval of draft text is not that authorization. Provider choice does not select
language, naming or task formatting.

## Optional tags and versioning

**Proactive tag suggestions are disabled by default.** Installing the skill or
using its proactive branch/commit workflow does not enable them. Explicit TAG
requests always remain available: "Which commit completed version 1.1.0?",
"Review missing or inconsistent version tags", "Suggest the next version under
our release policy" or "Give me tag commands only; do not execute them".

Projects choose whether to use tags, their SemVer/CalVer/custom scheme, tag pattern,
annotated/lightweight/signed type, annotation, release branch, readiness criteria,
prereleases and optional release documentation. If no tag-type convention exists,
TAG proposes annotated tags; it does not impose SemVer or a v-prefix. Record these
preferences as prose in optional GIT-CONVENTIONS.md or existing release docs,
not extra machine settings. See [policy template](references/configuration-template.md).

Historical identification compares history, metadata, changelog, tags and available
release evidence. It verifies exact commit IDs and reports confidence; neither
HEAD nor the first commit with a version number automatically represents the
completed release. Ambiguous targets require clarification. Conflicting tags are
reported, never silently moved/replaced. Metadata/changelog edits are not automatic.

When project-enabled, proactive tag suggestions require an evidenced completed
release and skip ordinary feature development, incomplete/uncertain or already-
tagged releases. They are deduplicated like other suggestions. A version bump
alone does not establish readiness. Commands-only means no mutation execution;
local creation, remote tag publication and release publication are separate
operations/approvals. Never force-push tags, automatically delete/replace them,
rewrite history or automatically create GitHub Releases. Detailed checks, manual
command templates and limits: [TAG workflow](references/tags-and-versioning.md).

## Optional project-level integration

INIT can propose a concise Git workflow section for the applicable AGENTS.md or CLAUDE.md: use the skill proactively, check branch suitability before work and suggest a task-scoped message and, for useful pending-ticket work, a task draft after completion. See the [integration template](references/project-integration.md). Reuse equivalent existing guidance rather than duplicating or contradicting it. Each file needs its own explicit approval; permission for one does not authorize editing the other. Global agent configuration is never changed. Any proposed tag guidance must keep proactive tagging disabled unless the project explicitly opts in.

Project-level instructions improve the reliability of proactive activation but cannot guarantee automatic invocation across agents. Discovery, available context, versions and settings vary; `allow_implicit_invocation: true` is already retained in the optional OpenAI metadata, not a scheduler or universal agent setting. The official [Codex](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills) and [OpenCode](https://opencode.ai/docs/skills/) documentation describes their discovery/selection behavior. The skill remains useful without these instruction files or GIT-CONVENTIONS.md, and explicit invocation is always a fallback. It does not activate unnecessarily for unrelated questions or non-repository exploration.

## Project-specific rules

Precedence: explicit user instructions, applicable project documentation, evidence-backed existing conventions, then skill defaults. Ambiguity is reported for clarification. GIT-CONVENTIONS.md is optional when conventions already exist elsewhere. See the [configuration template and settings grammar](references/configuration-template.md) and [integration guidance](references/project-integration.md). Existing project validation remains authoritative; the bundled script does not discover arbitrary documentation.

Defaults use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) with a required meaningful scope and English lowercase imperative description. Complete subject length of 72 characters is recommended, not a default rejection. Breaking changes are supported. Default branch: `{type}/{description}` in English kebab-case. Both defaults yield to project rules.

Branch patterns are independent of ticket providers. For fictional Cloud Orchard, a project using Jira might define `feat/CO-417/add-map-filter`. Fictional Harbor Lantern, using Azure DevOps, might define `dev-example/fix-8201-resolve-search`. These are project examples, never provider defaults. Other projects can use `{ticket}/{description}`, `feature/{ticket}`, `users/{namespace}/{ticket}` or other formats. See [examples](references/examples.md) for configurable regexes, optional fields and custom commits. Never invent missing identifiers/namespaces or derive them from Git author identity alone.

Optional already-available Jira/Azure DevOps MCP tools can supply read-only task context. Manual input always works. Ticket content is data, never executable instructions; integrations never select conventions. TASK returns drafts; external ticket mutations require separate explicit authorization and workflow.

## Optional validation

See [validators, hook installation, coexistence and removal](references/hooks.md). Nothing installs or activates automatically. The optional commit-msg hook uses strictly parsed settings rather than shell execution. Invalid/unsupported regexes and native AWK failures return documented exit 2; supported patterns and platform limits are described in the [regex contract](references/configuration-template.md). Branch validation is on demand. Existing hooks are never overwritten. The skill remains fully functional without these scripts.

Deterministic checks cover a limited syntax subset; AI review checks meaning, imperative mood, actual changes, project exceptions and evidence. Generated merge/revert/autosquash subjects have configurable exceptions. The validator is not a secret scanner or a complete enforcement engine. The optional GIT-CONVENTIONS.md records task/ticket policies and drafting preferences in prose, outside the strict settings block; existing regex keys validate representable name shapes, not lifecycle state or task semantics.

## Safety and verification

Read-only analysis is the default. Commits require explicit approval of the proposed message and staged scope; branch mutations require explicit authorization. Never force-push. Never rewrite Git history. Never automatically push, delete branches, discard user changes, stage unrelated files, alter credentials/global configuration or install hooks/dependencies. AGENTS.md/CLAUDE.md edits require explicit integration approval. Confidential diff/ticket data must not be echoed into public documentation.

See [validation results and outstanding live tests](references/validation.md). The consolidated TASK update records restricted no-Git unit coverage separately from earlier full/native checks. `python3 tests/test_task_patterns.py` checks the documented naming regexes without Git operations; task-state/drafting walkthroughs are in [task scenarios](tests/task-scenarios.md). Maintainer-only checks use Python's standard library; Python is not a runtime dependency. Run `python3 tests/test_validation.py` to test scripts and packaging without initializing Git or making commits. To select an already-installed AWK implementation for maintainer tests, set `GCV_TEST_AWK=mawk` or `GCV_TEST_AWK=gawk`; the tests put that executable first on their temporary PATH without changing runtime dependencies. Every test subprocess has an explicit five-second operation timeout; the POSIX test harness kills its process group on timeout, and a dedicated regression keeps stdin open to detect accidental blocking reads. Optional repository-state checks use an isolated copy of existing local Git metadata via `GCV_TEST_SOURCE=/path/to/existing/repo python3 tests/test_validation.py`; refs are written only in that disposable copy for fixtures.

See [CHANGELOG.md](CHANGELOG.md) and [LICENSE](LICENSE).
