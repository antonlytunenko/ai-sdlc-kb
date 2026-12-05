---
id: PRJ-9
type: project
name: OpenSpec
kind: framework
research_status: researched
repo: Fission-AI/OpenSpec
license: MIT
owner: []
authors: []
implements: [PAT-3, PAT-4]
sources: [S1, S12, S13, S16, MODEL]
---

# PRJ-9. OpenSpec

- Repo: Fission-AI/OpenSpec; open-source, lightweight spec-driven development framework for AI coding assistants; license MIT. [S12]
- Latest release v2.3.0 "Lifecycle Actions" (2026-12-02); v2.0.0 (2026-11-11) was a breaking change that moved skills to `.agents/skills/`. [S16]
- Layout: an `openspec/` folder in the repo holding `specs/<capability>/spec.md` (current system behaviour), `changes/<change>/` (proposal.md, delta specs, design.md, tasks.md, .openspec.yaml), `changes/archive/YYYY-MM-DD-<name>/` and `config.yaml`; when a change is archived, its deltas merge back into the spec library. [S12][S16]
- Delta format: `## ADDED / MODIFIED / REMOVED / RENAMED Requirements`, each requirement with SHALL text and at least one `#### Scenario:` with WHEN and THEN bullets; MODIFIED, REMOVED and RENAMED entries match by exact requirement name; unrecognized delta headings fail validation and block archive. [S16]
- Default workflow: proposal, specs, design, tasks, started with `/openspec-propose`; other skills are explore, apply-change and archive-change, plus a `/openspec` router; an expanded profile adds new, continue, ff, verify, bulk-archive and onboard. [S16] The earlier `/opsx:*` command form, shown in the README snapshot first ingested, was removed in v2.0.0. [S12][S16]
- CLI: init, update, config, list, show, view, validate, archive, plus workflow and utility commands; `archive` validates first and refuses a failing change, while incomplete tasks only warn. [S16]
- Install and use: npm package `@fission-ai/openspec`, `openspec init`; requires Node.js 22.20.0 or higher per the current README and v2.1.0 release (the first ingest recorded 20.19.0); no API keys needed. [S12][S16]
- Reach: the README says 30+ tools; the current support matrix has 46 rows (45 named tools plus a universal option), including Claude Code, Cursor, GitHub Copilot, Codex, Gemini CLI and Kiro; skills install into `.agents/skills/` shared across tools. [S12][S16] Codex invokes skills as `$openspec-<workflow>`. [S16]
- Customization: profiles (which workflows install), project configuration in `config.yaml` (context and rules), lifecycle actions (agent instructions run in "auto" or "suggest" mode, not enforced checks) and schemas (artifacts, order and templates, forkable); configuration only adds to the workflow, and dropping a document needs a schema fork. [S16] No catalog or registry mechanism was found. [S16]
- Telemetry: anonymous usage stats (command names and version only), disabled in CI, opt-out by config or environment variable; the update check on `version --check` still runs when telemetry is off. [S16]
- Maintainers: Tabish Bidiwale (lead) and Clay Good, with an advisor (Hari Krishnan) and an automation account, per MAINTAINERS.md; "FISSION AI INC." appears as publisher of the Windows executables; no other company details found. [S16] Contributions start as an issue. [S16]
- Repo snapshot on 2026-12-05: about 76.5k stars, 5.3k forks, 1,087 commits, 160 open issues, 68 open PRs. [S16]
- Stated limitations: works best with high-reasoning models; clear context before implementing; multi-repo stores and worksets are beta and `openspec schema` is experimental; upgrades overwrite hand-edits in `.agents/skills/`; a clean archive preflight does not guarantee a successful archive. [S16]
- Thoughtworks Radar places it in the Trial ring and says its focus on spec deltas, rather than a complete upfront specification, suits existing (brownfield) systems. [S13]
- Compared with Spec Kit, Thoughtworks calls Spec Kit thorough but heavyweight, and reports that teams see more predictable agent output and fewer unintended changes than with bare prompting. See PRJ-3. [S13] The README makes its own comparison ("rigid phase gates"), which is the project's claim about a competitor. [S16]
- A single Medium anecdote reports 12 min (OpenSpec), 90 min (Spec Kit), 5.5 h (BMAD) on one task; treat as anecdote only. See PAT-9. [S1]
- Maintainer concentration: one secondary analysis (not registered as a source) says the Fission-AI org has two public repos and commits dominated by a single developer; unverified, and MAINTAINERS.md lists two maintainers. [MODEL][S16]
- Several other GitHub repos share the name OpenSpec and look like forks or mirrors; only Fission-AI/OpenSpec is treated as official. [MODEL]
- The org Fission AI is not yet an organization entity; `owner` is left empty. [MODEL]
- Not read: npm page (blocked), CHANGELOG, and the docs pages for schemas, profiles and lifecycle actions. [S16]
