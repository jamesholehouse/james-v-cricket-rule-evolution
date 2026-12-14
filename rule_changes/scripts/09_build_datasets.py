"""
09_build_datasets.py
Build the two final datasets (rule_changes/data/final/):

  1. changes_all_records_labelled.csv   EVERY change record of every edition pair (1744-2019), each with its own label row.
     Records inside an event inherit the event's hand/mechanical label (label_level = event); records that the grouping step left
     out of every event (format, OCR noise, minor wording, cross-reference-only changes) get a mechanical record-level label from
     the token classifier (label_level = record_mechanical).
  2. substantive_changes.csv            one row per EVENT whose label is a substantive (non-semantic, non-artefact) change:
     substantive_change = 1 in event_labels_all.csv (not NOT_A_CHANGE, not SEMANTIC_WORDING, not a plain wording/terminology rewrite,
     not gender-neutral drafting).

Semantic-only rows (form = wording: re-wordings, terminology, gender-neutral drafting, cross-reference pointers) are kept in dataset 1
and flagged semantic_only = 1 so wording information is never lost, but are excluded from dataset 2.
Labels use the three axes of taxonomy v1.0 (form, driver, origin; schema/taxonomy_v1.json).

Run after run_pipeline.sh and 08_build_labels.py:  .venv/bin/python rule_changes/scripts/09_build_datasets.py
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "rule_changes/scripts"))
from _textclass import classify  # noqa: E402
import _taxonomy_v1 as T1  # noqa: E402

D = ROOT / "rule_changes/data"
OUT = D / "final"
LABELS = D / "categories/event_labels_all.csv"

PURE_XREF = re.compile(r"^\(\s*See\b[^)]*\)\.?$", re.I)
MECH = {   # classifier class -> (v0.4 category, subtype, semantic_only), translated to the v1.0 axes by axes()
    "format_only": ("NOT_A_CHANGE", "format_artefact", 0),
    "numbering_only": ("NOT_A_CHANGE", "format_artefact", 0),
    "ocr_noise": ("NOT_A_CHANGE", "ocr_noise", 0),
    "minor_wording": ("STRUCTURAL", "wording_only", 1),
    "xref_change": ("STRUCTURAL", "consequential", 0),
}


def axes(cat, sub, sem):
    """v0.4 (category, subtype) of a mechanical record label -> v1.0 fields. A bare cross-reference pointer (v0.4 STRUCTURAL/consequential,
    no rule text added or removed) is wording that follows another change: form wording, driver rule_interaction/consequential."""
    if (cat, sub) == ("STRUCTURAL", "consequential"):
        a = dict(form="wording", form_subtype="minor_rewording", driver="rule_interaction", driver_subtype="consequential", origin="endogenous_rulebook")
    else:
        a = T1.translate(cat, sub, "", "", "", sem)
    return {k: a[k] for k in ("form", "form_subtype", "driver", "driver_subtype", "origin")}


def case_punct_only(c):
    """Modify record whose text differs only in capitalisation, punctuation or spacing (never a rule change)."""
    f = lambda t: re.sub(r"[^a-z0-9]", "", (t or "").lower())
    o, n = c.get("old_text") or "", c.get("new_text") or ""
    return c["op"] == "modify" and o != n and f(o) == f(n)


def capitalisation_only(c):
    """Modify record whose two texts differ only in capitalisation (identical once lower-cased, whitespace collapsed).
    Dropped from both datasets (user decision 2026-10-28): capitalisation is never a change."""
    w = lambda t: re.sub(r"\s+", " ", t or "").strip()
    o, n = w(c.get("old_text")), w(c.get("new_text"))
    return c["op"] == "modify" and o != n and o.lower() == n.lower()


def record_label(c):
    if c["op"] == "renumber":
        return "RENUMBERING", "law_renumbered", "high", "derived", f"Law {c.get('law_from')} renumbered {c.get('law_to')} (text unchanged){' - ' + c['title_to'] if c.get('title_to') else ''}.", 0
    if c["op"] == "modify":
        cls = classify(c.get("old_text") or "", c.get("new_text") or "")[0]
        if cls in MECH:
            cat, sub, sem = MECH[cls]
            return cat, sub, "medium", "derived", f"Token-level classifier: {cls}.", sem
        return "UNCATEGORISED", "no_cause_stated", "low", "none", "Substantive-looking record outside every event: needs a hand label.", 0
    txt = (c.get("old_text") or c.get("new_text") or "").strip()
    if c["op"] in ("add", "remove") and PURE_XREF.match(txt):
        return "STRUCTURAL", "consequential", "medium", "derived", f"Cross-reference pointer {c['op']}ed ('{txt[:60]}'); no rule text added or removed.", 0
    return "UNCATEGORISED", "no_cause_stated", "low", "none", f"{c['op']} record outside every event: needs a hand label.", 0


def load_verdicts():
    v = {}
    f = D / "review/verdicts.jsonl"
    if f.exists():
        for l in open(f, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                v[r["event_id"]] = r
    return v


def main():
    OUT.mkdir(exist_ok=True)
    renum = []   # synthetic Law-level rows for dataset 2
    verd = load_verdicts()
    lab = {r["event_id"]: r for r in csv.DictReader(open(LABELS))}
    cols = ["pair", "change_id", "op", "section", "law_from", "law_to", "granularity", "old_text", "new_text", "event_id", "label_level",
            "form", "form_subtype", "driver", "driver_subtype", "origin", "confidence", "basis", "what_changed_or_reason", "evidence", "semantic_only", "scope_change", "source_edition_issue", "substantive_change",
            "needs_hand_label"]
    n = Counter()
    with open(OUT / "changes_all_records_labelled.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for p in sorted((D / "changes").glob("*.jsonl"), key=lambda p: int(p.stem.split("_")[0])):
            ev_of = {}
            for l in open(D / "events" / p.name, encoding="utf-8"):
                e = json.loads(l)
                for cid in e["change_ids"]:
                    ev_of[cid] = e["event_id"]
            for l in open(p, encoding="utf-8"):
                c = json.loads(l)
                if capitalisation_only(c) or case_punct_only(c):
                    n["dropped_case_punct_only"] += 1   # user decision 2026-10-28: capitalisation/punctuation/spacing-only records are removed
                    continue
                base = dict(pair=p.stem, change_id=c["change_id"], op=c["op"], section=c.get("section", ""), law_from=c.get("law_from"),
                            law_to=c.get("law_to"), granularity=c.get("granularity", ""), old_text=c.get("old_text") or "",
                            new_text=c.get("new_text") or "", event_id=ev_of.get(c["change_id"], ""))
                el = lab.get(base["event_id"])
                if el:
                    row = dict(base, label_level="event", form=el["form"], form_subtype=el["form_subtype"], driver=el["driver"], driver_subtype=el["driver_subtype"], origin=el["origin"], confidence=el["confidence"],
                               basis=el["basis"], what_changed_or_reason=el["what_changed"], evidence=el["evidence"],
                               semantic_only=el["semantic_only"], scope_change=el["scope_change"], source_edition_issue=el["source_edition_issue"], substantive_change=el["substantive_change"], needs_hand_label=0)
                else:
                    cat, sub, conf, basis, why, sem = record_label(c)
                    ax = axes(cat, sub, sem)
                    hand = int(cat == "UNCATEGORISED")
                    if c["op"] == "renumber":
                        base["event_id"] = f"{p.stem}_N{sum(1 for r in renum if r['pair'] == p.stem) + 1:03d}"
                        row_ = dict(event_id=base["event_id"], sig="", summary=why, pair=p.stem, section=base["section"], canonical_law="", law_title=c.get("title_to", ""),
                                    law_from=base["law_from"], law_to=base["law_to"], event_type="renumbering", n_records=1, numeric_audit="n/a",
                                    what_changed=why, **ax, form_secondary="", form_secondary_subtype="", driver_secondary="", driver_secondary_subtype="", origin_note="derived from driver", confidence=conf, basis=basis,
                                    rationale="Alignment of Laws by text similarity found identical text under a different Law number.", evidence="S18",
                                    date_evidence="", integrity="ok", notes="mechanical (09_build_datasets.py); Law-level row, no pipeline event",
                                    label_ref="mechanical", semantic_only=0, scope_change=0, source_edition_issue=0, substantive_change=1,
                                    review_status=verd.get(base["event_id"], {}).get("status", "unreviewed"), reviewer_notes=verd.get(base["event_id"], {}).get("note", ""), taxonomy_version=T1.VERSION)
                        renum.append(row_)
                    row = dict(base, label_level="law_renumbering" if c["op"] == "renumber" else "event_unlabelled" if base["event_id"] else "record_mechanical", **ax,
                               confidence=conf, basis=basis, what_changed_or_reason=why, evidence="S18" if not hand else "",
                               semantic_only=sem, scope_change=0, source_edition_issue=0, substantive_change=int((ax["form"] in ("rule_content", "restructure") and not hand) or cat == "RENUMBERING"),
                               needs_hand_label=hand)
                w.writerow(row)
                n[(row["label_level"], row["needs_hand_label"])] += 1
    rows = [r for r in csv.DictReader(open(LABELS))]
    sub = [r for r in rows if r["substantive_change"] == "1"]
    with open(OUT / "substantive_changes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(sub)
        for r_ in renum:
            w.writerow({k: r_.get(k, "") for k in rows[0]})
    print("dataset 1 (all records):", dict(n))
    print(f"dataset 2 additionally has {len(renum)} Law-level RENUMBERING rows")
    print(f"dataset 2 (substantive events): {len(sub)} of {len(rows)} labelled events; by form {dict(Counter(r['form'] for r in sub))}; by driver {dict(Counter(r['driver'] for r in sub))}")


if __name__ == "__main__":
    main()
