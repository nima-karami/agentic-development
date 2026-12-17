#!/usr/bin/env python3
"""Module-level coupling and co-change clusters, from facts other extractors already wrote."""

from __future__ import annotations

import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _common as c  # noqa: E402

DESCRIPTION = """\
Roll a file-level edge list and a history.py co-change list up to modules. It reads two
facts files and nothing else: no git, no source, nothing written to the repository.

What it computes (choose with --sections):
  matrix    module -> module edge counts, split by edge kind, with the number of
            distinct files on each side. Test-only edges are kept in a separate matrix.
  modules   per module: files seen, internal edges, afferent (incoming) and efferent
            (outgoing) edges and module counts, instability = efferent / (afferent +
            efferent), internal share = internal / (internal + efferent). Ranked as
            repo percentiles. These rank; they are not limits.
  mutual    module pairs with edges in both directions, with both counts.
  hidden    cross-module file pairs that change together (from history.py) with no
            edge between the two files in either direction. `module_edge` says whether
            their modules are connected at all. A HYPOTHESIS signal for hidden
            coupling: read the pair before naming a shared concept.
  clusters  connected components of the co-change graph, built from the top
            --pair-pct percent of pairs by ratio (a relative cut, never a fixed
            ratio). A cluster spanning several modules is a set of files that behave
            as one unit across the module boundaries.

Inputs:
  --edges    JSON list, JSON object holding an `edges` list (top level or under
             `data`), or JSON lines. Each edge: `from` (path), `to` (path, or null for
             an external or unresolved target), optional `kind` (default "static"),
             optional `test_only` (default false).
  --history  the envelope history.py wrote with the cochange section.
  module = first --module-depth directory segments of the path, or --module-map:
  a JSON object {"path/prefix": "module-name"}, longest prefix wins.
"""

EXAMPLES = """\
  coupling.py --edges work/facts/graph.json --history work/facts/history.json --out work/facts/coupling.json
  coupling.py --edges edges.jsonl --history history.json --module-map modules.json --exclude "test/**"
  coupling.py --edges graph.json --sections matrix,modules,mutual --format text
"""

SECTIONS = ("matrix", "modules", "mutual", "hidden", "clusters")


def build_parser():
    p = c.make_parser("coupling.py", DESCRIPTION, EXAMPLES, with_repo=False)
    p.add_argument("--edges", required=True, metavar="FILE", help="file-level edge list (see Inputs)")
    p.add_argument("--history", metavar="FILE", help="history.py envelope with co-change pairs; needed for hidden and clusters")
    p.add_argument("--sections", default=",".join(SECTIONS), help=f"comma-separated subset of: {', '.join(SECTIONS)}")
    p.add_argument("--include", action="append", default=[], metavar="GLOB", help="keep only paths matching (repeatable)")
    p.add_argument("--exclude", action="append", default=[], metavar="GLOB", help="drop paths matching (repeatable)")
    p.add_argument("--module-depth", type=int, default=1, help="directory segments that name a module (default 1)")
    p.add_argument("--module-map", metavar="JSON", help='JSON object {"path/prefix": "module-name"}')
    p.add_argument("--min-shared", type=int, default=3, help="ignore co-change pairs with fewer shared commits (default 3)")
    p.add_argument("--pair-pct", type=float, default=10.0, help="top percent of co-change pairs by ratio that form clusters (default 10)")
    p.add_argument("--max-list", type=int, default=200, help="cap on each listed section (default 200)")
    return p


def load_edges(path: str) -> list[dict]:
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        raise c.InputError(f"cannot read {path}: {exc}")
    try:
        doc = json.loads(text)
    except json.JSONDecodeError:
        try:
            doc = [json.loads(line) for line in text.splitlines() if line.strip()]
        except json.JSONDecodeError as exc:
            raise c.InputError(f"{path} is neither JSON nor JSON lines: {exc}")
    if isinstance(doc, dict):
        doc = doc.get("edges") or (doc.get("data") or {}).get("edges")
    if not isinstance(doc, list) or not all(isinstance(e, dict) and "from" in e for e in doc):
        raise c.InputError(f"{path} holds no edge list", "expected objects with `from` and `to`; see --help")
    return doc


def load_module_map(path: str | None) -> list[tuple[str, str]]:
    if not path:
        return []
    doc = c.read_json(path)
    if not isinstance(doc, dict):
        raise c.InputError(f"{path} must be a JSON object of prefix -> module name")
    return sorted(((k.rstrip("/"), str(v)) for k, v in doc.items()), key=lambda kv: -len(kv[0]))


