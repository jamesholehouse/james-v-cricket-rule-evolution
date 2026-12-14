"""Rebuild the list of events whose cause is stated by a registered source.

Reads  rule_changes/data/categories/event_labels_all.csv  (rows with basis == 'stated')
Writes rule_changes/data/final/stated_cause_changes.csv   (table)
       rule_changes/STATED_CAUSES.md                       (readable list, grouped by driver)

Replaces the older files, which came from the one-off G2 source check and used the v0.4 categories
(archived in rule_changes/legacy_v0.4/). Run from the repo root:
    .venv/bin/python rule_changes/scripts/18_stated_causes.py
"""
import csv
from collections import Counter, OrderedDict

SRC = "rule_changes/data/categories/event_labels_all.csv"
OUT_CSV = "rule_changes/data/final/stated_cause_changes.csv"
OUT_MD = "rule_changes/STATED_CAUSES.md"

rows = [r for r in csv.DictReader(open(SRC, newline="")) if r["basis"] == "stated"]
rows.sort(key=lambda r: (r["pair"], r["event_id"]))

cols = ["event_id", "pair", "form", "driver", "driver_subtype", "driver_secondary", "driver_secondary_subtype",
        "origin", "confidence", "what_changed", "rationale", "evidence", "date_evidence", "axes_label_source", "review_status"]
with open(OUT_CSV, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)

GROUPS = OrderedDict([
    ("A", ("Causal drivers (on_field_play, economic, external)", ("on_field_play", "economic", "external"))),
    ("B", ("Rule interaction (a provision following or reconciling another)", ("rule_interaction",))),
    ("C", ("Editorial with a stated purpose", ("editorial",))),
    ("D", ("Other (driver unknown for the primary change; the stated cause belongs to a secondary component)", ("unknown", "N/A"))),
])
n = Counter()
for r in rows:
    for k, (_, ds) in GROUPS.items():
        if r["driver"] in ds:
            n[k] += 1

def clip(s, k):
    s = " ".join((s or "").split())
    return s if len(s) <= k else s[: k - 1].rstrip() + "…"

lines = ["# Rule changes with a stated cause", "",
         "Events whose label has basis `stated` (a registered source states the cause of *this* change, not just the aim of a revision), "
         f"built from the labels by `scripts/18_stated_causes.py`. {len(rows)} events: "
         + ", ".join(f"{n[k]} {GROUPS[k][0].split(' (')[0].lower()}" for k in GROUPS) + ". "
         "Unreviewed by a human unless `axes_label_source` starts with `owner`. Table: `data/final/stated_cause_changes.csv`. "
         "Taxonomy v1.0; the old v0.4 version of this list is in `legacy_v0.4/stated_cause_changes.csv`.", ""]
for k, (title, ds) in GROUPS.items():
    sel = [r for r in rows if r["driver"] in ds]
    lines += ["", f"## {k}. {title} ({len(sel)})", ""]
    for r in sel:
        sub = r["driver_subtype"] + (f" + {r['driver_secondary']}/{r['driver_secondary_subtype']}" if r["driver_secondary"] else "")
        a, b = r["pair"].split("_")
        lines += [f"- **{a}→{b}** `{r['event_id']}` · {r['form']} · {r['driver']}/{sub} · origin {r['origin']} · {r['confidence']} · sources {r['evidence'].replace(';', ', ')}",
                  f"  - Change: {clip(r['what_changed'] or r['summary'], 220)}",
                  f"  - Why: {clip(r['rationale'], 320)}"]
open(OUT_MD, "w").write("\n".join(lines) + "\n")
print(len(rows), dict(n))
