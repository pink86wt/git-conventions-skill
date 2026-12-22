# v1.2.0 TAG and release-policy static walkthroughs

The primary author walked these fictional inputs through SKILL.md and
[tags and versioning](../references/tags-and-versioning.md). Results are static
instruction reasoning, not live agent outputs or created tags/releases. Commit
labels A/B/C below denote scenario evidence, not invented Git hashes to use in
commands. Actual TAG responses must verify full IDs from available evidence.

| # | Scenario / input | Static walkthrough result |
|---|---|---|
| 1 | No project tag conventions; ordinary feature task | Proactive tags default off. No tag/versioning scheme, prefix or release workflow is imposed. |
| 2 | Project explicitly disables proactive tags; user explicitly requests tag commands | TAG remains available. Resolve naming/target/readiness, propose annotated type only if unspecified, and return commands without executing them. |
| 3 | Project enables proactive tags; release completion and required checks independently evidenced; version not tagged | One concise project-compliant suggestion with verified target/evidence/confidence. No local or remote mutation. |
| 4 | Completed SemVer project release adds compatible public functionality; user requests next version from 2.3.1 | Propose 2.4.0 with compatibility/change evidence and project policy; no automatic metadata edits or tagging. Incompatible/fix-only cases instead follow the applicable major/patch policy. |
| 5 | Project uses custom tag mapping `packages/atlas/release-2026.12.2` and signed tags | Respect naming, package scope and signing requirements; do not impose `v` or an unsigned/annotated-only alternative. |
| 6 | Completed project-approved 2.4.0-rc.2 prerelease, final criteria not met | Treat it as a prerelease only. An opt-in suggestion can name that candidate, not an asserted final 2.4.0 release. |
| 7 | Historical version first appears in A; completion documented in C; later unrelated D still has the same metadata | Compare history/changelog/release records and select C when evidence establishes it. Neither first occurrence A nor latest same-version D is automatic. Report exact verified ID and confidence. |
| 8 | B and C both plausibly represent completion; merge/release policy unclear | Present both verified alternatives and missing evidence, request clarification and withhold purportedly ready-to-run creation commands. |
| 9 | Desired local tag exists on a different commit or with the wrong project-required type | Report inconsistency/blocker. Never add force/delete/replacement commands as an automatic repair. |
| 10 | Version bumped but work incomplete or changelog still marks the release Unreleased | No proactive tag suggestion. Explicit review can explain the readiness gap without claiming completion. |
| 11 | User asks for manual commands only; target/name/type verified and no local conflict | Return only necessary safely quoted local creation commands and, if requested, a separately labelled tag-publication command. Execute neither. |
| 12 | Implementation/testing/release skills already have completion evidence | Reuse that evidence and respect the primary workflow. Do not install tools, modify release files or take over release management. |
| 13 | Correct tag already represents the intended completed release | Report existing coverage for explicit review and suppress duplicate proactive/creation suggestions. |
| 14 | A branch has the same short name as the requested tag | Treat namespaces separately; use full tag refs in publication commands instead of an ambiguous short ref or unnecessary rename. |
| 15 | An existing tag ref conflicts with the proposed name's parent/child path | Report ref conflict before proposing creation; no tag deletion or workaround via forced replacement. |
| 16 | Project requires signed tags; signer unavailable | Explain blocker; no dependency/key/global-config changes or silent downgrade. Do not claim a signature was verified if it was not. |
| 17 | Custom non-SemVer version increments requested | Follow documented scheme/order and actual changes; clarify missing custom rules rather than translating to major/minor/patch. |
| 18 | CalVer format/timezone or same-period sequence ambiguous | Resolve the project's calendar rule; do not invent a release date from today's date. |
| 19 | Existing annotated tag object ID differs from its peeled commit ID | Compare the peeled commit with the release target. Do not mistake a tag-object ID for a conflicting release commit. |
| 20 | Local tags inspected, remote inspection not authorized/available | State local evidence limits. Never imply remote absence, fetch/push automatically or publish unrelated refs. |
| 21 | User approves local creation but not tag push or GitHub Release | Treat all three as separate operations. In this implementation session none is executed; a future approved action stays within its exact scope. |
| 22 | Tag policy added to optional prose documentation; skill installed/implicitly loaded | Proactive suggestions remain disabled until explicitly enabled. No new machine-parser keys or mandatory hooks/tools appear. |
| 23 | Same eligible version/target/policy already suggested or declined | Suppress repeats until relevant evidence changes or the user requests it. No persistent state or hidden Git edits. |
| 24 | Git inspection prohibited or history too shallow to verify a historical target | Explain unavailable evidence; offer labelled templates/gaps only, never fabricated IDs or a confident HEAD assumption. |

Coverage is intentionally split: automated regressions check existing runtime
behavior and packaging; these walkthroughs assess release instructions. Fresh
Codex, Claude Code and OpenCode sessions, signed/unsigned tag creation, remote
publication and actual release-platform interactions remain unexecuted live tests.
Those future tests need separate authorization; this update creates no refs.
