# Optional validators and commit-msg hook

The skill needs no hooks. Scripts use only POSIX sh/awk and Git; no Node.js, Python, Husky or Commitlint runtime is required. Git for Windows users need its POSIX shell environment. Use existing project validation first. Configuration is strictly parsed data; never source it.

## On-demand usage

From the target repository root (message/config paths must be readable regular files; symlinks to regular files are supported):

```sh
sh /absolute/path/to/git-conventions/scripts/validate.sh commit /path/to/message.txt
sh /absolute/path/to/git-conventions/scripts/validate.sh branch feat/add-map-filter
# Optional explicit config path, including a project-approved file elsewhere:
sh /absolute/path/to/git-conventions/scripts/validate.sh branch CO-417/add-map-filter /path/to/conventions.md
```

Exit 0 means the supported checks passed (possibly with warnings/exceptions); 1 means a convention/ref/conflict violation; 2 means usage/configuration/tool error, including invalid/unsupported regexes and any nonzero native AWK failure. An explicit successful-process result record separates ordinary nonmatches from runtime errors; native AWK exit codes never pass through directly. A config file containing prose only needs semantic review or an approved settings block; it does not silently select defaults. See the [settings contract](configuration-template.md). The script never updates files, refs, index, config, tickets or network state. The main AWK process never reads inherited stdin; inputs such as FIFOs or directories are rejected with exit 2. Cached remote refs can be stale. Missing repository metadata prevents conflict checking and is reported.

Deterministic checks: configured subject syntax, allowed types and scope shape in conventional mode, description pattern, no final period/whitespace in conventional mode, optional subject length enforcement, branch regex, Git ref syntax and exact/prefix conflicts against local/cached remote refs. A nonempty scope is not necessarily meaningful. Language, imperative mood, actual change intent, ticket existence/ownership, optional-field conditions, protected branch policy, body/footer correctness and secret detection require agent/project review. This is not a security scanner or a CI guarantee. Arbitrary branch templates are handled by the agent, not a script template engine.

Generated-message policy recognizes standard subjects beginning `Merge `, `Revert "..."`, `fixup! `, `squash! ` or `amend! `. Default `allow` reports an exception and bypasses subject checks, including length. This is a syntactic exception, not proof Git generated it. `validate` removes one autosquash prefix then applies normal subject validation; merge/revert subjects must match the configured format to pass. `reject` rejects these forms. Localized/nonstandard generated messages need project-specific regex review. No automatic history rewriting occurs.

## Manual installation after approval

Inspect existing mechanisms before choosing installation: `git config --show-origin --get core.hooksPath` and `git rev-parse --git-path hooks`. Do not change global or local hooksPath to activate this package. If hooksPath is configured or a hook manager is present, follow that mechanism and propose integration for approval instead. Worktrees can share hooks: check the effective location and intended scope.

For a project with ordinary hooks and no existing commit-msg or validate.sh, the following commands copy both files with shell noclobber protection. Run them yourself only after reviewing and approving installation. Replace the source path, run from the project root and stop on any error. They must not be used to replace an existing hook or helper:

```sh
(
  set -eu
  source_dir=/absolute/path/to/git-conventions/scripts
  if git config --get core.hooksPath >/dev/null 2>&1; then
    echo 'Existing hooksPath: integrate with the existing mechanism instead' >&2
    exit 1
  fi
  hooks_dir=$(git rev-parse --git-path hooks)
  for name in commit-msg validate.sh; do
    if [ -e "$hooks_dir/$name" ] || [ -L "$hooks_dir/$name" ]; then
      echo 'Existing hook/helper: review coexistence instead' >&2
      exit 1
    fi
  done
  mkdir -p "$hooks_dir"
  set -C
  cat "$source_dir/validate.sh" > "$hooks_dir/validate.sh"
  cat "$source_dir/commit-msg" > "$hooks_dir/commit-msg"
  chmod +x "$hooks_dir/commit-msg" "$hooks_dir/validate.sh"
)
```

This wrapper automatically loads repository-root GIT-CONVENTIONS.md when present. Resolve any other canonical rules into approved settings before activation. Test with disposable message files and inspect diagnostics; do not make a commit just to test installation. Installation failure can leave one copied file: inspect before retrying.

## Coexistence and removal

Never overwrite an existing hook or use bypass flags to avoid its checks. An approved existing hook can explicitly call `sh /absolute/path/to/git-conventions/scripts/validate.sh commit "$1"` and propagate a nonzero result, preserving its own behavior and message modifications. Review invocation order: this validator should see the final message. Hook managers may use different working directories, so use an explicit config path if needed. No hook chaining file is modified by this skill automatically.

To remove a standalone installation, locate its effective hooks directory again. Compare both installed files with the originals (for example `cmp`) and confirm they belong solely to this installation before manually deleting commit-msg and validate.sh. Preserve any user modifications and shared helpers. For coexistence, remove only the approved added invocation from the original mechanism. No Git configuration needs changing. Merely deleting the skill directory does not remove copied hooks.
