---
id: PAT-3
type: pattern
name: Spec-driven development pipeline
phase: [plan, design, build]
implemented_by: [PRJ-3]
described_in: [PRJ-5]
relates_to: []
sources: [S6, S10, S11, MODEL]
---

# PAT-3. Spec-driven development pipeline

- Spec Kit core flow: constitution, specify, plan, tasks, implement, converge; implement and converge repeat until convergence reports `Converged`. [S6]
- Bug fixing runs as assess, fix, test with a verdict of verified, partial or failed; idea assessment runs intake, research, define, shape, decide with a decision of go, needs-clarification or kill. [S6]
- Anthropic's playbook uses a comparable artifact chain: `intent.md` (proto-spec), `spec.md`, `plan.md`; each stage commits an artifact the next stage reads, and the commit chain is the audit trail. [S10]
