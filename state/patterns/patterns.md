# Patterns

Reusable AI SDLC practices and workflows. Each pattern lists the projects that implement it and the sources that describe it. See also the `state/project-*/` entries and `state/authors/authors.md`.

## P1. Deterministic process engine with approval gates and audit trail

- A deterministic engine decides the next step and routes work through phases and stages; the agent session carries it out. [S3]
- State is tracked in `aidlc-state.md` and decisions are logged to per-intent audit shards. [S3]
- Approval gates are presented after each stage from Ideation onward; routine checkpoints in Construction can be let through. [S3]
- The audit trail is described as having 144 event types. [S2][S3] An earlier discussion reported inconsistent counts (121, 134, 144) across AI-DLC docs and inferred version drift. [S1]
- Implemented by: AI-DLC (`state/project-aidlc/`). Related: P2, P7.

## P2. Process sizing (workflow profiles / routes by size)

- AI-DLC offers 11 profiles (called scopes in the engine): Classic, Express, Feature, Enterprise, MVP, Proof of concept, Bugfix, Refactor, Infrastructure, Security patch, Workshop. [S4]
- A profile sets the stage route, depth (Minimal, Standard, Comprehensive), test strategy, review ceiling and ceremony switches. [S4]
- Examples of route size, out of 30 stages after setup: Proof of concept 5, Bugfix 6, Express 7, Feature 30, Enterprise 30 with Comprehensive depth. [S4]
- BMAD sizes the process to the work: a Fast Lane for small changes and Full Depth for larger work; named development paths are Trivial, One session, Epic-sized and Project-sized. [S8][S9]
- Spec Kit ships three processes (Spec-Driven Development in core; bug fixing and idea assessment as bundled extensions) rather than size-based profiles. [S6]
- Implemented by: AI-DLC, BMAD, Spec Kit.

## P3. Spec-driven development pipeline

- Spec Kit core flow: constitution, specify, plan, tasks, implement, converge; implement and converge repeat until convergence reports `Converged`. [S6]
- Bug fixing runs as assess, fix, test with a verdict of verified, partial or failed; idea assessment runs intake, research, define, shape, decide with a decision of go, needs-clarification or kill. [S6]
- Anthropic's playbook uses a comparable artifact chain: `intent.md` (proto-spec), `spec.md`, `plan.md`; each stage commits an artifact the next stage reads, and the commit chain is the audit trail. [S10]
- Implemented by: Spec Kit. Described in: Anthropic AI-native SDLC playbook.

## P4. Layered extensibility and governed catalogs

- Spec Kit customization layers: presets (stackable overrides of templates, commands, terminology), extensions (new commands, gates, processes), bundles (versioned, installable compositions) and workflows (chained commands with human checkpoints). [S7]
- Catalogs are split into an organization catalog (reviewed, highest resolution priority, default source) and a community catalog (discovery-only; a listing is not a security review). [S7]
- The project constitution can be layered: organization baseline, domain/technology overlay, team customization. [S7]
- Adoption guidance: establish a baseline, prefer presets for policy, use extensions for new capability, curate an organization catalog, package proven combinations as bundles, automate only what is understood; keep the core untouched. [S7]
- Implemented by: Spec Kit.

## P5. Agent team design: broad agents vs named specialist personas

- AI-DLC "Small Mob, Broad Agents": 11 broadly capable domain agents plus 2 reviewers and a composer, deliberately avoiding many narrow specialists. [S3][S2]
- BMAD uses named role agents: Mary (analyst), John (PM), Sofia (PO), Sally (UX), Winston (architect), Amelia (developer). [S9]
- These philosophies conflict, so combining the two frameworks is not clean. [S1]
- Implemented by: AI-DLC (broad), BMAD (specialist).

## P6. Ticket tree as single source of truth

- BMAD keeps decisions in a ticket tree (Program optional, Initiative, Epic, Story) under `_bmad-output/`; each initiative and epic file is the single source of truth at its level. [S9]
- Four activities (Clarify, Plan, Build and verify, Learn and adjust) are not a strict sequence. [S9]
- A build always stops at `built`; only a person marks a story done. Stories involving human work are marked `hitl`. [S9]
- Implemented by: BMAD.

## P7. Hooks, plan mode and worktrees as deterministic controls for agent work

- Skills are advisory; hooks are the deterministic layer behind them. [S10]
- Plan mode blocks edits until the engineer accepts the plan; parallel sessions run in separate git worktrees; subagents have their own context and tool limits. [S10]
- The playbook frames code as no longer the bottleneck and argues traditional approval gates slow teams; it proposes a loop rather than a linear flow across Plan, Design, Build, Test, Deploy, Maintain. [S10]
- Described in: Anthropic AI-native SDLC playbook (conceptual, no repository). [S1][S10]

## P8. Multi-framework layering (synthesis, untested)

- Proposed layering: governance layer (AI-DLC: profile choice, gates, audit), product layer (BMAD: brief, PRD, UX, architecture for large or unclear work), feature layer (Spec Kit: one approved story through specify to converge, constitution seeded from BMAD architecture constraints). [S1]
- Handoffs would be markdown artifacts; Spec Kit's assessment flow already hands a summary to `/speckit-specify`, giving precedent. [S1]
- Running all three produces three state directories, three approval models and three definitions of "the spec"; no official integration was found. [S1]
- Recommendation: pick one framework as primary and borrow from the others, with a single owner per layer: AI-DLC for audit and regulated delivery, Spec Kit for lean per-feature work with organization presets, BMAD when multi-role product planning is the hard part. [S1]
- This is a synthesis from a low-authority, search-based discussion and was not tested hands-on. [S1]

## P9. Known risks of AI SDLC frameworks

- A taxonomy paper (arXiv 2606.04967, June 2026, cited in the discussion, not registered as a source) reportedly found no framework covers all six process dimensions and lists recurring risks: spec-to-code drift, over-trusting generated artifacts, fragile community extensions. [S1]
- A single Medium anecdote reports 12 min (OpenSpec), 90 min (Spec Kit), 5.5 h (BMAD) on one task; treat as anecdote only. [S1]
- Vendor and blog adoption claims are framing rather than measured results. [S1]
- Spec Kit's own docs warn that catalog listings are not audits or endorsements. [S6]
