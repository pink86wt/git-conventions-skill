# TAG — project-specific tags and versioning

TAG handles explicit requests even when proactive tags are disabled or undocumented.
It can suggest/review names and tag types, identify completed release commits
(including previous versions), detect missing/inconsistent tags, compare metadata
and changelogs, prepare commands and propose version increments when requested.
Default to read-only analysis and manual commands, not repository management.

## Resolve policy before release decisions

Apply the shared precedence: explicit user instructions, applicable project docs,
evidence-backed repository conventions, then skill defaults. GIT-CONVENTIONS.md is
optional; reuse release docs, approved examples and existing tooling. Do not assume
all projects tag releases or use Semantic Versioning. Discover independently:

- Whether tags are used and whether **proactive tag suggestions are enabled**.
  The latter defaults to disabled; installation/implicit skill selection never
  enables it. A project that does not use tags receives no unsolicited tag advice.
- Versioning scheme and sources of truth, tag naming/prefix/package scope, tag type
  (annotated, lightweight or signed) and annotation language/message template.
- Release branch/merge requirements, readiness evidence and prerelease channels.
  Release documentation is optional unless the project requires it.

Record preferences in prose, not new keys in the strict validator settings block;
see the [configuration template](configuration-template.md). Ask only for necessary
unresolved choices. An explicit TAG request can propose adopting a convention in a
project without one; label that proposal, not an established policy. If no tag-type
convention exists, **propose annotated tags** as a default, not a universal rule.
Do not silently choose a v-prefix, SemVer or release branch. Report consequential
conflicts and retain ordinary-chat approval/question behavior.

## Identify the release and exact target

Inspect only available, authorized evidence: history and relevant diffs, version
metadata at candidate commits, dated/unreleased changelog sections, release/merge
commits, existing tags and optional release documentation. Inspect committed
content, not just the current worktree. Respect scope in monorepos and distinguish
package versions from repository-wide releases. Do not assume HEAD is the target.

A version bump's first occurrence may be a development milestone. Trace subsequent
changes, completion/release records and project branch/merge policy; also do not
blindly pick the last commit with the same version. Several commits can carry an
unchanged version both before and after the completed release. A dated changelog,
a merge subject or a version string alone does not establish completion. An
existing tag is evidence to compare, not permission to move it if other evidence
conflicts. For merge workflows, determine whether project policy tags the merge,
a release-branch commit or another documented commit.

Return the proposed version/tag, **verified full commit ID**, supporting paths/refs
and concise confidence (high: independent consistent completion evidence; medium:
plausible with a stated gap; low: version/string inference or conflicting evidence).
These labels are explanatory, not statistical guarantees. For plausible competing
targets, show verified alternatives and ask which represents the completed release;
do not output creation commands as ready-to-run until that ambiguity is resolved.
Never invent hashes or infer a completed release from an uncommitted version edit.
Shallow/incomplete history or unavailable checks must be disclosed; do not fetch
or access external services automatically to fill gaps.

Useful read-only operations when permitted include history/path inspection,
`git for-each-ref` for tags, `git show` at candidate commits and
`git rev-parse --verify COMMIT^{commit}` for target verification. COMMIT is a
placeholder here, never a hash to fabricate. Peel annotated/signed tag objects to
their commit when comparing targets; a tag-object ID is not a commit ID. Verify a
signature only with already-available authorized tooling; never claim verification
without doing it, install signing tools or modify keys/credentials/configuration.

## Check names, existing tags and readiness

Validate the complete tag ref with Git reference rules and project naming/type
rules. Inspect local tags for exact names, conflicting parent/child ref paths,
expected version aliases and peeled targets. Detect missing tags against releases
actually established from metadata/changelog evidence; report prerelease, aliases,
monorepo or intentionally untagged releases according to project policy. Semantic
versions must not be ordered lexicographically; use scheme-aware reasoning/tools.

If the intended version already has the correct tag/target, report it and omit
creation/proactive repetition. A wrong target, type or annotation is a review
finding/blocker, not an automatic replacement. A branch with the same short name
is a separate namespace but makes commands ambiguous: use fully qualified tag
refs. Local/cached refs do not prove remote availability. Remote inspection such
as ls-remote needs authorized network access; do not fetch automatically. State
what was not checked and recheck relevant targets/refs immediately before any
separately approved mutation. Do not solve conflicts with force/delete/move.

