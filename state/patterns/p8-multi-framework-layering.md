---
id: PAT-8
type: pattern
name: Multi-framework layering (synthesis, untested)
phase: [cross-cutting]
implemented_by: []
relates_to: [PAT-5]
maturity: untested-synthesis
sources: [S1, S11, MODEL]
---

# PAT-8. Multi-framework layering (synthesis, untested)

- Proposed layering: governance layer (AI-DLC: profile choice, gates, audit), product layer (BMAD: brief, PRD, UX, architecture for large or unclear work), feature layer (Spec Kit: one approved story through specify to converge, constitution seeded from BMAD architecture constraints). [S1]
- Handoffs would be markdown artifacts; Spec Kit's assessment flow already hands a summary to `/speckit-specify`, giving precedent. [S1]
- Running all three produces three state directories, three approval models and three definitions of "the spec"; no official integration was found. [S1]
- Recommendation: pick one framework as primary and borrow from the others, with a single owner per layer: AI-DLC for audit and regulated delivery, Spec Kit for lean per-feature work with organization presets, BMAD when multi-role product planning is the hard part. [S1]
- This is a synthesis from a low-authority, search-based discussion and was not tested hands-on. [S1]
