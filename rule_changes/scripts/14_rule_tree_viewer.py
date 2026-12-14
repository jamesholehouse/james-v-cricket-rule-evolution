"""14_rule_tree_viewer.py <outdir> - data for the labelled rule-tree viewer (review_app/trees.html).
Writes <outdir>/data.json and copies the page to <outdir>/index.html.  For each aspect: the tree at every edition in which something changed,
the change rows (what changed, practical effect, basis, evidence) and, for 'why', the cause labels of the linked change events."""
import json, shutil, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
read = lambda p: pd.read_csv(p, dtype=str, keep_default_na=False)
ev = read(ROOT / "data/categories/event_labels_all.csv").drop_duplicates("event_id").set_index("event_id")
src = {}
for p in [ROOT / "data/evidence/sources.csv", *sorted((ROOT / "data/evidence").glob("new_sources_*.csv"))]:
    for r in read(p).itertuples():
        src[r.id] = r.title
UNREL = {"lbw": [1806, 1809, 1830], "noball": [1806, 1809, 1828, 1830, 1835, 1857], "followon": [1857, 1884, 1890, 1900],
         "wide": [1806, 1809, 1828, 1830, 1835, 1857], "declare": [1890, 1900]}
data = {"sources": src, "events": {}, "aspects": []}
for a, name in [("lbw", "L.B.W."), ("noball", "No-ball"), ("followon", "Follow-on"), ("wide", "Wide ball"), ("declare", "Declaration")]:
    d = ROOT / "data/aspects" / a
    n, t, c = read(d / "nodes.csv"), read(d / "tree_by_edition.csv"), read(d / "changes.csv")
    eds = sorted(set(c.edition_to.astype(int)) | {int(t.edition.astype(int).min())})
    trees = {e: [[r.node_id, r.parent_id, r.status, r.printed_location, r.quote] for r in t[t.edition == str(e)].itertuples()] for e in eds}
    changes = []
    for r in c.itertuples():
        ids = [x.strip() for x in r.event_ids.split(";") if x.strip() in ev.index]
        for i in ids:
            x = ev.loc[i]
            data["events"][i] = [x["driver"], x["driver_subtype"], x["basis"], x["rationale"]]
        changes.append([int(r.edition_to), r.node_id, r.change_type, r.what_changed, r.practical_effect, r.effect_basis, r.evidence, ids, r.notes])
    data["aspects"].append({"id": a, "name": name, "unreliable": UNREL[a], "editions": eds, "trees": trees, "changes": changes,
                            "nodes": {r.node_id: [r.label, r.kind, r.description] for r in n.itertuples()}})
    print(a, "editions with change:", len(eds), "change rows:", len(changes))
json.dump(data, open(out / "data.json", "w"), ensure_ascii=False, separators=(",", ":"))
shutil.copy(ROOT / "review_app/trees.html", out / "index.html")