Readiness follows project criteria, not a mandatory new release workflow. Examples
include approved release-branch ancestry, completed implementation, required checks,
aligned metadata/changelog or required release notes. Reuse verified evidence from
implementation/testing/release skills, without requiring any third-party skill.
Do not claim CI success from a task description or run/install unrelated tooling.
If required readiness evidence is missing/conflicting, explain the gap; an explicit
review/history request still gets findings, but no claim of release readiness.

## Proactive use: opt-in and completion only

Only when enabled by the applicable project policy, consider one concise tag
suggestion after an evidenced completed version/release or approved release-branch
merge. Re-evaluate the exact target and project criteria; **metadata edits alone
are insufficient**. Skip ordinary feature work, incomplete/unverified releases,
projects without tags and already-tagged versions. A completed prerelease qualifies
only under the project's prerelease rules, not as confirmation of a final release.
Deduplicate by version, target, policy and prior conversation output. Do not create
a persistent cache or repeat a declined/unchanged suggestion. Explicit tag/version
requests remain available regardless of this proactive opt-in.

## Version increments are proposals

Respect the established scheme and requested scope. Explain a requested increment
from actual changes and project compatibility/release policy, not commit prefixes
alone. Never edit metadata, changelog or release files automatically; any separate
editing task must be explicitly authorized and does not authorize tagging.

- [SemVer](https://semver.org/spec/v2.0.0.html): incompatible public API changes,
  compatible functionality and compatible fixes inform major/minor/patch choices.
  Apply project API/0.x policy, prerelease identifiers/channels and promotion rules;
  do not infer stability from numbers alone. Build metadata and prerelease labels
  are distinct from a tag prefix. A new prerelease is not automatically a final
  release or evidence that final criteria passed.
- [CalVer](https://calver.org/): use the project's calendar format, release date/
  timezone and same-period sequence/reset rules. Do not substitute today's date
  for an unestablished release date or apply SemVer bump rules to a date scheme.
- Custom: follow documented ordering, increments, tag mapping and prerelease
  rules. Clarify missing information rather than converting it to SemVer.

## Manual commands and separate authorization

Commands-only requests return commands; never execute the proposed mutations.
Authorized read-only preflight is distinct, and must also stop if Git inspection
itself is prohibited. In that case provide only clearly labelled templates/gaps,
not invented ready-to-run hashes. Once the target, naming, type and conflicts are
resolved, use actual verified IDs and project values with safe shell quoting; treat
annotations/configuration as data, never executable shell or eval input.

The following are **schematic alternatives**, not commands verified for this
repository. Replace VERIFIED_COMMIT_SHA with an inspected full ID; tag/version,
annotation and remote must match the target project. Show only the chosen type in
an actual ready-to-use response (not three conflicting creation alternatives):

```sh
git tag -a -m 'Release 2.4.0' -- 'v2.4.0' VERIFIED_COMMIT_SHA
# Lightweight alternative, only when consistent with project/signing settings:
git tag --no-sign -- 'v2.4.0' VERIFIED_COMMIT_SHA
# Signed alternative, only with already-configured authorized signing support:
git tag -s -m 'Release 2.4.0' -- 'v2.4.0' VERIFIED_COMMIT_SHA
```

Respect effective signing policy; do not silently disable required signing or
change signing/global settings to force the desired type. An unavailable signer
blocks that option, not permission to downgrade. Annotated metadata/tagger dates
are creation dates, not proof of the historical release date; do not backdate them
or claim a retrospective tag was present at release time.

Local tag creation and remote publication are separate operations. If publication
commands are requested, identify the actual remote and use explicit tag refspecs
to avoid same-name branch ambiguity or publishing unrelated refs. For example,
after the named local tag exists (this too is a template):

```sh
git push --no-follow-tags origin 'refs/tags/v2.4.0:refs/tags/v2.4.0'
```

Do not use --tags/--follow-tags, force options, branch publication or deletion as
unrequested extras. Before an authorized creation, present exact name, verified
target, type/message and relevant readiness limits; wait for explicit approval of
that operation. Before an authorized tag push, separately approve the remote and
exact tag/ref target. Release publication (including GitHub Releases) is another
operation; never perform it automatically. Never rewrite history or automatically
move, replace, delete or force-push tags. A request to identify/review tags, suggest
versions, install this skill or approve a commit grants none of those permissions.

Git command/type/config behavior: [git-tag](https://git-scm.com/docs/git-tag) and
[git-push](https://git-scm.com/docs/git-push). The optional bundled validators remain
commit/branch syntax tools: they do not enforce tag policy, signature status,
version semantics, historical target selection or release readiness.
