#!/usr/bin/env python3
"""Card check: fixed rules over a batch's lane cards. No judgment, no model.

Usage: card_check.py <batch-dir> [--contracts PATH ...]
Reads <batch-dir>/cards/*.md front matter. Prints violations and the build waves.
Exit 0: clean. Exit 1: violations (fix the cards, never the rules). Exit 2: bad input.
"""
import argparse
import fnmatch
import pathlib
import sys

import yaml

GLOB_CHARS = set("*?[")


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"{path}: no front matter")
    _, fm, _ = text.split("---", 2)
    return yaml.safe_load(fm) or {}


def norm(p):
    return p.strip().lstrip("./")


def overlaps(a, b):
    """Exact, directory-prefix or glob overlap. Uncertain counts as overlap (serialize)."""
    a, b = norm(a), norm(b)
    if a == b:
        return True
    for x, y in ((a, b), (b, a)):
        if x.endswith("/") and y.startswith(x):
            return True
        if GLOB_CHARS & set(x) and fnmatch.fnmatch(y, x):
            return True
    if GLOB_CHARS & set(a) and GLOB_CHARS & set(b):
        return True  # two globs: cannot prove disjoint, so serialize
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("batch")
    ap.add_argument("--contracts", nargs="*", default=[])
    args = ap.parse_args()

    card_dir = pathlib.Path(args.batch) / "cards"
    files = sorted(card_dir.glob("*.md"))
    if not files:
        print(f"no cards in {card_dir}", file=sys.stderr)
        return 2
    cards = {}
    for f in files:
        try:
            fm = front_matter(f)
        except ValueError as e:
            print(e, file=sys.stderr)
            return 2
        cid = fm.get("id") or f.stem
        fm.setdefault("owns", [])
        fm.setdefault("touches", [])
        fm["after"] = list(fm.get("after") or [])
        cards[cid] = fm

    v = []
    ids = list(cards)
    # Rule 1: one owner per path.
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            for pa in cards[a]["owns"]:
                for pb in cards[b]["owns"]:
                    if overlaps(pa, pb):
                        v.append(f"{a} and {b} both own {pa} / {pb}: give the path one owner")
    # Rules 2-3: touching another card's files means running after it.
    for cid, c in cards.items():
        for t in c["touches"]:
            owners = [o for o in ids if o != cid and any(overlaps(t, p) for p in cards[o]["owns"])]
            if not owners and not any(overlaps(t, k) for k in args.contracts):
                v.append(f"{cid} touches {t}, which no card owns: give it an owner")
            for o in owners:
                if o not in c["after"]:
                    v.append(f"{cid} touches {t} owned by {o}: add 'after: [{o}]'")
        for dep in c["after"]:
            if dep not in cards:
                v.append(f"{cid} is after unknown lane {dep}")
    # Rule 4: contracts and wide cards need a file map and signatures first.
    for cid, c in cards.items():
        width = len(c["owns"]) + len(c["touches"])
        if (c.get("adds_contract") or width >= 3) and not c.get("signatures"):
            why = "adds a contract" if c.get("adds_contract") else f"touches {width} files"
            v.append(f"{cid} {why}: add a file map and signatures (signatures: <anchor>|inline)")
        if not c.get("check"):
            v.append(f"{cid} has no named check")
        if c.get("tier") not in ("hard", "medium", "easy"):
            v.append(f"{cid} tier must be hard, medium or easy")

    # Waves: topological layers over after:.
    waves, placed = [], set()
    while len(placed) < len(cards):
        layer = [c for c in ids if c not in placed and all(d in placed or d not in cards for d in cards[c]["after"])]
        if not layer:
            v.append("cycle in after: among " + ", ".join(c for c in ids if c not in placed))
            break
        waves.append(layer)
        placed.update(layer)

    for line in v:
        print("VIOLATION:", line)
    for n, layer in enumerate(waves, 1):
        print(f"WAVE {n}: {', '.join(layer)}")
    serial = [c for c in ids if cards[c]["after"]]
    planned = [c for c in ids if cards[c].get("signatures")]
    print(f"LANES: {len(cards)}  WAVES: {len(waves)}  SERIAL: {', '.join(serial) or 'none'}  "
          f"PLANNED: {', '.join(planned) or 'none'}  VIOLATIONS: {len(v)}")
    return 1 if v else 0


if __name__ == "__main__":
    sys.exit(main())
