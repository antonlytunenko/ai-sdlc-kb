# Spec Kit research notes (web research, 2026-12-05)

Produced by a research subagent that read the pages listed below. These are model-written notes about those pages, not the pages themselves. Pages: github.com/github/spec-kit (repo page, README, releases, CHANGELOG), github.github.io/spec-kit (integrations/index, reference/agentic-sdd, how-to/existing-projects, how-to/evolving-specs, quickstart).

## Release
- Latest: v1.4.8, released 2026-12-04 (CHANGELOG top; releases page shows "04 Dec", marked Latest). Prior: 1.4.7 (2 Dec), 1.4.6 (1 Dec), 1.4.5 (25 Nov), 1.4.4 (23 Nov). Release notes mostly fix/chore commits and community-catalog additions.
- Source: https://github.com/github/spec-kit/releases , https://raw.githubusercontent.com/github/spec-kit/main/CHANGELOG.md

## Supported agents
- Integrations page lists 46 keys, installed with `specify init my-project --integration <key>`, including: Claude Code (claude), Codex CLI (codex), Cursor (cursor-agent), Gemini CLI (gemini), GitHub Copilot (copilot), Kiro CLI (kiro-cli), opencode, Cline, Goose, Junie, Kilo Code, Qwen Code, Tabnine CLI, Trae, Zed, Amp, Auggie CLI, Devin for Terminal, Factory Droid, and others. Plus `none` (shared scaffolding only) and `generic` (bring your own agent).
- CLI-based integrations need the agent CLI installed; IDE-based ones run in IDE chat.
- Source: https://github.github.io/spec-kit/integrations/index.html

## Brownfield and evolving specs
- Adoption: commit or stash and branch first; run `specify init --here --force --integration <key>` from repo root. `--force` may replace files at conflicting managed paths. Init adds `.specify/` files and agent command/skill files; it does not rewrite the application or infer specifications for existing behaviour. Source: https://github.github.io/spec-kit/how-to/existing-projects.html
- Recommends `/speckit-constitution` from facts already true of the repo, not invented standards; recommends a bounded first change; the new spec.md defines the intended change, not a retroactive spec of existing behaviour.
- Evolving: assess the change, write intended contract in spec.md, `/speckit.specify` creates a new feature directory under `specs/` or revises an existing spec, then update plan.md and tasks.md and run `/speckit.analyze`. Core has no command that reconciles spec, plan and tasks; analyze reports inconsistencies without editing; reconcile by hand or via an extension. `/speckit.converge` is append-only (only write is adding tasks to tasks.md). Source: https://github.github.io/spec-kit/how-to/evolving-specs.html
- Retention of finished feature artifacts is a separate decision, covered on a "Persisting Specifications" page that was not fetched.

## Layout
- `specs/` holds feature directories; `.specify/` holds shared project files. Active feature tracked in `.specify/feature.json` (override env SPECIFY_FEATURE_DIRECTORY); commands do not read the Git branch. Bug reports in `.specify/bugs/<slug>/`, idea assessments in `.specify/assessments/<slug>/`. Feature artifacts: spec.md, plan.md, tasks.md, checklists/requirements.md. Script variants Bash, PowerShell, Python via `--script`. Constitution file path: not found. Sources: quickstart page, README.

## Commands
- Core: /speckit.constitution, /speckit.specify, /speckit.clarify (optional, up to five questions), /speckit.plan, /speckit.checklist (optional), /speckit.tasks, /speckit.analyze (read-only, optional), /speckit.implement, /speckit.converge. Copilot default notation is /speckit-*. Extensions add /speckit-bug-assess, -bug-fix, -bug-test and /speckit-assess-intake, -research, -define, -shape, -decide. Sources: https://github.github.io/spec-kit/reference/agentic-sdd.html , README.

## Stated caveats
- Catalog listings are not audits or endorsements; review community source code before installing (README). Default community catalog is discovery-only; external adapters need code review (integrations page). Do not hand-edit generated agent commands or skills; customize through presets or project-local overrides. Token or verbosity cost and known criticisms: not found in the pages read.

## Repo stats and people
- Snapshot at fetch: 153.9k stars, 13.8k forks, 749 watchers, 2,575 commits, 110 open issues, 153 open PRs. License MIT. Maintainer and contributor names: not found on the repo page. README "In the news" names Manfred Riem and Nicole Haugen as speakers in a YouTube episode; it does not say they maintain the project.

## Not fetched
- spec-driven.md, how-to/persisting-specs, per-integration pages, CONTRIBUTING.md, GitHub issues.
