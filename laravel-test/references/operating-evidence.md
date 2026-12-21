# Verify operating guarantees

1. Map accepted workload, failure and consistency scenarios from the design to tests/measurements. Cover module dependency rules, provider contract compatibility, cache races and process-state isolation when affected. A unit/feature suite alone is not proof of capacity or resilience.
2. For concurrency use controlled barriers/interleavings or multiple isolated processes to expose the race; do not rely on arbitrary sleeps. Assert the invariant and forbidden duplicate side effects, not merely that all workers finished.
3. For architecture checks include an intentionally violating disposable fixture to prove the rule catches forbidden dependencies. For long-lived workers send different tenant/user contexts sequentially through the same process and assert no retained state; use a bounded soak for growth risks.
4. Route load methodology to laravel-performance and fault experiments to laravel-reliability. Preserve seed/data/configuration and raw result locations. Record expected versus observed failure and recovery behavior; do not pass a gate by excluding failed requests or changing the target after the run.
5. Distinguish fast deterministic CI gates from scheduled/controlled environment tests. Set thresholds from approved targets and reliable baselines; mark missing environments as unverified evidence rather than silently dropping the scenario.
