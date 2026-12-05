#!/usr/bin/env python3
"""Compile views/knowledge-graph/knowledge-graph.html from the workspace.

Generic: assumes no particular state files, id prefixes or field names. Run from anywhere:
    python3 views/knowledge-graph/build_graph.py

Nodes
  - every source in state/sources.yaml (+ [MODEL] if any claim uses it)
  - every state entity:
      * YAML: any dict inside a list that has an `id` (id-bearing), or, failing that, a `name`/`title`
        (synthetic id `<list-key>:<slug>`)
      * Markdown: table rows whose first cell is an id; list items / headings that start with an id
Edges
  - sourced-by   entity -> source, from [S<n>] / [MODEL] tags in any field
  - <field>      a field (YAML key or table column) whose value is only ids, e.g. parent, depends_on
  - references   ids mentioned inside free text
  - mentions     entity name appears in another entity's text (hidden by default, can be noisy)
Reads only state/ (never raw/ or staging/). Writes only knowledge-graph.html next to this script.
"""
import json, re, sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # views/<name>/ -> workspace root
STATE = ROOT / "state"

ID_RE = re.compile(r"\b([A-Z][A-Z0-9]{1,5})-(\d{1,4})\b")
SKIP_FILES = {"CLAUDE.md", "AGENTS.md", "sources.yaml"}
LABEL_KEYS = ["name", "title", "label", "summary", "description"]
PALETTE = ["#58a6ff", "#3fb950", "#db61a2", "#f0883e", "#d2a8ff", "#39c5cf", "#ff7b72", "#e3b341",
           "#7ee787", "#ffa657", "#a5d6ff", "#ff9bce", "#b1bac4", "#79c0ff"]
FIXED_TYPES = {"SOURCE": ("Source", "#f2cc60")}
KIND_COLORS = {"sourced-by": "#f2cc6055", "references": "#8b949e88", "mentions": "#8b949e44"}
HIDDEN_KINDS = ["sourced-by", "mentions"]

nodes: dict[str, dict] = {}
edges: dict[tuple, dict] = {}
types: dict[str, dict] = {}   # type key -> {name, color}
pending: list[tuple] = []     # (node id, field text, edge kind)
named: dict[str, str] = {}    # entity name -> node id (for "mentions")
known_sources: set[str] = set()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-") or "x"


def trunc(s, n=90):
    s = re.sub(r"\s+", " ", str(s)).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def flat(v):
    if isinstance(v, (list, tuple)):
        return ", ".join(flat(x) for x in v)
    if isinstance(v, dict):
        return ", ".join(f"{k}: {flat(x)}" for k, x in v.items())
    return "" if v is None else str(v)


def humanize(s):
    s = re.sub(r"^\d+(\.\d+)*\.?\s*", "", str(s)).replace("_", " ").replace("-", " ").strip()
    return s[:1].upper() + s[1:]


def register_type(key, name):
    first = name.split(" ", 1)
    if first[0].lower().rstrip("s") == key.lower():  # acronym: "Ux features" -> "UX features"
        name = key + ("s" if first[0].lower().endswith("s") else "") + (" " + first[1] if len(first) > 1 else "")
    if key not in types:
        types[key] = {"name": name, "color": PALETTE[len(types) % len(PALETTE)]}


def add_node(nid, ttype, label, short, group, detail, **extra):
    nodes[nid] = dict(id=nid, type=ttype, label=label, short=short, group=group, detail=detail, **extra)


def tags_in(text):
    return [t for t in re.findall(r"\[([^\[\]]+)\]", text) if t in known_sources or t == "MODEL"]


def classify(field, text):
    """-> list of (kind, targets) for one field/column value."""
    tags = tags_in(text)
    ids = ["-".join(m) for m in ID_RE.findall(text)]
    out = []
    if tags:
        out.append(("sourced-by", tags))
    if ids:
        residue = ID_RE.sub("", text)
        residue = re.sub(r"\[[^\]]*\]", "", residue)
        residue = re.sub(r"[\s,;()\"'/&+]|\b(and|or|none|n/a|tbd)\b", "", residue, flags=re.I)
        out.append((slug(field) if not residue else "references", ids))
    return out


def add_fields(nid, fields):
    for k, v in fields.items():
        if k == "id":
            continue
        pending.append((nid, k, flat(v)))


