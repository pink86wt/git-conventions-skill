# Validation

## v1.2.0 optional TAG/versioning conventions — 2026-12-22

### Automated checks executed

- `env -u GCV_TEST_SOURCE PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_*.py' -v`: **25 passed, 1 skipped**, out of 26 discovered tests. This includes the existing 21-test validator suite and five documented task-pattern tests. The copied-repository/ref-creation fixture was intentionally not enabled because branch/ref creation is prohibited in this session. Native read-only Git ref checks did run; no fixture refs were created.
- Both YAML documents parsed successfully with the installed Ruby YAML parser. Checks passed for allowed frontmatter, skill name, version 1.2.0, all nine mode rows, UI string constraints and unchanged implicit activation policy. Proactive tags are a separate semantic opt-in, not enabled by that policy.
- The official skill-creator validator was attempted but cannot import PyYAML in this environment. No dependency was installed; Ruby schema checks do not claim an official-validator pass.
- Local documentation-link checks and syntax-only checks of the TAG reference's shell command templates passed. These checks do not execute creation/push commands or validate a real release target.
- Runtime validator/hook bytes and file modes, the task-pattern tests and MIT license match their pre-change hashes. The original validator test file changes only its packaging assertion from version 1.1.0 to 1.2.0. No new parser keys, runtime scripts, hooks or mandatory dependencies were introduced.

### Static instruction walkthroughs executed

The primary author walked **24 release scenarios** through the instructions; see [tag scenarios](../tests/tag-scenarios.md). Coverage includes no/disabled/enabled tagging conventions, SemVer/CalVer/custom policy, prereleases, completed versus incomplete releases, historical and ambiguous same-version commits, conflicts, commands-only responses, signed-tag availability, explicit refspecs, separate operation approval and collaboration with other skills. Commit labels in the scenarios are abstract evidence, not hashes represented as verified. These are desk reviews, not observed live-agent responses or formal safety proofs.

### Not executed / limitations

No branch creation, staging, commit, tag creation/deletion/replacement, push, history rewrite, GitHub operation, actual signing or hook/dependency installation occurred. No fresh Codex, Claude Code or OpenCode session verified TAG selection, release inference or mutation gates. Historical target identification and tag creation/publication were not exercised on live release fixtures because repository management is manual in this session. Optional remote ref checks were not run. The automated suite used local macOS AWK/Git; Linux/mawk/GNU awk/Windows and live signing backends remain unverified in this pass. Deterministic bundled validators still cover commit/branch syntax, not TAG semantics, release readiness or signatures. The new 1.2.0 changelog entry is marked Unreleased; the metadata update is not a release/tagging assertion.

## v1.1.0 consolidated task context and TASK mode — 2026-12-22

### Automated checks executed without Git operations

- Existing suite under a session-only no-Git runner: **16 passed, 5 skipped** out of 21. An inert executable guard never forwards Git requests; tests using normal no-repository fallback see that guarded environment. The persistent existing test file and all its assertions are unchanged. This is restricted unit coverage, not a full Git integration rerun.
- Skipped: default branch names; project-pattern/missing-value branch checks; native Git ref rules; the combined open-stdin test (it includes a valid branch check); copied-repository/ref-conflict fixtures. Running them requires Git operations prohibited in this session. Earlier results below are historical.
- New `python3 tests/test_task_patterns.py`: **5 tests passed**, checking 19 valid/invalid names from the actual public examples for fallback, omission, ticket-free, custom and required shapes. The unchanged validator's commit-regex mode with an explicit config exercises the common full-match engine and eagerly compiles branch_regex without invoking Git. A guard asserts no Git request occurred. These are syntax checks, not native ref/conflict checks or semantic state tests.
- Both YAML documents parsed with the installed Ruby YAML parser. Frontmatter, version 1.1.0, all eight modes, UI metadata and implicit invocation checks passed. The official skill-creator validator was attempted but cannot import PyYAML in this environment; no dependencies were installed and no official-validator pass is claimed.
- Local documentation-link checks passed. Runtime validator/hook bytes and file modes, the original regression file and MIT license match their pre-change hashes. No instruction-file integration, external ticket action or runtime configuration key was added.

### Static walkthroughs executed

