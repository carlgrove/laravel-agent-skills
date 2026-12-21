# Route by deliverable

Start with the requested output, not every technology in the prompt. Use the most specific installed skill for that output, and keep routine tests and safety checks in that workflow. Load a companion only when there is a concrete decision, guarantee or additional deliverable that it owns. Resolve companions by skill name; continue with scoped reasoning if they're not installed. Use this table to resolve ambiguity, not to prescribe a complete lifecycle.

| Requested output | Primary skill | Boundary |
| --- | --- | --- |
| Explain a repository or trace a flow | `laravel-explore` | Read-only unless the user asks to initialize or update agent instructions |
| Define what a feature should do | `laravel-specify` | Acceptance criteria, not architecture or code |
| Decide how to structure a change | `laravel-design` | Boundaries and choices, not implementation |
| Build a feature or UI change | `laravel-implement` | Use existing conventions and focused tests |
| Change storage or job execution guarantees | `laravel-data-queues` | Migrations, races, retry mechanics, cache/replica consistency |
| Write or improve tests | `laravel-test` | Ordinary verification isn't a separate test project |
| Find/fix a defect | `laravel-debug` | For incident containment, start with operate |
| Review a diff | `laravel-review` | Findings only unless asked to fix |
| Assess security or harden a trust boundary | `laravel-security` | Ordinary auth checks are part of normal implementation/review |
| Prioritize improvements across a codebase | `laravel-improve` | Diagnose a specific bottleneck with performance |
| Execute an upgrade or legacy refactor | `laravel-modernize` | A broad read-only assessment is improve |
| Prove or improve performance | `laravel-performance` | Requires a representative baseline for claims |
| Design recovery and failure behavior | `laravel-reliability` | Job mechanics alone are data-queues |
| Design or change an external contract | `laravel-integrations` | Provider/consumer semantics, not local queue storage |
| Prepare rollout/CI or deploy | `laravel-release` | Live changes require explicit authorization |
| Contain incidents or prepare operations | `laravel-operate` | Permanent defect fix is a separate debug deliverable |
| Own several substantive stages | `laravel-sdlc` | Progress stage by stage without loading the entire catalog |

Examples:

- “Find why a webhook sometimes creates duplicate orders.” Start with debug. Consider integrations if the provider's idempotency/replay rules are material; consult data-queues only if persistence mechanics need examining.
- “Review the release PR for correctness.” Start with review. Mention rollout risk if evidenced; don't run a release workflow or deploy.
- “Rename a label in an existing Blade template.” No suite-wide workflow. Do the scoped edit and proportionate verification; use implement if Laravel-specific adaptation is needed.
- “Users are seeing orders stuck in production.” Start with operate, using read-only diagnosis within scope. A permanent correction is a distinct debug task.
