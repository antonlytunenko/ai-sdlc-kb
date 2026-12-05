---
id: PAT-6
type: pattern
name: Ticket tree as single source of truth
phase: [plan, build]
implemented_by: [PRJ-2]
relates_to: []
sources: [S9, S11, MODEL]
---

# PAT-6. Ticket tree as single source of truth

- BMAD keeps decisions in a ticket tree (Program optional, Initiative, Epic, Story) under `_bmad-output/`; each initiative and epic file is the single source of truth at its level. [S9]
- Four activities (Clarify, Plan, Build and verify, Learn and adjust) are not a strict sequence. [S9]
- A build always stops at `built`; only a person marks a story done. Stories involving human work are marked `hitl`. [S9]
