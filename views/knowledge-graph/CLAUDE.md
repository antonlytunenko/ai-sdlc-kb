# Knowledge graph view: instructions

Follow `.universal-workbench/core-rules.md` first. This file adds rules specific to this view.

Interactive 2D graph of how sources and state entities connect. Works with any state: it assumes no particular state folders, id prefixes or field names.

- **Output:** `views/knowledge-graph/knowledge-graph.html`, one self-contained file (graph data inlined). The force-graph library loads from unpkg.com, so opening it needs internet.
- **Compile:** run `python3 views/knowledge-graph/build_graph.py` from the workspace root (needs Python 3 and PyYAML: `pip install pyyaml`). It overwrites only `knowledge-graph.html`. Do not write the graph by hand and do not edit the HTML; change `build_graph.py` or `template.html` only when the user asks.
- **Sourcing:** the script reads `state/` only (including `state/sources.yaml`). It never reads `raw/` or `staging/` and never edits anything outside this folder.
- **Nodes:** every source; every state entity. An entity is a Markdown file whose YAML frontmatter has an `id` (e.g. `PAT-1`; its other fields become edges, and a `sources` list becomes `sourced-by` edges), a YAML list item with an `id` (or, without one, a `name` / `title`), a Markdown table row whose first cell is an id, or a Markdown list item or heading that starts with an id.
- **Edges:** `sourced-by` (`[Sx]` / `[MODEL]` tags), one edge kind per field or column whose value is only ids (for example a `parent` or `depends_on` field), `references` (ids inside free text), `mentions` (an entity's name appears in another entity's text; hidden by default).
- **Report after compiling:** node and edge counts, and anything the script warned about. If it found no entities, say state is empty.
- **Known limits:** only what is written in state becomes a node or edge. Deltas are not shown. Entities that nothing references appear as isolated nodes.
