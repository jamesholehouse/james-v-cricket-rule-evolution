"""
aspect_grep.py - find every passage about an aspect of the game across all editions.

    .venv/bin/python rule_changes/scripts/aspect_grep.py "regex" [--from 1900] [--to 1950] [--chars 400] [--gold] [--labels]

Searches data/nodes/<year>.jsonl (every sentence/clause/note of each edition, with its section, Law number and unit index), case-insensitive.
--gold also searches Rait Kerr's chronology (data/gold/raitkerr_chronology.csv); --labels also searches the change-event labels.
Edition texts are also in data/datasets/rule_texts/processed/<year>_processed.txt (unsegmented raw lines) if a passage is missing from the units.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

csv.field_size_limit(sys.maxsize)
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "rule_changes/data"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("regex")
    ap.add_argument("--from", dest="y0", type=int, default=0)
    ap.add_argument("--to", dest="y1", type=int, default=9999)
    ap.add_argument("--chars", type=int, default=400)
    ap.add_argument("--gold", action="store_true")
    ap.add_argument("--labels", action="store_true")
    a = ap.parse_args()
    rx = re.compile(a.regex, re.I)
    for p in sorted((D / "nodes").glob("*.jsonl"), key=lambda p: int(p.stem)):
        y = int(p.stem)
        if not a.y0 <= y <= a.y1:
            continue
        hits = [json.loads(l) for l in open(p, encoding="utf-8")]
        hits = [n for n in hits if rx.search(n["text"])]
        if hits:
            print(f"\n===== {y}  ({len(hits)} units)")
        for n in hits:
            lab = f"{n.get('label', '')} " if n.get("label") else ""
            print(f"[{y} | {n['section']} | Law {n['law_no']} {n.get('law_title', '')[:30]} | unit {n['unit_idx']} | {n['kind']}] {lab}{n['text'][:a.chars]}")
    if a.gold:
        print("\n===== Rait Kerr chronology")
        for r in csv.DictReader(open(D / "gold/raitkerr_chronology.csv", encoding="utf-8")):
            if rx.search(r["particulars"] + " " + (r["bold_text"] or "")):
                print(f"[serial {r['serial']} | {r['date']} | sec {r['section']} | p.{r['page']}] {r['particulars'][:a.chars]}")
    if a.labels:
        print("\n===== change-event labels")
        for r in csv.DictReader(open(D / "categories/event_labels_all.csv", encoding="utf-8")):
            if r["form"] != "not_a_change" and rx.search(r["what_changed"] + " " + r["rationale"]) and a.y0 <= int(r["pair"].split("_")[1]) <= a.y1:
                print(f"[{r['event_id']} | {r['form']}/{r['driver']}/{r['driver_subtype']}] {r['what_changed'][:a.chars]}")


if __name__ == "__main__":
    main()
