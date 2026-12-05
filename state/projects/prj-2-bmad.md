---
id: PRJ-2
type: project
name: BMAD-METHOD
kind: framework
research_status: researched
repo: bmad-code-org/BMAD-METHOD
license: MIT
owner: [ORG-2]
authors: []
implements: [PAT-2, PAT-5, PAT-6]
sources: [S8, S9, S11]
---

# PRJ-2. BMAD-METHOD

- Repo: bmad-code-org/BMAD-METHOD; owner BMad Code, LLC; license MIT; current major version v7 (legacy v6.12 frozen aside from bug fixes). [S8]
- Requires Node.js 22+; installed with `npx bmad-method install`; works with Claude Code, Codex and Cursor among others. [S8]
- Agents: the `bmad` coordinator, plus Mary, John, Sofia, Sally, Winston, Amelia; optional modules include Founder, Creative, Test Architect (TEA), BMad Loop and Game Dev Studio. [S8][S9]
- Four activities: Clarify, Plan, Build and verify, Learn and adjust; ticket tree of Initiative, Epic, Story under `_bmad-output/`. [S9]
- A build session targets roughly 500 changed lines excluding tests; project-sized work is roughly 20+ sessions. [S9]
