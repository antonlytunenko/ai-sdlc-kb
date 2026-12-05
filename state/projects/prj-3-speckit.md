---
id: PRJ-3
type: project
name: Spec Kit
kind: framework
research_status: researched
repo: github/spec-kit
license: MIT
owner: [ORG-3]
authors: []
implements: [PAT-2, PAT-3, PAT-4]
sources: [S6, S7, S11, S13, S15]
---

# PRJ-3. Spec Kit

- Repo: github/spec-kit; open-source toolkit giving AI coding agents structured processes, templates and documented outcomes; license MIT. [S6]
- Latest release v1.4.8 (2026-12-04); recent releases are mostly fix and chore commits and community-catalog additions. [S15]
- Processes: Spec-Driven Development (core), bug fixing (bundled extension), idea assessment (bundled extension). [S6]
- Install and use: `uv tool install specify-cli`, `specify init`; requires Python 3.11+ and uv; commands run as slash skills such as `/speckit-specify`. [S6]
- Supported agents: the integrations page lists 46 keys (for example Claude Code, Codex CLI, Cursor, Gemini CLI, GitHub Copilot, Kiro CLI, opencode), plus `none` and `generic` (bring your own agent), installed with `specify init --integration <key>`. [S15] The README itself lists none. [S6]
- Core commands: constitution, specify, clarify (optional), plan, checklist (optional), tasks, analyze (optional, read-only), implement, converge. [S15] The bug and assessment extensions add their own commands. [S15]
- Layout: feature directories under `specs/`, shared project files under `.specify/`, active feature tracked in `.specify/feature.json` (commands do not read the Git branch), bug reports in `.specify/bugs/<slug>/`, assessments in `.specify/assessments/<slug>/`; feature artifacts are spec.md, plan.md, tasks.md and checklists. The constitution's file path was not found. [S15]
- Brownfield: adopt with `specify init --here --force --integration <key>` after branching; init does not rewrite the application or infer specs for existing behaviour; the docs advise a bounded first change and a constitution built from facts already true of the repo. [S15] `--force` may replace files at conflicting managed paths. [S15]
- Evolving specs: new spec.md defines the intended change; core has no command that reconciles spec, plan and tasks (analyze reports only, converge only appends tasks), so reconciliation is manual or via an extension. [S15] How finished feature artifacts are retained is documented on a page that was not read. [S15]
- Extensibility: integrations, extensions, hooks, presets, project-local overrides, workflows, bundles, catalogs (including private and self-hosted). [S6]
- Generated agent commands and skills should not be hand-edited; customize through presets or project-local overrides. [S15]
- Microsoft's blog (Oct 2026) describes the enterprise customization layers and a two-tier catalog model. [S7]
- Repo snapshot on 2026-12-05: about 153.9k stars, 13.8k forks, 2,575 commits, 110 open issues, 153 open PRs. [S15]
- The README does not name maintainers, and none were found on the repo page. [S6][S15]
- Token or verbosity cost and documented criticisms were not found in the pages read. [S15]
- Thoughtworks describes Spec Kit as thorough but heavyweight, in contrast to OpenSpec (PRJ-9). [S13] OpenSpec's README makes a similar claim ("rigid phase gates"), which is the competitor's own view. [S16]
