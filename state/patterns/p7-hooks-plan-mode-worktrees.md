---
id: PAT-7
type: pattern
name: Hooks, plan mode and worktrees as deterministic controls for agent work
phase: [build]
implemented_by: []
described_in: [PRJ-5]
relates_to: [PAT-1]
sources: [S1, S10, S11, MODEL]
---

# PAT-7. Hooks, plan mode and worktrees as deterministic controls for agent work

- Skills are advisory; hooks are the deterministic layer behind them. [S10]
- Plan mode blocks edits until the engineer accepts the plan; parallel sessions run in separate git worktrees; subagents have their own context and tool limits. [S10]
- The playbook frames code as no longer the bottleneck and argues traditional approval gates slow teams; it proposes a loop rather than a linear flow across Plan, Design, Build, Test, Deploy, Maintain. [S10]
- Described in: Anthropic AI-native SDLC playbook (conceptual, no repository). [S1][S10]
