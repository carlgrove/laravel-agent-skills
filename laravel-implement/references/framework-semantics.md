# Laravel semantics to verify when a change touches them

Use the app's locked framework/package versions and runtime config. These checks apply only when the affected path relies on the named behavior.

| Affected path | Check and prove |
| --- | --- |
| Bulk writes or deletes | Eloquent mass updates/deletes don't dispatch per-model lifecycle events. Don't assume observers, audit records or notifications will run. Deliberately preserve required side effects, and test the method the application actually invokes. |
| Global scopes, tenant lookups and soft deletes | Inspect scopes on both the query and related models. A raw table query doesn't inherit model scopes; `withTrashed()` opts into deleted rows, not broader access. Scope every ownership-sensitive lookup, enforce policy independently and test different-tenant and deleted-row behavior separately. |
| Config caches and long-running workers | Read `env()` in config files and `config()` in app code. Verify deployed config-cache generation uses the target environment, and check how workers reload configuration or code. A new web request is not proof an existing worker picked up the change. |
| Scheduled work across replicas | Distinguish overlap of successive runs from one scheduler firing per cluster. Verify which of `withoutOverlapping()` and `onOneServer()` the existing app uses, matching lock store, keys and expiry. Treat operation idempotency and stale-lock recovery separately; a scheduler lock doesn't guarantee exactly-once completion. |
| Queued Eloquent models | Check whether the job serializes model identifiers and reloads at execution. Don't assume serialized relations preserve query constraints or that later reads see the dispatch-time state. Reapply needed scope/relation constraints; choose an ID or deliberately versioned payload and define handling of changed, deleted and cross-tenant records. |