# ---------------------------------------------------------------- sources
src_path = STATE / "sources.yaml"
src_data = (yaml.safe_load(src_path.read_text()) or {}) if src_path.exists() else {}
for s in src_data.get("sources") or []:
    if isinstance(s, dict) and s.get("id"):
        known_sources.add(str(s["id"]))
for s in src_data.get("sources") or []:
    if isinstance(s, dict) and s.get("id"):
        sid = str(s["id"])
        add_node(sid, "SOURCE", trunc(str(s.get("url", sid)).split("/")[-1], 50), sid, "sources",
                 {k: flat(v) for k, v in s.items()}, tier=s.get("authority_tier"))


# ---------------------------------------------------------------- state: yaml
def walk_yaml(obj, key, group, fname):
    if isinstance(obj, dict):
        for k, v in obj.items():
            walk_yaml(v, str(k), group, fname)
    elif isinstance(obj, list):
        for it in obj:
            if not isinstance(it, dict):
                continue
            if it.get("id") is not None:
                nid = str(it["id"])
                m = ID_RE.fullmatch(nid)
                tkey = m.group(1) if m else slug(key)
                short = nid
            elif it.get("name") or it.get("title"):
                nid = f"{slug(key)}:{slug(it.get('name') or it.get('title'))}"
                tkey, short = slug(key), None
            else:
                walk_yaml(it, key, group, fname)
                continue
            if nid in nodes:
                continue
            label = next((flat(it[k]) for k in LABEL_KEYS if it.get(k)), None) \
                or next((flat(v) for v in it.values() if isinstance(v, str) and len(v) > 3 and not tags_in(v)), nid)
            register_type(tkey, humanize(key))
            add_node(nid, tkey, trunc(label), short or trunc(label, 24), group, {k: flat(v) for k, v in it.items()})
            add_fields(nid, it)
            if it.get("name") and len(str(it["name"])) >= 4 and re.search(r"[A-Z]", str(it["name"])):
                named.setdefault(str(it["name"]), nid)


# ---------------------------------------------------------------- state: markdown
ENTRY_RE = re.compile(r"^(?:#{1,6}\s+|[-*]\s+)\**\[?([A-Z][A-Z0-9]{1,5}-\d{1,4})\]?\**\s*[:\-–—.]?\s*(.*)$")


FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def parse_frontmatter(text, group):
    """If the file opens with YAML frontmatter holding an id, register it as an entity. Return the body."""
    m = FM_RE.match(text)
    if not m:
        return text
    data = yaml.safe_load(m.group(1)) or {}
    nid = str(data.get("id", ""))
    pm = ID_RE.fullmatch(nid)
    if isinstance(data, dict) and pm and nid not in nodes:
        label = flat(data.get("name") or nid)
        register_type(pm.group(1), humanize(group))
        add_node(nid, pm.group(1), trunc(label), nid, group,
                 {k: flat(v) for k, v in data.items() if v not in (None, [], "")})
        # a `sources` list becomes [S1][S2] tags so it yields sourced-by edges
        add_fields(nid, {k: ("".join(f"[{s}]" for s in v) if k == "sources" and isinstance(v, list) else v)
                         for k, v in data.items() if k not in ("id", "name", "type")})
        if len(label) >= 4 and re.search(r"[A-Z]", label):
            named.setdefault(label, nid)
    return text[m.end():]


def parse_md(text, group):
    text = parse_frontmatter(text, group)
    heading, header, prev_cells = "", None, None
    lines = text.splitlines()
    for i, line in enumerate(lines):
        h = re.match(r"^#{1,6}\s+(.*)", line)
        if h and not ENTRY_RE.match(line):
            heading = h.group(1).strip()
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?\s*$", lines[i + 1]):
                header = cells
                continue
            if re.match(r"^[\s:|-]+$", line):
                continue
            m = ID_RE.fullmatch(cells[0]) if cells else None
            if m and header:
                nid = cells[0]
                fields = dict(zip(header, cells))
                if nid in nodes:  # defined elsewhere: keep that definition, just record this row's links
                    add_fields(nid, {k: v for k, v in fields.items() if k})
                    continue
                label = cells[1] if len(cells) > 1 else nid
                register_type(m.group(1), humanize(heading) or m.group(1))
                add_node(nid, m.group(1), trunc(label), nid, group, {k: v for k, v in fields.items() if k and v})
                add_fields(nid, {k: v for k, v in fields.items() if k})
            continue
        header = None if not line.startswith("|") else header
        m = ENTRY_RE.match(line)
        if m:
            nid, rest = m.group(1), m.group(2)
            # body: for a heading, everything up to the next heading; for a list item, its indented continuation lines
            is_heading = line.lstrip().startswith("#")
            for nxt in lines[i + 1:]:
                if re.match(r"^#{1,6}\s", nxt) or (not is_heading and not re.match(r"^\s+\S", nxt)):
                    break
                if is_heading and ENTRY_RE.match(nxt):
                    break
                rest += " " + nxt.strip()
            rest = rest.strip()
            pm = ID_RE.fullmatch(nid)
            if nid in nodes:
                add_fields(nid, {"text": rest})
            else:
                register_type(pm.group(1), humanize(heading) or pm.group(1))
                add_node(nid, pm.group(1), trunc(rest or nid), nid, group, {"text": rest})
                add_fields(nid, {"text": rest})


