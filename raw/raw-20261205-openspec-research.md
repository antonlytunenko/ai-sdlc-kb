# OpenSpec research notes (web research, 2026-12-05)

Produced by a research subagent that read the pages listed below. These are model-written notes about those pages, not the pages themselves. Pages read: github.com/Fission-AI/OpenSpec (README, repo stats), /releases, MAINTAINERS.md, openspec.dev/docs/cli (partly summary-derived), /docs/supported-tools, /docs/customize (overview only). Failed or not read: npm page (HTTP 403), CHANGELOG.md (no entries extracted), docs/ folder, quickstart, project-config, customize-schemas, profiles, lifecycle-actions, CONTRIBUTING.md.

## Release
- Latest: v2.3.0 "Lifecycle Actions", 2 Dec (year inferred 2026). Prior: v2.2.0 (24 Nov, /openspec skill router), v2.1.1 (19 Nov), v2.1.0 (17 Nov, global skills), v2.0.0 (11 Nov, skills in .agents/skills, /opsx commands removed), v1.17.0 (9 Nov) and earlier 1.x. Source: https://github.com/Fission-AI/OpenSpec/releases
- v2.3.0: lifecycle actions in openspec/config.yaml, modes "auto" or "suggest", listed via `openspec lifecycle actions`; release notes say they are agent instructions, not background jobs or enforced CI checks.

## Supported tools
- Matrix at https://openspec.dev/docs/supported-tools has 46 rows: 45 named tools plus "Other / Universal" (--tools agents). Includes Claude Code, Cursor, Codex, GitHub Copilot, Gemini CLI, Kiro, OpenCode, Cline, Kilo Code, Roo/Zoo Code, Devin Desktop (formerly Windsurf), Trae, Warp, Qwen Code, Amp, Pi. README still says "30+ tools". Skills install into .agents/skills/ shared across tools. Amazon Q Developer retired in 2.0. Codex uses $openspec-<workflow> and does not recognize /openspec-propose.

## Commands
- Slash commands/skills (README): /openspec-explore, /openspec-propose <name> (creates openspec/changes/<name>/ with proposal.md, specs/, design.md, tasks.md), /openspec-apply-change, /openspec-archive-change (archives and updates specs), /openspec router (v2.2.0). Expanded profile: openspec-new-change, -continue-change, -ff-change, -verify-change, -bulk-archive-change, -onboard, chosen via `openspec config profile`.
- The /opsx:* commands are removed: v2.0.0 release says "/opsx:propose becomes /openspec-propose".
- CLI (https://openspec.dev/docs/cli): init, update, config; list, show, view, validate, archive; new, status, instructions, lifecycle, templates, schemas, schema (experimental); multi-repo (beta): store, doctor, context, workset; utilities: version --check, install, feedback, completion. `archive` moves a completed change to archive and merges deltas into main specs, validates first and refuses a failing change; incomplete tasks only warn. `validate` checks delta headings, requires at least one "#### Scenario:" per requirement, checks task checkbox format. CLI page says the merge implementation is in maintenance mode (summary-derived).

## Layout and delta format
- openspec/specs/<capability>/spec.md (main specs); openspec/changes/<change>/ with proposal.md, specs/<capability>/spec.md (delta), design.md, tasks.md, .openspec.yaml; openspec/changes/archive/YYYY-MM-DD-<name>/; openspec/config.yaml. Changes cannot be nested in namespace folders.
- Delta: "## ADDED Requirements" then "### Requirement: <name>" with SHALL text, then "#### Scenario: <name>" with WHEN/THEN bullets. MODIFIED, REMOVED and RENAMED entries are matched by exact requirement name; unrecognized delta headings make validate fail and archive refuse (v1.16.1). MODIFIED requirements over 500 characters trigger a validate --strict warning (v2.1.1).

## Customization
- Four mechanisms (https://openspec.dev/docs/customize): profiles, project configuration (config.yaml: context, rules), lifecycle actions, schemas (artifacts, order, templates; `openspec schema fork`). Config only adds to the workflow; dropping the design doc or renaming a file needs a schema fork. Global config is JSON under XDG/APPDATA paths; project-local config scope "not yet implemented" per CLI doc.
- Telemetry (README): anonymous usage stats limited to command names and version, disabled in CI; opt out with `openspec config set telemetry.enabled false`, OPENSPEC_TELEMETRY=0 or DO_NOT_TRACK=1. `openspec version --check` still runs when telemetry is off.

## Governance and people
- License MIT. "FISSION AI INC." appears as publisher of Windows executables in v2.1.0 notes; no other corporate details found. MAINTAINERS.md: Tabish Bidiwale (@TabishB, lead maintainer), Clay Good (@clay-good, maintainer), automation Alfred (@alfred-openspec), advisor Hari Krishnan (@harikrishnan83). README: "Every change starts as an issue." Snapshot at fetch: 76.5k stars, 5.3k forks, 280 watchers, 160 issues, 68 PRs, 1,087 commits. Contributor count not found.

## Stated limitations
- README calls Spec Kit "thorough but heavyweight... rigid phase gates" and Kiro "locked into their IDE and limited to Claude models" (the project's own claims). Works best with high-reasoning models; clear context before implementation. Node 22.20.0 or newer for npm install (README, v2.1.0). Stores and worksets beta; `openspec schema` experimental; lifecycle actions not enforced; a clean archive preflight does not guarantee archive succeeds. Upgrades overwrite hand-edits in .agents/skills/ (v2.0.0) and replace built-in skill folders (v2.1.0). Symlinked layouts not officially supported (v1.14.3).
