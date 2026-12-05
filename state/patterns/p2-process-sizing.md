---
id: PAT-2
type: pattern
name: Process sizing (workflow profiles / routes by size)
phase: [cross-cutting]
implemented_by: [PRJ-1, PRJ-2, PRJ-3]
relates_to: [PAT-1]
sources: [S4, S6, S8, S9, S11, MODEL]
---

# PAT-2. Process sizing (workflow profiles / routes by size)

- AI-DLC offers 11 profiles (called scopes in the engine): Classic, Express, Feature, Enterprise, MVP, Proof of concept, Bugfix, Refactor, Infrastructure, Security patch, Workshop. [S4]
- A profile sets the stage route, depth (Minimal, Standard, Comprehensive), test strategy, review ceiling and ceremony switches. [S4]
- Examples of route size, out of 30 stages after setup: Proof of concept 5, Bugfix 6, Express 7, Feature 30, Enterprise 30 with Comprehensive depth. [S4]
- BMAD sizes the process to the work: a Fast Lane for small changes and Full Depth for larger work; named development paths are Trivial, One session, Epic-sized and Project-sized. [S8][S9]
- Spec Kit ships three processes (Spec-Driven Development in core; bug fixing and idea assessment as bundled extensions) rather than size-based profiles. [S6]
