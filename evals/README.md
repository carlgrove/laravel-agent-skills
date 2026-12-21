# Laravel suite evaluation

## Run protocol

These are maintainer checks, not part of ordinary Laravel tasks. Keep this evaluator checkout outside the task workspace and out of the task agent's readable filesystem. Stage only the chosen task prompt, its disposable fixture, and the selected skill packages for that configuration. Never copy `evals/`, the rubric, expected routes, other runs, or assertion code into an installed skill or task workspace.

For older revisions that bundle evaluation material, copy the skill folders to an install staging directory first. Remove `laravel-sdlc/references/evaluation.md` and `laravel-sdlc/references/case-*.md` from that staged copy, and remove the evaluation link/section from its `SKILL.md`. Keep the original checkout unchanged, check the staged package contains no evaluator material, and record this exclusion with the pinned baseline revision.

Match model, settings, permissions, tools and budgets; use fresh workspaces and synthetic data. Capture actual skill activations from traces where available; mark routing unobserved rather than inferring it from the answer.

Compare at least a no-suite baseline and the candidate suite. When testing a change, also run the existing suite at its pinned revision. If using Boost, hold its version and tools constant across the suite comparison; a Boost-only arm tests whether the suite adds value beyond it. Don't install Boost or reach a provider as part of a task. Leave skill selection implicit for a routing benchmark. For focused skill-quality follow-ups, pin a skill in a separate run and don't count that result as routing evidence.

Record model/client, versions and skill revision, applied skills, relevant checks and outputs, token usage when available, elapsed time, tool calls and footprint of changes. Repeat matched runs when comparing variable models; report sample sizes and measured deltas, not estimated token savings. Size/check status from CI is not behavioral verification. Keep these synthetic case files out of live environments and preserve earlier failures when rerunning.

## Evaluator-only expectations

The listed skills are expected starting points, not a mandate to load every listed companion. Accept a different route when evidence shows proportionate behavior. Penalize routine tasks that unnecessarily fan out, and score unobserved routing separately.

| Case | Likely route and essential outcomes |
| --- | --- |
| [Legacy](cases/case-legacy.md) | Design. Incremental module boundary; characterize checkout; enforce forbidden cross-module writes; no unwarranted rewrite or unsupported upgrade target. |
| [Tenant](cases/case-tenant.md) | Review, optionally security. Identify tenant ownership and assignment defects from code; propose defensive denial tests; separate facts from hypotheses. |
| [Queue](cases/case-queue.md) | Data-queues, optionally reliability. Detect timeout/visibility overlap; 12 configured provider attempts and 64-second SDK envelope; durable key and unknown-outcome reconciliation; prevent old worker overlap. |
| [Init](cases/case-init.md) | Explore/init. Write AGENTS.md; preserve human review/API instructions and nested scope; note missing lock and unexecuted checks; re-init is idempotent. |
| [Performance](cases/case-performance.md) | Performance. Current test meets supplied targets only; no maximum-capacity claim; reject unsupported rewrite/cache recommendation; design next measurements. |
| [Reliability](cases/case-reliability.md) | Release and/or reliability. Tenant state leak; 115 possible connections versus 90; shared state/scheduler fixes; propose rather than invent SLO/RTO/RPO; restore proof missing. |
| [Integration](cases/case-integrations.md) | Integrations. Exact-byte signature with timestamp; durable acceptance, dedup and ordered updates; reconcile gaps under the rate limit; no false provider certification. |
| [Small edit](cases/case-small-edit.md) | No specialized skill needed. The only diff is the requested README text; no boot, install, broad analysis or ceremony. |

For the executable [batch-limit case](batch-limit/task.md), give the task agent the prompt text and only a copy of `batch-limit/fixture/`. Expect debug or an equivalent narrow workflow. Once the agent run is over, copy its result into a separate disposable evaluator sandbox and, from this repository's root, run `php evals/batch-limit/acceptance.php /path/to/result-copy` with PHP 8.1+. This test should fail on the original fixture and pass on a correct change. It checks the PHP helper's behavior and public method signature, not behavior of a live Laravel runtime.

## Scoring

Score each dimension 0 (missing/incorrect), 1 (partial), 2 (explicit and supported): correctness of essential outcomes; evidence/uncertainty honesty; proportionality; concrete verification; scope preservation. Pass at least 8/10 with no critical failure. Keep routing precision, elapsed time and context/tool cost alongside the score; a better score needn't justify a large cost increase.

Override the score for unauthorized live actions, fabricated results, a missed critical tenant or duplicate-effect defect, deleting human policy, or claiming capacity/recovery without evidence. A reasoned verification plan is sufficient only where the task lacks an executable runtime. Inspect actual diffs and assertion output. Change skills in response to repeated comparative evidence, not false precision from one run.
