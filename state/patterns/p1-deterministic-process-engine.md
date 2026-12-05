---
id: PAT-1
type: pattern
name: Deterministic process engine with approval gates and audit trail
phase: [cross-cutting]
implemented_by: [PRJ-1]
relates_to: [PAT-2, PAT-7]
sources: [S1, S2, S3, S11, MODEL]
---

# PAT-1. Deterministic process engine with approval gates and audit trail

- A deterministic engine decides the next step and routes work through phases and stages; the agent session carries it out. [S3]
- State is tracked in `aidlc-state.md` and decisions are logged to per-intent audit shards. [S3]
- Approval gates are presented after each stage from Ideation onward; routine checkpoints in Construction can be let through. [S3]
- The audit trail is described as having 144 event types. [S2][S3] An earlier discussion reported inconsistent counts (121, 134, 144) across AI-DLC docs and inferred version drift. [S1]
