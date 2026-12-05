---
id: PAT-3
type: pattern
name: Spec-driven development pipeline
phase: [plan, design, build]
implemented_by: [PRJ-3, PRJ-9]
described_in: [PRJ-5]
relates_to: []
sources: [S6, S10, S11, S12, S13, S15, S16, MODEL]
---

# PAT-3. Spec-driven development pipeline

- Spec Kit core flow: constitution, specify, plan, tasks, implement, converge; implement and converge repeat until convergence reports `Converged`. [S6]
- Bug fixing runs as assess, fix, test with a verdict of verified, partial or failed; idea assessment runs intake, research, define, shape, decide with a decision of go, needs-clarification or kill. [S6]
- Anthropic's playbook uses a comparable artifact chain: `intent.md` (proto-spec), `spec.md`, `plan.md`; each stage commits an artifact the next stage reads, and the commit chain is the audit trail. [S10]
- OpenSpec (PRJ-9) runs a delta-based flow: a change folder with proposal, specs, design and tasks, and on archive the spec deltas merge back into a living `openspec/specs/` library, so the spec stays current with the system; `openspec validate` and `archive` enforce the delta format. [S12][S16]
- Spec Kit keeps a per-feature directory under `specs/` and has no core command that reconciles spec, plan and tasks after a change (analyze reports, converge only appends tasks); the spec library is not described as a merged, living whole. [S15]
- Brownfield: Spec Kit's docs advise a bounded first change and do not infer specs for existing behaviour; OpenSpec specifies only the delta. [S15][S16]
- Thoughtworks contrasts OpenSpec's delta approach, suited to brownfield systems, with Spec Kit's more thorough but heavyweight flow. [S13]
