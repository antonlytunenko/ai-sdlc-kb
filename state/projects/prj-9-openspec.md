---
id: PRJ-9
type: project
name: OpenSpec
kind: framework
research_status: researched
repo: Fission-AI/OpenSpec
license: MIT
owner: []
authors: []
implements: [PAT-3]
sources: [S1, S12, S13, MODEL]
---

# PRJ-9. OpenSpec

- Repo: Fission-AI/OpenSpec; open-source, lightweight spec-driven development framework for AI coding assistants; license MIT. [S12]
- Layout: an `openspec/` folder in the repo holding a `specs/` library of current system behaviour and a `changes/` folder with one folder per change (proposal, design, tasks, spec deltas); when a change ships, its deltas merge back into the spec library. [S12]
- Default workflow: proposal, specs, design, tasks, started with a slash command such as `/opsx:propose`. [S12]
- Install and use: npm package `@fission-ai/openspec`, `openspec init`; requires Node.js 20.19.0 or higher; no API keys needed. [S12]
- Reach: works with 30+ AI coding tools through slash commands, including Claude Code, Cursor and GitHub Copilot. [S12]
- Thoughtworks Radar places it in the Trial ring and says its focus on spec deltas, rather than a complete upfront specification, suits existing (brownfield) systems. [S13]
- Compared with Spec Kit, Thoughtworks calls Spec Kit thorough but heavyweight, and reports that teams see more predictable agent output and fewer unintended changes than with bare prompting. See PRJ-3. [S13]
- A single Medium anecdote reports 12 min (OpenSpec), 90 min (Spec Kit), 5.5 h (BMAD) on one task; treat as anecdote only. See PAT-9. [S1]
- Maintainer concentration: one secondary analysis (not registered as a source) says the Fission-AI org has two public repos and commits dominated by a single developer; unverified. [MODEL]
- Several other GitHub repos share the name OpenSpec and look like forks or mirrors; only Fission-AI/OpenSpec is treated as official. [MODEL]
- The org Fission AI is not yet an organization entity; `owner` is left empty. [MODEL]