def module_of(path: str, depth: int, module_map: list[tuple[str, str]]) -> str:
    for prefix, name in module_map:
        if path == prefix or path.startswith(prefix + "/"):
            return name
    parts = path.split("/")
    return "/".join(parts[:depth]) if len(parts) > depth else (parts[0] if len(parts) > 1 else "(root)")


def percentile_ranks(values: dict[str, float]) -> dict[str, float]:
    ordered = sorted(values.values())
    n = len(ordered)
    return {k: round(100.0 * sum(1 for x in ordered if x <= v) / n, 1) for k, v in values.items()} if n else {}


def capped(rows: list, limit: int) -> dict:
    return {"total": len(rows), "shown": min(len(rows), limit), "truncated": max(0, len(rows) - limit), "rows": rows[:limit]}


def build(ns, env: c.Envelope) -> dict:
    sections = [s.strip() for s in ns.sections.split(",") if s.strip()]
    unknown = [s for s in sections if s not in SECTIONS]
    if unknown:
        raise c.UsageError(f"unknown section(s): {', '.join(unknown)}")
    if ns.module_depth < 1 or not 0 < ns.pair_pct <= 100:
        raise c.UsageError("--module-depth must be >= 1 and --pair-pct in (0, 100]")
    module_map = load_module_map(ns.module_map)

    def in_scope(path: str) -> bool:
        return bool(c.select_paths([path], ns.include, ns.exclude))

    def mod(path: str) -> str:
        return module_of(path, ns.module_depth, module_map)

    out: dict = {"sections_computed": sections,
                 "method": {"module": "longest --module-map prefix, else first --module-depth path segments",
                            "ranking": "percentiles within this repository; no absolute thresholds"}}

    # ---- edges
    raw = load_edges(ns.edges)
    skipped = collections.Counter()
    matrix: dict[tuple[str, str, str, bool], dict] = {}
    file_edges: set[tuple[str, str]] = set()
    files_by_module: dict[str, set] = collections.defaultdict(set)
    for e in raw:
        src, dst = e.get("from"), e.get("to")
        if not isinstance(dst, str) or not dst:
            skipped["external_or_unresolved"] += 1
            continue
        if not in_scope(src) or not in_scope(dst):
            skipped["out_of_scope"] += 1
            continue
        if src == dst:
            skipped["self"] += 1
            continue
        test_only = bool(e.get("test_only"))
        ms, md = mod(src), mod(dst)
        files_by_module[ms].add(src)
        files_by_module[md].add(dst)
        file_edges.add((src, dst))
        cell = matrix.setdefault((ms, md, str(e.get("kind") or "static"), test_only),
                                 {"edges": 0, "from_files": set(), "to_files": set()})
        cell["edges"] += 1
        cell["from_files"].add(src)
        cell["to_files"].add(dst)
    out["edges"] = {"read": len(raw), "used": sum(v["edges"] for v in matrix.values()), "skipped": dict(skipped)}
    if not matrix:
        env.warn("no in-scope internal edges; check --include/--exclude and the edge list's `to` paths")

    prod: collections.Counter = collections.Counter()
    for (ms, md, _kind, test_only), cell in matrix.items():
        if not test_only:
            prod[(ms, md)] += cell["edges"]

    if "matrix" in sections:
        rows = [{"from": ms, "to": md, "kind": kind, "test_only": t, "edges": cell["edges"],
                 "from_files": len(cell["from_files"]), "to_files": len(cell["to_files"])}
                for (ms, md, kind, t), cell in matrix.items()]
        rows.sort(key=lambda r: (r["test_only"], -r["edges"], r["from"], r["to"], r["kind"]))
        out["matrix"] = capped(rows, max(ns.max_list, len([r for r in rows if r["from"] != r["to"]])))

    if "modules" in sections:
        rows = {}
        for m in files_by_module:
            internal = prod.get((m, m), 0)
            eff = sum(n for (a, b), n in prod.items() if a == m and b != m)
            aff = sum(n for (a, b), n in prod.items() if b == m and a != m)
            rows[m] = {"module": m, "files": len(files_by_module[m]), "internal_edges": internal,
                       "efferent_edges": eff, "afferent_edges": aff,
                       "efferent_modules": len({b for (a, b) in prod if a == m and b != m}),
                       "afferent_modules": len({a for (a, b) in prod if b == m and a != m}),
                       "instability": round(eff / (aff + eff), 3) if aff + eff else None,
                       "internal_share": round(internal / (internal + eff), 3) if internal + eff else None}
        for key in ("afferent_edges", "efferent_edges"):
            ranks = percentile_ranks({m: r[key] for m, r in rows.items()})
            for m, r in rows.items():
                r[key + "_percentile"] = ranks[m]
        out["modules"] = sorted(rows.values(), key=lambda r: (-(r["afferent_edges"] + r["efferent_edges"]), r["module"]))

    if "mutual" in sections:
        rows = [{"a": a, "b": b, "a_to_b": n, "b_to_a": prod[(b, a)]}
                for (a, b), n in prod.items() if a < b and prod.get((b, a))]
        rows.sort(key=lambda r: (-min(r["a_to_b"], r["b_to_a"]), r["a"], r["b"]))
        out["mutual"] = capped(rows, ns.max_list)

    # ---- co-change
    if "hidden" in sections or "clusters" in sections:
        if not ns.history:
            raise c.UsageError("sections hidden and clusters need --history")
        hist = c.read_json(ns.history)
        pairs = (((hist.get("data") or hist).get("cochange_files")) or {}).get("pairs")
        if not isinstance(pairs, list):
            raise c.InputError(f"{ns.history} has no data.cochange_files.pairs", "rerun history.py with the cochange section")
        truncated = ((hist.get("data") or hist).get("cochange_files") or {}).get("truncated")
        if truncated:
            env.warn(f"history co-change list was truncated by {truncated} pairs; clusters are a lower bound")
        pairs = [p for p in pairs if p.get("shared", 0) >= ns.min_shared and in_scope(p["a"]) and in_scope(p["b"])]
        out["cochange_pairs_used"] = len(pairs)
        module_linked = {(a, b) for (a, b) in prod} | {(b, a) for (a, b) in prod}

        if "hidden" in sections:
            rows = []
            for p in pairs:
                a, b = p["a"], p["b"]
                if mod(a) == mod(b) or (a, b) in file_edges or (b, a) in file_edges:
                    continue
                rows.append({"a": a, "b": b, "module_a": mod(a), "module_b": mod(b), "shared": p["shared"],
                             "ratio": p["ratio"], "module_edge": (mod(a), mod(b)) in module_linked})
            rows.sort(key=lambda r: (-r["ratio"], -r["shared"], r["a"], r["b"]))
            out["hidden"] = capped(rows, ns.max_list)

        if "clusters" in sections:
            ranked = sorted(pairs, key=lambda p: (-p["ratio"], -p["shared"], p["a"], p["b"]))
            keep = ranked[:max(1, round(len(ranked) * ns.pair_pct / 100.0))] if ranked else []
            parent: dict[str, str] = {}

            def find(x: str) -> str:
                parent.setdefault(x, x)
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            for p in keep:
                parent[find(p["a"])] = find(p["b"])
            groups: dict[str, list] = collections.defaultdict(list)
            for f in list(parent):
                groups[find(f)].append(f)
            rows = []
            for members in groups.values():
                inside = [p for p in keep if find(p["a"]) == find(members[0])]
                mods = sorted({mod(f) for f in members})
                rows.append({"files": sorted(members), "size": len(members), "modules": mods,
                             "pairs": len(inside), "min_ratio": min(p["ratio"] for p in inside),
                             "shared_max": max(p["shared"] for p in inside)})
            rows.sort(key=lambda r: (-len(r["modules"]), -r["size"], r["files"][0]))
            out["clusters"] = dict(capped(rows, ns.max_list), pair_pct=ns.pair_pct, pairs_kept=len(keep),
                                   ratio_cutoff=keep[-1]["ratio"] if keep else None)
    return out


