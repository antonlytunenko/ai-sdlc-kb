---
id: PRJ-3
type: project
name: Spec Kit
kind: framework
research_status: researched
repo: github/spec-kit
license: MIT
owner: [ORG-3]
authors: []
implements: [PAT-2, PAT-3, PAT-4]
sources: [S6, S7, S11, S13]
---

# PRJ-3. Spec Kit

- Repo: github/spec-kit; open-source toolkit giving AI coding agents structured processes, templates and documented outcomes; license MIT. [S6]
- Processes: Spec-Driven Development (core), bug fixing (bundled extension), idea assessment (bundled extension). [S6]
- Install and use: `uv tool install specify-cli`, `specify init`; requires Python 3.11+ and uv; commands run as slash skills such as `/speckit-specify`. [S6]
- Extensibility: integrations, extensions, hooks, presets, project-local overrides, workflows, bundles, catalogs (including private and self-hosted). [S6]
- Microsoft's blog (Oct 2026) describes the enterprise customization layers and a two-tier catalog model. [S7]
- The README does not list supported agents or named maintainers. [S6]
- Thoughtworks describes Spec Kit as thorough but heavyweight, in contrast to OpenSpec (PRJ-9). [S13]
