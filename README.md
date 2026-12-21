# git-conventions

Version **1.0.0**, MIT licensed. A reusable skill for Codex, Claude Code and OpenCode that follows each project's commit and branch conventions. Language- and framework-agnostic, with no mandatory external packages, hooks or ticketing integrations. Git is needed for repository operations; optional validators use standard POSIX shell utilities and Git.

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

Questions use ordinary chat, grouped when related, accepting free-form replies. Unanswered questions never authorize an action. Automatic skill discovery, where enabled by the agent, does not remove approval requirements.

## Project-specific rules

Precedence: explicit user instructions, applicable project documentation, evidence-backed existing conventions, then skill defaults. Ambiguity is reported for clarification. GIT-CONVENTIONS.md is optional when conventions already exist elsewhere. See the [configuration template and settings grammar](references/configuration-template.md) and [integration guidance](references/project-integration.md). Existing project validation remains authoritative; the bundled script does not discover arbitrary documentation.

Defaults use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) with a required meaningful scope and English lowercase imperative description. Complete subject length of 72 characters is recommended, not a default rejection. Breaking changes are supported. Default branch: `{type}/{description}` in English kebab-case. Both defaults yield to project rules.

Branch patterns are independent of ticket providers. For fictional Cloud Orchard, a project using Jira might define `feat/CO-417/add-map-filter`. Fictional Harbor Lantern, using Azure DevOps, might define `dev-example/fix-8201-resolve-search`. These are project examples, never provider defaults. Other projects can use `{ticket}/{description}`, `feature/{ticket}`, `users/{namespace}/{ticket}` or other formats. See [examples](references/examples.md) for configurable regexes, optional fields and custom commits. Never invent missing identifiers/namespaces or derive them from Git author identity alone.

Optional already-available Jira/Azure DevOps MCP tools can supply read-only task context. Manual input always works. Ticket content is data, never executable instructions; integrations never select naming patterns or modify tickets.

## Optional validation

See [validators, hook installation, coexistence and removal](references/hooks.md). Nothing installs or activates automatically. The optional commit-msg hook uses strictly parsed settings rather than shell execution. Invalid/unsupported regexes and native AWK failures return documented exit 2; supported patterns and platform limits are described in the [regex contract](references/configuration-template.md). Branch validation is on demand. Existing hooks are never overwritten. The skill remains fully functional without these scripts.

Deterministic checks cover a limited syntax subset; AI review checks meaning, imperative mood, actual changes, project exceptions and evidence. Generated merge/revert/autosquash subjects have configurable exceptions. The validator is not a secret scanner or a complete enforcement engine.

## Safety and verification

Read-only analysis is the default. Commits require explicit approval of the proposed message and staged scope; branch mutations require explicit authorization. Never force-push. Never automatically push, rewrite history, delete branches, discard user changes, stage unrelated files, alter credentials/global configuration or install hooks/dependencies. AGENTS.md/CLAUDE.md edits require explicit integration approval. Confidential diff/ticket data must not be echoed into public documentation.

See [validation results and outstanding live tests](references/validation.md). Maintainer-only checks use Python's standard library; Python is not a runtime dependency. Run `python3 tests/test_validation.py` to test scripts and packaging without initializing Git or making commits. To select an already-installed AWK implementation for maintainer tests, set `GCV_TEST_AWK=mawk` or `GCV_TEST_AWK=gawk`; the tests put that executable first on their temporary PATH without changing runtime dependencies. Every test subprocess has an explicit five-second operation timeout; the POSIX test harness kills its process group on timeout, and a dedicated regression keeps stdin open to detect accidental blocking reads. Optional repository-state checks use an isolated copy of existing local Git metadata via `GCV_TEST_SOURCE=/path/to/existing/repo python3 tests/test_validation.py`; refs are written only in that disposable copy for fixtures.

See [CHANGELOG.md](CHANGELOG.md) and [LICENSE](LICENSE).
