# Create durable repository instructions

1. Resolve the repository root and inspect ancestor/root/nested AGENTS.md files, tracked guidance such as CONTRIBUTING.md and existing agent instruction files. Include hidden CI/configuration directories in targeted inspection. Respect scope; do not copy nested rules into the root as universal policy. Do not overwrite symlinks or generated guidance: identify the maintained source first.
2. Complete repository discovery before drafting. Inspect actual commands in Composer/package scripts, Makefiles, runtime wrappers and CI, and trace a representative flow. Record command working directories, required services and whether commands were executed or only discovered. If execution is unavailable, generate useful guidance from static evidence with explicit limitations.
3. Create a concise root AGENTS.md or merge into the existing file. Preserve human-authored instructions, unrelated sections and local edits; update contradicted factual statements only with current evidence. Surface unresolved conflicting policies rather than silently choosing a new one. Re-running init must update existing sections without duplicating them.
4. Include the sections below only where relevant. Write instructions an agent can act on, with exact repository-relative paths and commands supported by inspected files. Keep the root guide roughly 100–200 lines where practical; link existing maintained documentation for detail. Do not create a generic Laravel handbook or duplicate an audit backlog.

| Section | Required content |
| --- | --- |
| Purpose and scope | What the application does, repo/package boundaries and where more-specific instructions apply |
| Stack and runtime | PHP/Laravel constraints and resolved versions where available; supported execution wrapper; sources such as composer.json/lock and CI |
| Repository map | Actual code/test/config/migration locations, business entry points and representative modules |
| Setup and commands | Repository-defined setup/build commands with working directory, prerequisites and side effects; never execute setup just to document it |
| Verification | Exact focused/full test, formatting and analysis commands that exist; safe service isolation requirements; mark discovered-but-unexecuted commands explicitly |
| Change conventions | Evidenced placement/naming patterns, request validation, policies/tenant scope, business orchestration, serialization and appropriate test locations |
| Data and side effects | Actual transaction/queue/integration conventions, relevant migration constraints, generated files and operational hazards |
| Completion checklist | Required repository gates, contract/docs changes, final diff inspection and reporting checks not run |
| Open questions | Short actionable gaps where policy, command or behavior could not be established |

5. Distinguish binding repository policy from observed patterns. Do not promote an isolated example or known defect into a rule. Do not invent required tools, coverage targets, branching policy, approval gates or architectural layers. Include only project-relevant safety constraints; never embed credentials, real personal data, machine-specific paths or this session's transient status.
6. Use stable source paths next to factual guidance so future agents can re-check it. Avoid fragile line-number citations and volatile dependency inventories. Tell future agents to re-read lock/config files when versions or commands matter. Make the guide usable without these personal Laravel skills installed; companion skill names may be optional pointers, never prerequisites.
7. Create nested AGENTS.md only when a real subproject has materially different commands/conventions and that scope is part of the request. Keep root rules applicable to the whole repo; avoid redundant per-directory files.
8. Validate referenced files and script names exist, commands use the correct wrapper/working directory, and stated conventions match inspected code. Inspect the documentation diff for lost policies, duplicated sections, secrets and unsupported claims. Do not run the application test suite solely for a documentation edit; report which commands were actually verified and which remain unexecuted.

## Init completion gate
Leave the actual AGENTS.md edit in the target repository. Report created/updated paths, guidance captured, evidence checked and unresolved gaps. If an existing guide already satisfies the request, avoid gratuitous edits and explain that result. Keep improvement recommendations in the response or requested assessment artifact rather than turning them into existing repository policy. Never report a proposed guide as a created file.