The primary author reviewed **30 scenarios** in [task scenarios](../tests/task-scenarios.md): flexible multi-task branches and user grouping choices; all five ticket states and four no-reference policies; deferred creation and later IDs; independent atomic commits; prospective/retrospective drafting, investigations, independent languages and optional criteria; absent integrations, duplicate suppression and separate external authorization. These are written instruction walkthroughs, not observed live-agent outputs or proofs of future compliance. Earlier proactive scenarios remain applicable alongside them.

### Remaining limitations

No Git or GitHub operations, MCP requests, hook/dependency installation or ticket mutations were performed. No fresh Codex, Claude Code or OpenCode session was used to verify activation, TASK drafting, policy decisions or external authorization boundaries. Native Git syntax/ref/conflict behavior and the full unchanged regression suite remain unexecuted in this pass. New pattern checks ran only on local macOS AWK, not mawk/GNU awk/Windows. Semantic prose settings, multilingual quality and no-reference eligibility are agent/project-review responsibilities; existing deterministic regex acceptance proves shape only. Version remains 1.1.0 and zero mandatory runtime dependencies are preserved.

## Earlier v1.1.0 proactive-only validation — 2026-12-22

### Automated checks executed

- Existing regression suite: `env -u GCV_TEST_SOURCE python3 tests/test_validation.py` on macOS system AWK. All 21 tests were discovered: **20 passed, 1 skipped**. Existing data-only, regex/error normalization, open-stdin, timeout cleanup, commit/branch-pattern and local-link checks remain intact. The only test-code change is the packaging version assertion from 1.0.0 to 1.1.0.
- The optional copied-repository test was deliberately skipped because it creates fixture refs. This update forbids branch creation and repository management, including such fixture setup. Earlier v1.0.0 coverage below is historical, not a new execution of that test.
- Both YAML documents parsed successfully with the installed Ruby YAML parser. Checks passed for supported frontmatter fields, name, description constraints, version 1.1.0, all seven existing modes, UI metadata and preserved `allow_implicit_invocation: true`.
- The official skill-creator quick validator was attempted but could not start because this Python environment lacks PyYAML. No dependency was installed; the Ruby schema checks above are separate checks, not a claim that the official command passed. The independent official-validator results below concern v1.0.0.
- Runtime validator/hook bytes and file modes, and the MIT license, match their pre-change hashes. No runtime configuration key, CLI option, hook or dependency was added. No AGENTS.md or CLAUDE.md was created or modified. Read-only Git inspection was used; no initialization, staging, branch/ref mutation, commit, tag, merge, push or GitHub operation was performed.

### Static instruction walkthroughs executed

The primary author walked **21 fictional scenarios** through the written lifecycle and mode rules; see [inputs and results](../tests/proactive-scenarios.md). This covers all 17 requested lifecycle cases plus duplicate integration, file-specific approvals, optional nonblocking branch decisions and naming conflicts. Outcomes retain project precedence and task scope, defer required decisions, exclude unrelated work and keep suggestions from authorizing mutations. Existing explicit SUGGEST remains staged-first. These are desk reviews of instructions, not observed agent behavior or executable proofs of authorization enforcement.

### Live behavior and platform coverage not executed

No fresh Codex, Claude Code or OpenCode sessions were used for automatic discovery, proactive workflow execution, collaboration with other skills, deduplication or project-instruction integration. No live MCP lookup or actual hook installation/commit was performed. Consequently automatic selection and absence of unauthorized mutations in future agent sessions remain live acceptance checks; project-level instructions improve reliability but cannot guarantee invocation. Linux/mawk, GNU awk and Windows/Git Bash were not rerun here. The runtime scripts and prior compatibility fixes are unchanged.

## v1.0.0 regression history

### Scope

Maintainer tests use Python standard library only; deployed skill scripts use POSIX sh/awk and Git. No dependencies or hooks were installed. No repository was initialized, no commits made, no branches switched, and no push/publication performed. Test refs were created only within disposable copies of existing local Git metadata.

After the stdin lifecycle correction, executed on macOS with `/usr/bin/awk` version 20200816 and Git: all 21 unittest tests passed, with multiple table-driven cases per test. Automated suite: `python3 tests/test_validation.py`. Optional copied-repository coverage: `GCV_TEST_SOURCE=/path/to/existing/repo python3 tests/test_validation.py`. Test sources with linked metadata/config includes are deliberately refused. Run from the skill root. The copied source must be small, trusted and stable while testing; content and file-mode snapshots verify it is unchanged.

