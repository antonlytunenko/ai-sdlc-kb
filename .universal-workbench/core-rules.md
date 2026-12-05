# Core Rules (shared by all skills)

Vendor-neutral rules every skill must follow. They reach the agent through the workspace root instructions file (`CLAUDE.md` / `AGENTS.md`), which points to the workspace copy `.universal-workbench/core-rules.md`.

## Overall flow

```
init-knowledge-workspace   (once)
        |
        v
  signal arrives  ──>  ingest-signal  ──>  state/ edited (uncommitted)  +  staging/delta-<yyyymmdd>-<hhmmss>.md (DRAFT)
                              ^                         |
                              |   user not happy        |
                              └──── revise, log it ─────┘
                                                        | user happy
                                                        v
                                             reconcile-staging  ──>  delta status = COMMITTED (stays in staging/), git commit
```

1. **Init (once).** `init-knowledge-workspace` creates the workspace layout and placeholder state.
2. **Ingest (per signal).** `ingest-signal` analyses any signal (transcript, photo, deck, spreadsheet, email, chat, text, the architect's own thoughts), applies changes to `state/` in the working tree, and writes a `DRAFT` delta in `staging/`.
3. **Revise (loop).** The user reviews and asks for refinements. Each refinement is applied to state and recorded in the delta, until the user is happy.
4. **Rule learning (during reconcile).** Before the commit, `reconcile-staging` proposes reusable rules mined from the revision log. They are written to the root instructions file only after the user signs off.
5. **Reconcile (on user approval).** `reconcile-staging` marks the delta `COMMITTED` and commits state and delta together.
6. **Sync (on request).** `sync-references` checks tracked sources for drift and suggests which to refresh. The user then runs `ingest-signal` for the chosen sources, one by one or several at once, each with its own delta.
7. **Views (on request only).** `compile-view` compiles a view from `state/`. Steering a view also triggers rule learning. State updates never trigger it.

## Workspace layout

| Folder     | Holds                                                                 |
|------------|-----------------------------------------------------------------------|
| `raw/`     | Raw source files. Holds local files, and anything the user submits directly in chat (images, attachments, text), saved before ingest. |
| `staging/` | Delta files, one per ingested signal. They stay here permanently.     |
| `state/`   | Canonical state. Any number of state files, each in its own subfolder, e.g. `state/business-goals/business-goals.md`. A subfolder may contain `AGENTS.md` or `CLAUDE.md` with instructions specific to that state. Also holds `state/sources.yaml`, the registry of all sources (`id`, `url`, `authority_tier`, `last_updated` as date and time, `tracked`). |
| `views/`   | Views compiled from `state/` by `compile-view`, only on explicit user request. Each view lives in its own subfolder `views/<name>/`, with an `AGENTS.md` or `CLAUDE.md` holding rules only (how to source, format and compile; never the view's content). Output format is set there. |
| `.universal-workbench/` | Workbench internals. Holds `core-rules.md`, the workspace copy of these rules, referenced from the root instructions file. Not edited by hand. |

State is dynamic: never assume a fixed list of state files. Discover them by listing `state/`.

## Delta file

Path: `staging/delta-<yyyymmdd>-<hhmmss>.md`, e.g. `staging/delta-20261104-150500.md` (date, then time as hours, minutes, seconds, local time). Format of the frontmatter, shared by all skills that touch deltas:

```yaml
---
staging_id: "STG-20260929-01"      # STG-<yyyymmdd>-<nn>, nn = sequence within the day
version: v2                        # revision counter: starts at v1, +1 on every user refinement request
source_id: "S1"                    # `id` of the source in state/sources.yaml
source_uri: "https://..."          # `url` of the source in state/sources.yaml
source_type: "GOOGLE_WORKSPACE"    # kind of source
source_title: "Capturing leads at exhibitions - Kickoff"
source_version: "2026-09-29"       # version/date of the source as ingested
detected_at: "2026-09-29T14:27:35+01:00"   # when the signal was ingested
committed_at: "2026-10-01T09:25:00+01:00"  # empty while DRAFT; set on commit
status: COMMITTED                  # DRAFT -> COMMITTED
---
```

Timestamps are ISO 8601 with local UTC offset.

Body, in this order: `## Summary`; one short prose section per touched state file, headed `## <state file name>` (dynamic, discovered from state, never a fixed list); `## Revision log`. The per-state sections describe the change at a high level and hold no actual changes or copied content. Approval is all-or-nothing: to drop an item, the user requests a refinement before reconcile.

## Source references

Every claim written to any file under `state/` must carry a reference to where it came from. The only exception is `state/sources.yaml`.

- **A registered source:** the source's id from `state/sources.yaml` in square brackets, e.g. `[S1]`. This is the preferred form.
- **Internal model knowledge:** `[MODEL]`, for anything not taken from a registered source (general knowledge, inference, or filling a gap). Never present it as sourced.
- **Several sources:** put each in its own brackets, e.g. `[S1][S3]`.
- **Placement:** at the end of the sentence, bullet or table row it supports. A claim without a reference is not allowed; add one or remove the claim.
- **Existing claims:** keep their references when editing. Changing a claim means re-checking its reference.

Only ids that exist in `state/sources.yaml` may be used. `[MODEL]` is the one reserved tag and is not registered there.

## Invariants

- **Provenance.** Every claim in state carries a reference (see "Source references"). A delta's `source_id` must exist in `state/sources.yaml`.
- **Only reconcile commits.** Only `reconcile-staging` runs `git commit`, and only after explicit user approval.
- **Surface conflicts.** If new information contradicts existing state, never pick a side silently. Flag it and ask the user.
- **Deltas never move.** A delta stays in `staging/` for good. A `COMMITTED` delta is never edited again.
- **Raw material is read-only.** New files may be added to `raw/`, but existing ones are never edited, overwritten or deleted.
- **Never overwrite or delete** workspace files you were not asked to touch.
- **Views never auto-compile.** Updating state never triggers compiling a view. Views compile only on explicit user request, and always read from `state/`.
- **Rules need sign-off.** Never add a learned rule to the workspace root instructions file (`CLAUDE.md` / `AGENTS.md`) without explicit user sign-off on the exact rule. The only exception is the rules-file reference line written by `init-knowledge-workspace`. Never invent a rule where the user gave no reason.
