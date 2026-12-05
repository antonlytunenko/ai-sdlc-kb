# Project comparison: AI-DLC vs BMAD-METHOD vs Spec Kit

Compiled from `state/` on 2026-12-05. Entities used: PRJ-1, PRJ-2, PRJ-3, PAT-1, PAT-2, PAT-3, PAT-4, PAT-5, PAT-6, PAT-8, PAT-9, ORG-1, ORG-2, ORG-3.

## Scope and assumptions

- Requested as "ai-dlc, DMAD and SpecKit". State has no project called DMAD; it is read here as **BMAD-METHOD (PRJ-2)**, the only state entity with a near-identical name. Confirmed by the user on 2026-12-05.
- All three are researched in state. Source authority is high for the repos and docs, medium for the blog posts. [S2][S6][S8][S9][S7]
- Cells that say "not in state" mean nothing was ingested on that point.

## At a glance

| Dimension | AI-DLC (PRJ-1) | BMAD-METHOD (PRJ-2) | Spec Kit (PRJ-3) |
|---|---|---|---|
| Kind | Framework: adaptive workflow steering rules for AI coding agents [S2] | Framework [S8] | Open-source toolkit: structured processes, templates, documented outcomes [S6] |
| Owner | AWS (ORG-1) [S2] | BMad Code, LLC (ORG-2) [S8] | GitHub (ORG-3) [S6] |
| Repo | awslabs/aidlc-workflows [S2] | bmad-code-org/BMAD-METHOD [S8] | github/spec-kit [S6] |
| License | MIT-0 [S2] | MIT [S8] | MIT [S6] |
| Version in state | 2.11.5 per README badge; discussion said 2.11.1 [S1][S2] | v7 current; v6.12 legacy frozen [S8] | not in state |
| Install | invoked with `/aidlc` in the host harness [S2] | Node.js 22+, `npx bmad-method install` [S8] | Python 3.11+ and uv; `uv tool install specify-cli`, `specify init` [S6] |
| Supported agents | Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode, GitHub Copilot [S2] | Claude Code, Codex, Cursor among others [S8] | README lists none [S6] |
| Process shape | 5 phases, 33 stages [S2][S3] | 4 activities (Clarify, Plan, Build and verify, Learn and adjust), not a strict sequence [S9] | constitution, specify, plan, tasks, implement, converge [S6] |
| Sizing the process | 11 workflow profiles [S4] | Fast Lane vs Full Depth; four paths Trivial to Project-sized [S8][S9] | 3 processes (SDD, bug fixing, idea assessment), no size-based profiles [S6] |
| Agents | 14: 11 domain experts, 2 reviewers, 1 composer [S2][S3] | `bmad` coordinator plus named personas (Mary, John, Sofia, Sally, Winston, Amelia); optional modules [S8][S9] | not in state |
| Human control | approval gates from Ideation on; 144-event audit trail [S2][S3] | build stops at `built`; only a person marks done; `hitl` stories [S9] | human checkpoints in workflows [S7] |
| Artifact home | `aidlc/spaces/<space>/intents/<YYMMDD>-<label>/` [S3] | ticket tree under `_bmad-output/` [S9] | not in state |
| Extensibility | `plugins/` and `harness/<name>/` in repo layout [S2] | optional modules (Founder, Creative, TEA, BMad Loop, Game Dev Studio) [S8] | integrations, extensions, hooks, presets, overrides, workflows, bundles, catalogs [S6][S7] |

## Dimension by dimension

### Process model
- AI-DLC is the most prescriptive: a deterministic engine routes work and the agent session executes it; state lives in `aidlc-state.md`. [S3] (PAT-1)
- BMAD is the least linear: activities can be revisited, with decisions kept in a ticket tree that is the source of truth at each level. [S9] (PAT-6)
- Spec Kit is a linear artifact chain per feature, repeating implement and converge until convergence reports `Converged`. [S6] (PAT-3)

### Scaling to work size
- AI-DLC: profile sets route, depth (Minimal, Standard, Comprehensive), test strategy, review ceiling and ceremony; route sizes range from 5 stages (Proof of concept) to 30 (Feature, Enterprise). [S4]
- BMAD: a build session targets about 500 changed lines excluding tests; project-sized work is about 20+ sessions. [S9]
- Spec Kit: scales by choosing a different process or by customization layers rather than by size. [S6] (PAT-2)

### Governance, audit and control
- AI-DLC has the strongest built-in audit story (per-intent audit shards). [S3]
- BMAD's control is the done-by-human rule. [S9]
- Spec Kit governance comes through the layered constitution (organization baseline, domain overlay, team customization) and a reviewed organization catalog. [S7] (PAT-4)

### Customization and ecosystem
- Spec Kit is the most extensible and has the most developed governance for extensions; its own docs warn catalog listings are not audits. [S6][S7] A taxonomy paper cited in the discussion lists fragile community extensions as a recurring risk. [S1]
- BMAD extends through optional modules; AI-DLC through harnesses and plugins. [S8][S2]

### Agent team design
- AI-DLC: few broad agents. BMAD: named specialist personas. The two philosophies conflict, so combining them is not clean. [S1][S3][S9] (PAT-5)

## Patterns used

| Pattern | AI-DLC | BMAD | Spec Kit |
|---|---|---|---|
| PAT-1 Deterministic engine, gates, audit | yes | no | no |
| PAT-2 Process sizing | yes | yes | yes |
| PAT-3 Spec-driven pipeline | no | no | yes |
| PAT-4 Layered extensibility, governed catalogs | no | no | yes |
| PAT-5 Agent team design | yes (broad) | yes (named) | no |
| PAT-6 Ticket tree as source of truth | no | yes | no |

Only PAT-2 is shared by all three. [S4][S8][S9][S6] Table reflects the `implements` fields in state.

## Conflicts and gaps in state

- AI-DLC version differs between README badge and discussion (2.11.5 vs 2.11.1); unresolved. [S1][S2]
- AI-DLC audit event counts reported inconsistently (121, 134, 144) in an earlier discussion; repo and guide say 144. [S1][S2][S3]
- No agent list and no version for Spec Kit. [S6]
- The AWS blog post on AI-DLC was ingested by title only. [S5]
- Speed anecdote (12 min / 90 min / 5.5 h on one task, naming OpenSpec, Spec Kit, BMAD) is a single Medium post; it is not used here for comparison. [S1] (PAT-9)
- Nothing measured: vendor and blog adoption claims are framing, not results. [S1]

## Fit guidance for pipeline design

These are judgements from state, not sourced facts.

- **Regulated or audit-heavy delivery:** AI-DLC, for gates and audit trail. [S1][S3] 
- **Lean per-feature work with organization policy:** Spec Kit with presets and an organization catalog. [S1][S7]
- **Multi-role product planning is the hard part:** BMAD. [S1][S9]
- **Combining:** state's layering idea (AI-DLC governance, BMAD product, Spec Kit feature) is an untested synthesis with no official integration; it yields three state directories, three approval models and three definitions of "the spec". Prefer one primary framework and borrow from the others. [S1] (PAT-8)