Covered: default/custom commit syntax, breaking-change subjects/footer acceptance, recommended/enforced/disabled length, generated merge/revert/fixup/squash/amend policies, default branches, six different project patterns and a custom capitalization/prefix pattern, optional tickets, missing ticket/namespace shape, invalid Git refs, malformed/unknown/duplicate settings, CRLF settings, literal non-execution of shell-looking content, redacted failure output, wrapper exit propagation, shell syntax, metadata shape, local documentation links, exact/prefix local/cached-remote conflicts and unchanged copied repository content/modes. Regex checks establish field shape, not whether supplied identity/ticket values are correct.

The first run exposed a platform awk regex portability issue in remote-ref stripping; the corrected expression and explicit error propagation were tested again. The skill-creator quick_validate.py command was attempted but could not start because its Python environment lacks PyYAML. No dependency was installed. Instead, the installed Ruby standard-library YAML parser successfully parsed both YAML documents and checked supported frontmatter keys, name/description constraints, version and UI fields. The official OpenAI metadata generator was run in a temporary directory, and its output matched the bundled interface exactly, with the discovery policy preserved. External links were consulted for installation documentation; local link tests do not check future GitHub availability.

### Regex portability investigation and regression results

Independent validation reported by the user passed the official skill validator, but Linux testing found 11 passing tests, one failure and one skip. The unescaped shell-looking pattern reached a native regex compiler that panicked with exit 100. That result is prior external evidence, not a Linux rerun of this fix.

The corrected tests cover 29 malformed/unsupported patterns across all four regex settings, including the original shell-looking construct, invalid ranges, groups, brackets, repetitions, escapes and extensions. Invalid settings are checked even in inactive modes and generated-message exceptions. The original case now requires exit 2 because its anchor placement is explicitly outside the portable grammar, and still asserts that no marker file was created. Separate valid escaped patterns match literal command substitutions, backticks and shell separators without executing them, and ordinary nonmatches still require exit 1. This preserves the data-only test instead of weakening it.

Additional executed regressions exercise ordinary custom patterns, POSIX classes, explicit anchors, intervals, optional segments, capitalization and literal punctuation. Synthetic executable shims simulate native exits 1, 2, 10, 20, 100 and 139: each must become public exit 2 without the raw engine diagnostic. A successful process without a result record is also an error. The copied-repository fixture tests normalization of a failure in the separate ref-conflict AWK process. Shims test wrapper behavior; they are not genuine mawk/gawk executions.

This investigation also reproduced macOS AWK differences with wrapped explicit anchors and reversed ranges. Full matching now uses match position/length; portable syntax checking rejects reversed ranges before compilation. Numeric subject-length comparison is explicit, avoiding string comparison for short subjects.

| Implementation | Evidence in this update | Remaining coverage |
|---|---|---|
| macOS/BSD-family `/usr/bin/awk`, version 20200816 | Full 21-test suite passed, including open-stdin, timeout cleanup and copied-repository state checks | Other BSD/macOS releases |
| mawk | Manual reviewed; supplied Linux panic and later 1.3.4 20250131 hang informed regressions. No local mawk executable available | Execute full corrected suite on installed mawk versions, especially pre-interval builds |
| GNU awk | Manual reviewed; no local gawk executable available | Execute full corrected suite on GNU awk/Linux |

