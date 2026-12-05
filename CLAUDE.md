@.universal-workbench/core-rules.md

# Project intent: AI SDLC Knowledge Base

This workspace is a structured knowledge base about **AI in the software development lifecycle (AI SDLC)**.

## What it captures

- **Patterns**: reusable AI SDLC practices, workflows, and techniques.
- **Projects**: tools, frameworks, repositories, and case studies.
- **People (authors)**: practitioners, researchers, and thought leaders, linked to what they have produced.
- **Talks, podcasts, articles, videos, and similar sources** where the topic is discussed.

## Goal

1. **Capture and structure** this knowledge in `state/`, using the Universal Knowledge Workbench plugin and its flow (`ingest-signal` -> revise -> `reconcile-staging`, with `sync-references` to check for source drift).
2. **Use the structured knowledge to design project-specific AI SDLC pipelines.** Pipeline designs are compiled as views via `compile-view`, on explicit request only, and always read from `state/`.

## Guidance for working in this workspace

- Treat every signal (transcript, article, deck, talk, podcast, the architect's own notes) as input to `ingest-signal`. Do not edit `state/` outside that flow.
- Keep entities cross-linked in state: a pattern should point to the projects that implement it and the authors/sources that describe it, and the reverse. This is what makes the knowledge usable for pipeline design.
- Keep sourced knowledge distinct from opinion. Follow the provenance rules in the core rules: registered source ids where possible, `[MODEL]` for anything else.
- Pipeline views should state which patterns they use and which project context they assume, so each recommendation traces back to state.

## Learned rules

- Frameworks, tools and projects that are mentioned in a signal but not researched get their own stub project state file marked "not researched". Never list them under patterns.
