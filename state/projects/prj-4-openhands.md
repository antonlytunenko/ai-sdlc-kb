---
id: PRJ-4
type: project
name: OpenHands
kind: platform
research_status: partial
repo: OpenHands/OpenHands
license: MIT
owner: []
authors: [PER-7, PER-8]
implements: []
sources: [S1, S11, S14, MODEL]
---

# PRJ-4. OpenHands

- Autonomous agent platform; repo originally cited as All-Hands-AI/OpenHands, now at OpenHands/OpenHands (the GitHub org is named OpenHands) [S1][S14]; paper arXiv 2407.16741 (ICLR 2025); MIT. Listed in the discussion but not examined in depth. [S1]
- Current repo role: the README now presents the repo as "Agent Canvas", a self-hosted developer control center for coding agents and automations; it runs OpenHands, Claude Code, Codex, Gemini, Pi, OpenCode or any ACP-compatible agent across local, remote and cloud backends. [S14]
- The README does not describe the earlier SDK / CLI / GUI / Cloud / Enterprise product split; it only mentions OpenHands Cloud and OpenHands Enterprise as possible backends. [S14]
- Architecture: Canvas is a TypeScript frontend over the OpenHands Agent Server, a REST API running multiple agents on one host and port; one Canvas can connect to several Agent Servers. Related repos: software-agent-sdk (Python SDK and Agent Server), typescript-client, automation. [S14]
- Automations run on a schedule or on webhook events and integrate with Slack, GitHub, Linear and others; README examples are GitHub issues decomposed into tasks, code review and dependency updates, and scheduled reports published to Slack. [S14]
- Sandboxing options: no sandbox (agent has full host filesystem access), one Docker sandbox for the whole stack, per-conversation Docker containers (`OH_CONVERSATION_RUNTIME=docker`), or run from source. Local listeners bind to 127.0.0.1; non-loopback exposure needs an API key; `OH_ALLOWED_HOSTS` allowlists hosts. [S14]
- Install: npm package `@openhands/agent-canvas` or Docker image `ghcr.io/openhands/agent-canvas`; needs Node.js 24+ and uv. Bring your own LLM via LLM profiles; no specific providers named in the README. [S14]
- Repo metadata (GitHub API, 2026-12-05): about 94.9k stars, 12.7k forks, MIT, TypeScript, created 2024-03-13, last push 2026-12-05, 9,338 commits on main, about 1.3k open issues and PRs. [S14]
- Not verified from this source: SWE-bench or other benchmark scores, the latest release tag, contributors, and the paper (no paper link in the README). Status stays partial. [S14]
