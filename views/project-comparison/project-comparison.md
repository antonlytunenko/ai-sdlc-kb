# Project comparison: Spec Kit vs OpenSpec

Compiled from `state/` on 2026-12-05. Entities used: PRJ-3, PRJ-9, PAT-2, PAT-3, PAT-4, PAT-9, ORG-3.

## Scope and assumptions

- Requested as "SpecKit and OpenSpec". Matched to **Spec Kit (PRJ-3)** and **OpenSpec (PRJ-9)**; both are researched in state, no ambiguity.
- Source authority: high for the repos and the Spec Kit README; medium for the Microsoft blog, the Thoughtworks Radar entry and the two web-research notes (S15, S16), which are model-written summaries of the repos and docs sites. [S6][S12][S7][S13][S15][S16]
- The state behind this report is from 2026-12-05 and includes two uncommitted DRAFT deltas (STG-20261205-15 and -16). Version, star and command facts are snapshots of that day.
- "Not in state" means nothing was ingested on that point. It is not filled from model knowledge.
- The previous content of this file (AI-DLC vs BMAD-METHOD vs Spec Kit) was replaced; it remains in git history.

## At a glance

| Dimension | Spec Kit (PRJ-3) | OpenSpec (PRJ-9) |
|---|---|---|
| Kind | Open-source toolkit: structured processes, templates, documented outcomes [S6] | Open-source, lightweight spec-driven development framework [S12] |
| Owner | GitHub (ORG-3) [S6] | Not an entity in state; "FISSION AI INC." appears as publisher of Windows executables [S16] |
| Repo | github/spec-kit [S6] | Fission-AI/OpenSpec [S12] |
| License | MIT [S6] | MIT [S12] |
| Latest release in state | v1.4.8, 2026-12-04 [S15] | v2.3.0, 2026-12-02; v2.0.0 (2026-11-11) was breaking [S16] |
| Repo snapshot | ~153.9k stars, 13.8k forks, 2,575 commits, 110 open issues [S15] | ~76.5k stars, 5.3k forks, 1,087 commits, 160 open issues [S16] |
| Install | Python 3.11+ and uv; `uv tool install specify-cli`, `specify init` [S6] | Node.js 22.20.0+; npm `@fission-ai/openspec`, `openspec init`; no API keys [S12][S16] |
| Invocation | slash skills, `/speckit.*` or `/speckit-*` by agent [S15] | `/openspec-<workflow>`; Codex uses `$openspec-<workflow>`; `/opsx:*` removed in v2.0.0 [S16] |
| Supported agents | 46 integration keys, plus `none` and `generic`; README lists none [S15][S6] | 46-row matrix (45 named tools plus universal); README says 30+ [S16][S12] |
| Core flow | constitution, specify, clarify*, plan, checklist*, tasks, analyze*, implement, converge (* optional) [S15] | proposal, specs, design, tasks; skills explore, propose, apply-change, archive-change [S12][S16] |
| Other processes | bug fixing, idea assessment (bundled extensions) [S6] | expanded profile adds new, continue, ff, verify, bulk-archive, onboard [S16] |
| Where artifacts live | `specs/` per feature; `.specify/` for shared files, bugs, assessments [S15] | `openspec/specs/` (living library), `openspec/changes/<name>/`, `changes/archive/` [S16] |
| Spec lifecycle | per-feature spec; no core command reconciles spec, plan and tasks [S15] | deltas (ADDED, MODIFIED, REMOVED, RENAMED) merge into `specs/` on archive [S16] |
| Enforcement | analyze reports only; converge only appends tasks [S15] | `validate` checks delta headings, scenarios and task format; `archive` refuses a failing change [S16] |
| Extensibility | integrations, extensions, hooks, presets, overrides, workflows, bundles, catalogs [S6] | profiles, project config, lifecycle actions, forkable schemas [S16] |
| Governance of extensions | organization catalog (reviewed) vs community catalog (discovery-only) [S7] | no catalog or registry found [S16] |
| Telemetry | not in state | anonymous command-name and version stats; opt-out available [S16] |
| Maintainers | not named in README or found on repo page [S6][S15] | Tabish Bidiwale (lead), Clay Good; advisor and automation account [S16] |
| Thoughtworks view | thorough but heavyweight [S13] | Trial ring; delta focus suits brownfield [S13] |

## Dimension by dimension

### Philosophy and weight
- Spec Kit is the fuller process: a constitution up front, a chain of commands per feature with optional clarify, checklist and analyze gates, and a converge step that closes only on `Converged`. [S15][S6] (PAT-3)
- OpenSpec is lighter: no complete upfront specification, a change folder with proposal, specs, design and tasks. [S12][S13] (PAT-3)
- Thoughtworks states the contrast directly: thorough but heavyweight vs delta-focused, and reports more predictable agent output than bare prompting. [S13] OpenSpec's README makes the same claim about Spec Kit ("rigid phase gates"), which is the competitor's own view, not independent evidence. [S16]

### Brownfield and existing codebases
- OpenSpec specifies only the change; Thoughtworks says this suits existing systems. [S16][S13]
- Spec Kit supports adoption with `specify init --here`, after branching, and advises a bounded first change and a constitution built from facts already true of the repo. It does not infer specs for existing behaviour. `--force` may replace managed files. [S15]
- The two therefore agree on "specify the change, not the whole system"; they differ in how the result is stored. [S15][S16] [MODEL]

