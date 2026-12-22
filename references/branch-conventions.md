# Branch conventions

For task-start checks, appropriate existing branches, protected-workflow pauses and optional nonblocking suggestions, read the [proactive workflow](proactive-workflow.md). Suggestions never authorize branch mutations.

Discover the project pattern from applicable instructions, contributor documentation, settings and representative branches. Ticket providers supply context only. A Jira project can use namespaces; an Azure DevOps project can omit tickets. No provider-to-pattern mapping exists.

Patterns are open-ended: `{type}/{ticket}/{description}`, `{namespace}/{type}-{ticket}-{description}`, `{ticket}/{description}`, `feature/{ticket}`, `{type}/{description}`, `users/{namespace}/{ticket}` and other documented forms. Projects define placeholder names, optional segments, separators, literal prefixes, capitalization, allowed types and validation rules. The agent resolves these; the validator accepts a full-name POSIX ERE rather than interpreting a template language. Conditional/optional segments must be documented explicitly, not guessed by dropping separators.

Default only: `{type}/{description}`, using commit types and concise English kebab-case. Preserve ticket capitalization and project-specific punctuation. Never invent identifiers, usernames or namespaces. Git author names/emails are not namespace evidence on their own. Ask for missing required values before producing a purportedly complete name; a labelled template can be shown meanwhile.

Before suggesting a usable name, check Git reference syntax and local/cached remote refs, including exact and file/directory prefix conflicts. Do not fetch without authorization. Recheck immediately before an authorized creation because refs may change. Cached refs cannot prove current server availability. In REVIEW of an existing name, its existence is expected: distinguish the script's creation-availability conflict from a naming-style violation and assess syntax separately. Avoid protected names/patterns defined by the project; protection is an AI/project validation responsibility, not built into the generic script. Existing target branch is a conflict for creation; an explicitly requested switch to it is a separate operation requiring authorization.

Use [validate.sh](../scripts/validate.sh) on demand after resolving configuration. Validation never creates, switches, renames or deletes a branch. If a custom rule cannot be expressed as a POSIX ERE, say so and review it semantically or use existing project tooling. Approval to validate is not approval to create or switch.