def text_summary(data: dict) -> str:
    lines = [f"edges used {data['edges']['used']} of {data['edges']['read']} (skipped {data['edges']['skipped']})"]
    for r in (data.get("modules") or [])[:15]:
        lines.append(f"  {r['module']:<28} files {r['files']:>5}  in {r['afferent_edges']:>5}  out {r['efferent_edges']:>5}"
                     f"  instability {r['instability']}  internal share {r['internal_share']}")
    for r in (data.get("mutual") or {}).get("rows", [])[:10]:
        lines.append(f"  mutual {r['a']} <-> {r['b']}: {r['a_to_b']} / {r['b_to_a']}")
    if "hidden" in data:
        lines.append(f"hidden co-change pairs (no file edge): {data['hidden']['total']}")
    if "clusters" in data:
        multi = [r for r in data["clusters"]["rows"] if len(r["modules"]) > 1]
        lines.append(f"co-change clusters: {data['clusters']['total']} ({len(multi)} shown span several modules; "
                     f"ratio cutoff {data['clusters']['ratio_cutoff']})")
    return "\n".join(lines)


def main(argv=None) -> int:
    ns = build_parser().parse_args(argv)
    c.set_verbosity(ns.verbose)
    env = c.Envelope(tool="coupling.py", args=c.args_dict(ns))
    env.data = build(ns, env)
    c.write_output(env, ns, text_summary)
    return c.EXIT_OK


if __name__ == "__main__":
    c.run_main(main)
