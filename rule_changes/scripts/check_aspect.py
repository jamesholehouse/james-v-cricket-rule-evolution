"""
check_aspect.py - validate an aspect-tree dataset and compute its tree metrics.

    .venv/bin/python rule_changes/scripts/check_aspect.py rule_changes/data/aspects/<aspect> [--json out.json]

Files in the aspect folder (see rule_changes/ASPECT_TREES_SPEC.md):
  nodes.csv, tree_by_edition.csv, changes.csv, links.csv (optional)
Checks: required columns; every quote exists (after normalisation) in that edition's processed text; each edition's tree has exactly one root,
every parent is present in the same edition, no cycles, concept nodes have a present provision descendant; changes refer to known nodes and
editions. Prints PROBLEMS (must be 0) and per-edition metrics: nodes, leaves, depth, branching-factor distribution (children per internal node).
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

csv.field_size_limit(sys.maxsize)
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "rule_changes/data"
NODE_COLS = ["node_id", "label", "kind", "first_edition", "last_edition", "description"]
TREE_COLS = ["edition", "node_id", "parent_id", "printed_location", "quote", "status"]
CHG_COLS = ["change_id", "edition_from", "edition_to", "node_id", "change_type", "what_changed", "practical_effect", "effect_basis", "confidence", "evidence", "event_ids", "notes"]
KINDS = {"root", "concept", "provision"}
STATUS = {"new", "unchanged", "modified", "moved", "reparented"}
CTYPES = {"add", "remove", "modify", "move", "reparent", "merge", "split"}
BASIS = {"stated", "inferred", "conjecture", "none"}
SOURCES = {r["id"] for f in [D / "evidence/sources.csv"] + sorted((D / "evidence").glob("new_sources_*.csv")) for r in csv.DictReader(open(f, encoding="utf-8"))}
EDITIONS = [int(r["year"]) for r in csv.DictReader(open(D / "editions.csv", encoding="utf-8"))]


def norm(t):
    t = t.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


_texts = {}


def text_of(y):
    if y not in _texts:
        f = ROOT / f"data/datasets/rule_texts/processed/{y}_processed.txt"
        _texts[y] = norm(open(f, encoding="utf-8").read()) if f.exists() else ""
    return _texts[y]


def rd(path, cols, required=True):
    if not path.exists():
        return [] if not required else None
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--json")
    a = ap.parse_args()
    F = Path(a.folder)
    prob = []
    nodes = rd(F / "nodes.csv", NODE_COLS)
    tree = rd(F / "tree_by_edition.csv", TREE_COLS)
    chg = rd(F / "changes.csv", CHG_COLS)
    if nodes is None or tree is None or chg is None:
        print("PROBLEM: missing nodes.csv / tree_by_edition.csv / changes.csv")
        sys.exit(1)
    for rows, cols, nm in ((nodes, NODE_COLS, "nodes.csv"), (tree, TREE_COLS, "tree_by_edition.csv"), (chg, CHG_COLS, "changes.csv")):
        for c in cols:
            if rows and c not in rows[0]:
                prob.append(f"{nm}: missing column {c}")
    nid = {n["node_id"]: n for n in nodes}
    if len(nid) != len(nodes):
        prob.append("nodes.csv: duplicate node_id")
    roots = [n for n in nodes if n["kind"] == "root"]
    if len(roots) != 1:
        prob.append(f"nodes.csv: expected exactly one root, found {len(roots)}")
    for n in nodes:
        if n["kind"] not in KINDS:
            prob.append(f"node {n['node_id']}: bad kind {n['kind']}")
    by_ed = defaultdict(dict)
    for r in tree:
        try:
            y = int(r["edition"])
        except ValueError:
            prob.append(f"tree: bad edition {r['edition']}")
            continue
        if y not in EDITIONS:
            prob.append(f"tree: unknown edition {y}")
        if r["node_id"] not in nid:
            prob.append(f"tree {y}: unknown node {r['node_id']}")
            continue
        if r["node_id"] in by_ed[y]:
            prob.append(f"tree {y}: node {r['node_id']} listed twice")
        by_ed[y][r["node_id"]] = r
        if r["status"] not in STATUS:
            prob.append(f"tree {y} {r['node_id']}: bad status {r['status']}")
        k = nid[r["node_id"]]["kind"]
        if k == "provision":
            q = r["quote"].strip()
            if not q:
                prob.append(f"tree {y} {r['node_id']}: provision without quote")
            else:
                for frag in re.split(r"\s*(?:\.\.\.|…)\s*", q):
                    if frag.strip() and norm(frag) not in text_of(y):
                        prob.append(f"tree {y} {r['node_id']}: quote fragment not found in {y} text: '{frag[:60]}'")
    metrics = {}
    for y in sorted(by_ed):
        rows = by_ed[y]
        rts = [k for k, r in rows.items() if nid[k]["kind"] == "root"]
        if len(rts) != 1:
            prob.append(f"tree {y}: {len(rts)} roots present")
            continue
        kids = defaultdict(list)
        for k, r in rows.items():
            if nid[k]["kind"] == "root":
                continue
            p = r["parent_id"]
            if p not in rows:
                prob.append(f"tree {y}: parent {p} of {k} not present in {y}")
                continue
            kids[p].append(k)
        depth = {rts[0]: 0}
        stack = [rts[0]]
        seen = {rts[0]}
        while stack:
            u = stack.pop()
            for c in kids.get(u, []):
                if c in seen:
                    prob.append(f"tree {y}: cycle at {c}")
                    continue
                seen.add(c)
                depth[c] = depth[u] + 1
                stack.append(c)
        unreachable = set(rows) - seen
        if unreachable:
            prob.append(f"tree {y}: nodes not reachable from the root: {sorted(unreachable)[:5]}")
        for k in rows:
            if nid[k]["kind"] == "concept":
                st = [k]
                found = False
                while st and not found:
                    u = st.pop()
                    for c in kids.get(u, []):
                        if nid[c]["kind"] == "provision":
                            found = True
                        st.append(c)
                if not found:
                    prob.append(f"tree {y}: concept {k} has no provision below it")
        bf = Counter(len(v) for v in kids.values())
        provs = sum(1 for k in rows if nid[k]["kind"] == "provision")
        metrics[y] = dict(nodes=len(rows), provisions=provs, leaves=sum(1 for k in rows if k not in kids), internal=len(kids),
                          depth=max(depth.values()) if depth else 0, branching=dict(sorted(bf.items())),
                          mean_branching=round(sum(len(v) for v in kids.values()) / max(1, len(kids)), 2),
                          locations=len({r["printed_location"] for k, r in rows.items() if nid[k]["kind"] == "provision"}))
    for r in chg:
        for c in ("edition_from", "edition_to"):
            try:
                if int(r[c]) not in EDITIONS:
                    prob.append(f"changes {r['change_id']}: unknown edition {r[c]}")
            except ValueError:
                prob.append(f"changes {r['change_id']}: bad {c}")
        if r["node_id"] not in nid:
            prob.append(f"changes {r['change_id']}: unknown node {r['node_id']}")
        if r["change_type"] not in CTYPES:
            prob.append(f"changes {r['change_id']}: bad change_type {r['change_type']}")
        if r["effect_basis"] not in BASIS:
            prob.append(f"changes {r['change_id']}: bad effect_basis {r['effect_basis']}")
        if r["effect_basis"] in ("stated", "inferred", "conjecture") and not r["evidence"].strip():
            prob.append(f"changes {r['change_id']}: practical effect with basis {r['effect_basis']} but no evidence")
        for sid in re.findall(r"\bS\d+(?:-\d+)?\b", r["evidence"]):
            if sid not in SOURCES:
                prob.append(f"changes {r['change_id']}: unknown source id {sid}")
    # every non-first presence of a provision should be explained by a change when its status is not 'unchanged'
    out = dict(problems=prob, metrics=metrics, n_nodes=len(nodes), n_changes=len(chg))
    print(f"{F.name}: {len(nodes)} nodes, {len(by_ed)} editions with a tree, {len(chg)} changes")
    print(f"PROBLEMS: {len(prob)}")
    for p in prob[:80]:
        print("  -", p)
    for y, m in metrics.items():
        print(f"  {y}: nodes {m['nodes']} (provisions {m['provisions']}), depth {m['depth']}, mean branching {m['mean_branching']}, branching {m['branching']}")
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
