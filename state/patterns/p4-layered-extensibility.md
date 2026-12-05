---
id: PAT-4
type: pattern
name: Layered extensibility and governed catalogs
phase: [cross-cutting]
implemented_by: [PRJ-3, PRJ-9]
relates_to: []
sources: [S7, S11, S16, MODEL]
---

# PAT-4. Layered extensibility and governed catalogs

- Spec Kit customization layers: presets (stackable overrides of templates, commands, terminology), extensions (new commands, gates, processes), bundles (versioned, installable compositions) and workflows (chained commands with human checkpoints). [S7]
- Catalogs are split into an organization catalog (reviewed, highest resolution priority, default source) and a community catalog (discovery-only; a listing is not a security review). [S7]
- The project constitution can be layered: organization baseline, domain/technology overlay, team customization. [S7]
- Adoption guidance: establish a baseline, prefer presets for policy, use extensions for new capability, curate an organization catalog, package proven combinations as bundles, automate only what is understood; keep the core untouched. [S7]
- OpenSpec (PRJ-9) has layered customization (profiles, project config, lifecycle actions, forkable schemas) but no catalog or governance layer was found, so it covers the first half of this pattern only. [S16]
