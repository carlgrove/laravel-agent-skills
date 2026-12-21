# Laravel Agent Skills

Focused workflows for agents working on PHP Laravel applications: implementation, review, testing, data and queues, integrations, performance and operations. Use them alongside your project's existing conventions and version-specific docs, not as a replacement for either.

## Get started

Clone this repository somewhere outside your Laravel project. From your **Laravel project's root**, copy the complete skill directories you want to use, including any references and assets:

```sh
skills_checkout=/absolute/path/to/laravel-agent-skills
mkdir -p .agents/skills
for skill in laravel-debug laravel-implement laravel-review; do
    if [ -e ".agents/skills/$skill" ] || [ -L ".agents/skills/$skill" ]; then
        printf 'Skipping existing %s\n' "$skill"
    else
        cp -R "$skills_checkout/$skill" .agents/skills/
    fi
done
```

This project-scoped location is supported by [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) and compatible [GitHub Copilot surfaces](https://docs.github.com/en/copilot/concepts/customizations/agent-skills#finding-and-storing-skills). For another Agent Skills client, use its supported directory. Check the client's skill list after setup; reopen the session if discovery is stale. To upgrade, diff the checked-out versions against any local edits before replacing the old copies. Avoid installing multiple copies of the same name in different scopes.

Install only what you need. The starter set above covers feature edits, fixes and diff reviews. Add `laravel-data-queues` for significant migrations/async workflows, `laravel-integrations` for provider boundaries, or other skills as useful. Every skill runs independently of its peers. You do not need Python, an installer, a Laravel package, or access to this checkout after copying a skill.

## Use the smallest workflow that fits

Try an ordinary request first, or explicitly select the relevant skill in your client. In Codex:

- `$laravel-debug` “Find why invoices stay pending and fix it. Verify the regression without real emails.”
- `$laravel-review` “Review this PR for behavior regressions. Don't change files.”
- `$laravel-implement` “Add a status filter to the existing invoice list and verify it.”
- `$laravel-sdlc` “Design and implement invoice imports across upload, async processing and rollout preparation.”

The [routing guide](laravel-sdlc/references/routing.md) covers all 17 skills and overlaps. Each entrypoint contains a short safety baseline; details for heavyweight work live in references that load only when needed. Don't load the coordinator for every fix or add a separate test workflow just to run a focused regression.

### With Laravel Boost

Boost is optional. Let it supply version-matched framework/package documentation and package-specific skills (for example Livewire or Pest); use this suite for task workflows and engineering trade-offs. Prefer the installed runtime's official docs when Boost isn't available.

If your project already uses [Boost custom skills](https://laravel.com/docs/13.x/boost#custom-skills), put the selected complete directories under its `.ai/skills/` source and publish them with the project's supported Boost update flow instead of maintaining a second direct installation. Check the instructions for the installed Boost version. A skill never implies permission to install dependencies, connect to a live app or run production commands.

## Maintain the suite

From this repository's root, run the same offline checks used by CI (Python 3.10+, standard library only):

```sh
python3 scripts/skills.py check
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts
python3 scripts/skills.py stats
```

Edit [the shared contract](maintenance/shared-contract.md) once, then run `python3 scripts/skills.py sync` and commit the rendered changes. Use `python3 scripts/skills.py stats --base <local-git-ref>` to compare entrypoint sizes. The reported sizes are file words, not model tokens. The validator checks this repo's frontmatter convention, generated block drift, package-relative resources and word budgets. The local link check covers inline Markdown links and reference definitions, including titles; use angle brackets or percent encoding for destinations with spaces or parentheses.

Use the [maintainer-only evaluation protocol](evals/README.md) to compare actual routing and outcomes in isolated model runs. Copy only skill directories to task-agent installs; keep `evals/` in the evaluator checkout. A green static check does not mean the workflows have passed behavioral evaluation.