if STATE.exists():
    # YAML first: it holds the definitions. Markdown rows for an id already defined only add links.
    files = [f for f in sorted(STATE.rglob("*")) if f.is_file() and f.name not in SKIP_FILES
             and f.suffix in (".yaml", ".yml", ".md")]
    for f in sorted(files, key=lambda f: f.suffix == ".md"):
        group = f.relative_to(STATE).parts[0]
        try:
            if f.suffix == ".md":
                parse_md(f.read_text(), group)
            else:
                walk_yaml(yaml.safe_load(f.read_text()), f.stem, group, f.name)
        except Exception as e:  # one bad file must not kill the view
            print(f"warning: skipped {f.relative_to(ROOT)}: {e}", file=sys.stderr)

# ---------------------------------------------------------------- edges
if any("MODEL" in tags_in(t) for _, _, t in pending):
    add_node("MODEL", "SOURCE", "Internal model knowledge (unsourced)", "MODEL", "sources",
             {"note": "Claims tagged [MODEL] do not come from a registered source"}, tier="none")


def add_edge(a, b, kind):
    if a != b and a in nodes and b in nodes:
        edges.setdefault((a, b, kind), dict(source=a, target=b, kind=kind))


for nid, field, text in pending:
    for kind, targets in classify(field, text):
        for t in targets:
            add_edge(nid, t, kind)

# name mentions between entities (only where no other link exists yet)
if named:
    names_re = re.compile(r"(?<![\w-])(" + "|".join(re.escape(n) for n in sorted(named, key=len, reverse=True)) + r")(?![\w-])")
    linked = {frozenset((e["source"], e["target"])) for e in edges.values()}
    for nid, n in list(nodes.items()):
        if n["type"] == "SOURCE":
            continue
        text = " ".join(f"{k}: {v}" for k, v in n["detail"].items() if k not in ("id", "name"))
        for name in set(names_re.findall(text)):
            tgt = named[name]
            if tgt != nid and frozenset((nid, tgt)) not in linked:
                add_edge(nid, tgt, "mentions")
                linked.add(frozenset((nid, tgt)))

# ---------------------------------------------------------------- output
deg = dict.fromkeys(nodes, 0)
for e in edges.values():
    deg[e["source"]] += 1
    deg[e["target"]] += 1
for n in nodes.values():
    n["degree"] = deg[n["id"]]

for k, (name, color) in FIXED_TYPES.items():
    types[k] = {"name": name, "color": color}
kinds = sorted({e["kind"] for e in edges.values()})
kind_colors = dict(KIND_COLORS)
for i, k in enumerate(k for k in kinds if k not in kind_colors):
    kind_colors[k] = PALETTE[(i + 3) % len(PALETTE)] + "aa"
used = {n["type"] for n in nodes.values()}
graph = dict(nodes=list(nodes.values()), links=list(edges.values()),
             types={k: v for k, v in types.items() if k in used},
             kindColors=kind_colors, hiddenKinds=[k for k in HIDDEN_KINDS if k in kinds])

template = (HERE / "template.html").read_text()
html = template.replace("/*__DATA__*/null", json.dumps(graph, ensure_ascii=False).replace("</", "<\\/"))
out = HERE / "knowledge-graph.html"
out.write_text(html)
counts = {}
for n in nodes.values():
    counts[n["type"]] = counts.get(n["type"], 0) + 1
print(f"{len(nodes)} nodes, {len(edges)} links -> {out}")
print(", ".join(f"{types[k]['name']} ({k}): {c}" for k, c in sorted(counts.items())))