AWK runtime exit behavior is not a reliable public validation protocol: the [GNU awk manual page](https://www.man7.org/linux/man-pages/man1/gawk.1.html) documents different error statuses. The [mawk manual](https://invisible-island.net/mawk/manpage/mawk.html) describes regex syntax and traditional-mode interval differences. No particular Linux distribution, AWK build or panic cause beyond the observed input/result is claimed as reproduced here. The wrapper captures every nonzero native status and reports exit 2; the literal syntax scan rejects known nonportable expressions before compilation.

To reproduce against already-installed implementations (no downloads or dependency installation):

```sh
GCV_TEST_AWK=/usr/bin/awk GCV_TEST_SOURCE=/path/to/existing/repo python3 tests/test_validation.py
GCV_TEST_AWK=mawk GCV_TEST_SOURCE=/path/to/existing/repo python3 tests/test_validation.py
GCV_TEST_AWK=gawk GCV_TEST_SOURCE=/path/to/existing/repo python3 tests/test_validation.py
```

A requested executable that is unavailable fails the test setup explicitly. Without GCV_TEST_SOURCE, only the copied-repository test is skipped. Interval tests probe the selected engine independently: supported engines must match correctly; unsupported engines must give an explicit capability error, never a false convention violation. Other valid-pattern cases have fixed pass/fail expectations.

### Open-stdin hang: root cause and correction

A second independent Linux run reported that test_configuration_errors_and_data_only hung under mawk 1.3.4 20250131. The exact affected case is its final successful conventional commit, not the earlier malformed regex cases:

- Configuration bytes: `b"```git-conventions\r\nscope=optional\r\n```\r\n"`.
- Message: `fix: add support`.
- Process stdin: open, with no EOF (for example an interactive terminal or pipe).

Before the fix, this input was reproduced locally with an open stdin pipe: an invalid message returned exit 1 immediately, but the valid message remained blocked for the one-second observation window. Closing stdin released the original process immediately with exit 0. This narrows the cause to input handling rather than a regex-engine loop and reproduces it on macOS as well as the supplied Linux report.

The conventional-success path fell through the end of BEGIN. Because the program has an END rule for its result record, AWK then entered automatic input processing and waited for EOF. Branch, regex-format, generated-message and error paths already exited explicitly, explaining why only some requests hung. This is normal AWK input lifecycle behavior, not evidence of a mawk-only parser defect.

The correction explicitly exits the conventional-success path and redirects the main AWK process stdin from /dev/null as a second safeguard. Message/config arguments must be readable regular files (symlinks to regular files still work). Explicit and auto-discovered FIFOs, devices, directories and dangling config symlinks are rejected with exit 2 rather than read as streams or silently ignored. The secondary conflict checker still receives its deliberate finite ref-list pipe.

All explicit loops were reviewed. The regex scanner outer index always advances, including escape/bracket/interval branches. Its bracket index advances by at least one, or exits on malformed input; class/interval offsets must be positive before use. The settings loop reads a regular file, and the settings-key iteration does not change that array. No backwards or stationary scanner path was found. The escape index increment is now a separate statement, avoiding an unnecessary expression side effect.

The test harness now uses a shared Python-standard-library subprocess helper with five-second operation timeouts, closed stdin by default, and process-group cleanup for shell/AWK descendants on timeout. The helper is itself tested using a deliberately blocked shell and child. No GNU timeout utility, additional runtime package or runtime watchdog was introduced. A dedicated regression deliberately holds stdin open and covers the exact CRLF case plus valid custom/branch and invalid/unsupported cases; it must finish without waiting for EOF. FIFO/directory fixtures also have bounded checks. Existing regex, data-only, custom-pattern and public exit-code assertions remain in place.

A simpler implementation was considered. Replacing AWK with Python would add a mandatory runtime dependency; delegating pieces to more shell/grep processes would not address the identified input-lifecycle bug. A second regex engine or new grammar was unnecessary. The existing supported subset and all seven skill modes are preserved with a targeted input-lifecycle correction and bounded tests.

The corrected 21-test suite was executed only on the local macOS AWK. The reported mawk version has not been rerun locally, and GNU awk execution remains unverified. The fix is backed by the local before/after open-stdin reproduction, not by a claim of a completed Linux matrix. Native regex compilation/matching resource limits remain platform-dependent; the five-second timeout is a maintainer test guarantee, not a general production resource sandbox.

### Limits and outstanding live tests

The primary author reviewed workflow boundaries against [behavioral scenarios](../tests/scenarios.md); this is a design/desk review, not an independent live agent execution. Ambiguity resolution and semantic intent cannot be proven by deterministic unit tests.

Outstanding: installation/discovery and all seven modes in fresh Codex, Claude Code and OpenCode sessions; full behavioral scenarios in those live agents; optional real MCP context retrieval; hook installation/coexistence/removal in representative projects and hook managers; Linux, Windows/Git Bash and non-system awk variants. Neither scripts nor docs imply these were run. No commit was executed merely to test hooks; the wrapper was run directly as a script in a temporary directory.

Script limits: first-line subject validation only; byte-based length in C locale; no automatic documentation discovery beyond repository-root GIT-CONVENTIONS.md; no semantic body/footer, protected-branch, imperative, ticket ownership or secret validation. Generated-message allowances are syntactic and can be imitated. Regexes express many project formats but not arbitrary semantic rules; unsupported constructs and explicit repetition bounds above 255 are rejected as documented in the [portable regex contract](configuration-template.md). Native regex compilation/matching resource limits remain platform-dependent. Conflicts use local/cached refs and can race with later operations. Read-only tests cover scripts and fixtures, not future model actions.
