# Project comparison report view: instructions

Follow `.universal-workbench/core-rules.md` first. This file adds rules specific to this view.

Side-by-side comparison report of selected projects from `state/projects/`.

- **Output:** `views/project-comparison/project-comparison.md`, one Markdown file.
- **Compile:** written by the agent (no build script), reading `state/` only (project, pattern, organization, people files and `state/sources.yaml`). Never read `raw/` or `staging/`.
- **Scope:** the projects the user names. Match names to state entities; if a name has no match, flag it in the report and ask the user rather than guessing silently.
- **Structure:** Scope and assumptions; at-a-glance table (one column per project); dimension-by-dimension comparison; patterns used (shared vs unique, with PAT ids); open conflicts and gaps in state; fit guidance for pipeline design.
- **Sourcing:** every factual statement carries the `[Sx]` tags from state; unsourced comparison or judgement is tagged `[MODEL]`. Where state has no data for a cell, write "not in state", never fill it from model knowledge.
- **Unresearched projects:** state them as "not researched" and compare only what state holds.
- **Traceability:** list the state entity ids used (PRJ, PAT, ORG) in the report.
