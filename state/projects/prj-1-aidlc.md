---
id: PRJ-1
type: project
name: AI-DLC
kind: framework
research_status: researched
repo: awslabs/aidlc-workflows
license: MIT-0
owner: [ORG-1]
authors: [PER-1, PER-2, PER-3, PER-4]
implements: [PAT-1, PAT-2, PAT-5]
sources: [S1, S2, S3, S4, S5, S11]
---

# PRJ-1. AI-DLC

- Repo: awslabs/aidlc-workflows; adaptive workflow steering rules for AI coding agents; license MIT-0. [S2]
- Owner: AWS. Individual authors listed in the discussion: Raja SP, Will Matos, Raj Jain, Siddhesh Jog; the repo page itself names no authors. [S1][S2]
- Version: the repo README badge shows 2.11.5. [S2] The discussion reported v2.11.1. [S1] Unresolved difference, probably version drift between research date and repo state.
- Structure: 5 phases (Initialization, Ideation, Inception, Construction, Operation) and 33 stages; 14 agents (11 domain experts, 2 reviewers, 1 composer); 11 workflow profiles; human approval gates; 144-event audit trail. [S2][S3][S4]
- Runs in Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode and GitHub Copilot; invoked with `/aidlc`. [S2]
- Repo layout: `core/` (harness-neutral methodology and engine), `harness/<name>/`, `plugins/`, `docs/`. [S2]
- Artifacts live per intent under `aidlc/spaces/<space>/intents/<YYMMDD>-<label>/`; interaction modes are Guide Me, Edit File, Chat. [S3]
- Also published: an AWS DevOps blog post on open-sourcing the adaptive workflows (article body not retrieved at ingest, only the title). [S5]