### Keeping the spec current
- OpenSpec merges deltas into a living `specs/` library on archive, validated first. Merge matching is by exact requirement name; unrecognized headings block archive. [S16]
- Spec Kit keeps a spec per feature directory. Reconciling spec, plan and tasks after a change is manual or via an extension, and how finished feature artifacts are retained is documented on a page not yet read. [S15]
- Spec-to-code drift is a recurring risk named across frameworks. [S1] (PAT-9)

### Customization, governance and ecosystem
- Spec Kit is the more developed: stackable presets, extensions, bundles, workflows with human checkpoints, and a two-tier catalog model. [S6][S7] (PAT-4) Its docs warn catalog listings are not audits, and say generated agent commands should be customized through presets or overrides rather than hand-edited. [S6][S15] (PAT-9)
- OpenSpec has layered customization too: profiles, project config, lifecycle actions (agent instructions, not enforced checks) and schemas that can be forked. Config only adds to the workflow; removing a document needs a schema fork. [S16] (PAT-4, partial)
- Upgrade risk on the OpenSpec side: hand-edits in `.agents/skills/` are overwritten on update. [S16]

### Reach and setup
- Both are broad: Spec Kit lists 46 integration keys, OpenSpec a 46-row matrix. [S15][S16]
- Different toolchains: Spec Kit needs Python and uv, OpenSpec needs Node.js 22.20+. [S6][S12][S16]
- Spec Kit has more release churn visible in state (five releases between 23 Nov and 4 Dec); OpenSpec shipped a breaking 2.0 on 11 Nov and has reached 2.3 since. [S15][S16] [MODEL]

### Process sizing
- Spec Kit scales by choosing among three processes, not size-based profiles. [S6] (PAT-2)
- OpenSpec profiles control which workflows install, not process size, and it is not recorded as implementing PAT-2. [S16]

### Maturity and project risk
- Both are fast-moving. OpenSpec removed a command family in a major release and marks multi-repo stores and worksets as beta and `openspec schema` as experimental. [S16]
- OpenSpec recommends high-reasoning models and clearing context before implementation. [S16]
- Spec Kit's maintainers are not named in state; OpenSpec lists two maintainers, and an unverified secondary analysis claims commits are dominated by one developer. [S15][S16][MODEL]
- Token cost and documented criticisms of Spec Kit were not found. [S15]

### Speed
- One Medium anecdote reports 12 min (OpenSpec) vs 90 min (Spec Kit) on one task. It is a single unmeasured anecdote and is not used for comparison. [S1] (PAT-9)

## Patterns used

| Pattern | Spec Kit | OpenSpec |
|---|---|---|
| PAT-2 Process sizing | yes | no |
| PAT-3 Spec-driven pipeline | yes | yes |
| PAT-4 Layered extensibility, governed catalogs | yes (layers and catalogs) | partial (layers only) |

PAT-3 is shared and takes different forms: a linear command chain with a convergence loop vs a delta merge into a living library. Table reflects the `implements` fields in state. [S6][S12][S16]

## Conflicts and gaps in state

- No unresolved conflicts. Three earlier OpenSpec claims were superseded by newer research as the user decided (command form `/opsx:*` to `/openspec-*`, Node 20.19.0 to 22.20.0, 30+ tools to a 46-row matrix); the project file records the old values. [S12][S16]
- Maintainer concentration for OpenSpec is contested between an unverified analysis and MAINTAINERS.md. [MODEL][S16]
- Both research notes are medium-authority, model-written summaries; some OpenSpec CLI facts were summary-derived. [S15][S16]
- Not read: Spec Kit's persisting-specs page, `spec-driven.md`, per-integration pages and issues; OpenSpec's npm page (blocked), CHANGELOG and the schema, profile and lifecycle docs. [S15][S16]
- Not found: Spec Kit constitution path, maintainers, token cost and criticisms; OpenSpec contributor count and corporate details. [S15][S16]
- No owner entity for OpenSpec (Fission AI) and no person entities for either project's maintainers. [S16]
- Comparative claims (heavyweight vs lightweight, brownfield fit) rest on one medium-authority independent source plus each project's own statements. [S13][S16]
- Nothing measured: adoption and speed claims are anecdote or framing. [S1]

## Fit guidance for pipeline design

These are judgements from state, not sourced facts.

- **Existing codebase, small to medium changes, minimal ceremony, a spec library that stays current:** OpenSpec; deltas specify only the change and `validate` and `archive` enforce structure. [S16][S13] [MODEL]
- **Feature work needing an organization baseline, policy presets and governed extensions:** Spec Kit with a layered constitution and an organization catalog. [S6][S7] [MODEL]
- **Teams that need convergence checks and optional review gates inside the flow:** Spec Kit (clarify, checklist, analyze, converge). [S15] [MODEL]
- **Teams that need a living, mergeable spec of current behaviour:** OpenSpec; with Spec Kit plan for manual or extension-based reconciliation and check the unread persisting-specs page. [S15][S16] [MODEL]
- **Combining them:** not recommended on state alone; both fill the same PAT-3 slot. [MODEL]
- **Before relying on either:** pin versions (both changed fast in the last month), test drift controls and treat community extensions as unaudited. [S15][S16][S6] (PAT-9) [MODEL]
