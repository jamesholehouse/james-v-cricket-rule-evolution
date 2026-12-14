# Data brief: what has been generated

Edition-to-edition changes in the Laws of Cricket, 44 editions (1752-2019), 43 consecutive pairs (diffed from 1744 via Rait Kerr's baseline).
All labels are machine/agent-drafted and Opus-checked over four passes. **None is human-verified** (`review_status = unreviewed`).

## Deliverables (`data/final/`)
| File | Rows | What |
|---|---|---|
| `changes_all_records_labelled.csv` | 6,369 | Every change record (add/remove/modify/move/renumber) with its own label row. 5,551 inherit an event label; 574 get a mechanical label (OCR, cross-reference pointers); 244 are Law renumberings. 893 records that differ only in capitalisation, punctuation or spacing are removed (user decision 2026-10-28). |
| `substantive_changes.csv` | 1,000 | Events that are real changes: form `rule_content` or `restructure` (plus qualifier/scope rewordings, kept and flagged), and the 244 Law renumberings. Not artefacts, not pure rewording. |

## Core tables
| File | What |
|---|---|
| `categories/event_labels_all.csv` | 1,506 labelled events: what changed, form/driver/origin (with subtypes and secondaries), basis, confidence, rationale, evidence ids, dating, integrity flag, derived flags (`semantic_only`, `scope_change`, `source_edition_issue`, `substantive_change`), `label_ref`, `review_status`, `reviewer_notes`. |
| `gold/raitkerr_chronology.csv` | Rait Kerr's 138 serial changes (1744-1947), transcribed from page images. Gold recall of the diff: 11/11 on the pilot pairs. |
| `categories/raitkerr_drafts.csv` | Draft cause labels for each serial (157 rows). |
| `law_identity/` | 142 canonical Laws followed across editions (pivot, lineage, nodes). |
| `evidence/sources.csv` | 66 registered sources with reliability notes; saved texts in `evidence/text/`. |
| `events/`, `changes/`, `alignments/`, `nodes/` | Pipeline intermediates (segmentation, diff, grouping). |

## Taxonomy v1.0: three axes (2026-12-11)
Every event carries three labels (`schema/taxonomy_v1.json`), each with an explicit `N/A` or `unknown` value so nothing is forced into a box:
- **form**: what happened to the text. `not_a_change` (transcription/edition artefacts), `wording` (re-wording that need not change the rule), `restructure` (merge, split, move, reorder, renumber), `rule_content` (a provision is added, removed or altered).
- **driver**: what prompted it. `on_field_play` (innovations, abuses, incidents, bowler-batsman balance, draws, fairness), `rule_interaction` (another provision changed or disagrees; subtypes consequential, conflict_resolution, gap_filling), `external` (technology, medicine, equipment, society), `economic` (betting, time, fixtures), `editorial` (codifying, clarifying, consolidating, tidying; no new policy), `unknown` (a real change with no source-given cause), `N/A`.
- **origin**: `endogenous_play`, `endogenous_rulebook`, `exogenous`, `mixed`, `unknown`, `N/A`. Derived from driver (on_field_play to tactical; rule_interaction and editorial to rulebook; external and economic to exogenous) except that avoid_draws, quality_of_play and elasticity_for_conditions are left `unknown` for a human to decide (fairness_spirit is `endogenous_play`: the Spirit of the Game is a norm for how players behave in a match; owner decision 2026-12-12). Origin follows where the cause arises, not the driver subtype (see LABELLING_GUIDE.md). Overrides with a reason go in `labels/axes_overrides.json`.
An event that does two things carries `form_secondary` / `driver_secondary` (e.g. a rule change of unknown cause that also moves text: form `rule_content`, secondary `restructure`; driver `unknown`, secondary `editorial`). Only one secondary slot exists per axis; the rationale and notes keep the full detail. Evidence (`basis`, `confidence`) is metadata, not an axis.
The older single category/subtype scheme (v0.4) is archived in `legacy_v0.4/` with an explainer. The hand-written label modules (`labels/p*, n*, q*`) still use the v0.4 vocabulary as their input; `scripts/_taxonomy_v1.py` is the single place that maps it to the axes.

## Label distribution (1,506 events)
- Form: not_a_change 621, rule_content 588, restructure 150, wording 147.
- Driver: N/A 621, editorial 523, rule_interaction 156, on_field_play 146, external 44, economic 10, unknown 6. Among the 588 `rule_content` events: editorial 227, rule_interaction 155, on_field_play 146, external 44, economic 10, unknown 6.
- Origin: endogenous_rulebook 675, N/A 621, endogenous_play 147, exogenous 37, unknown 26. Caution: most endogenous_rulebook events are editing; filter on `form = rule_content` (origin there: endogenous_rulebook 378, endogenous_play 147, exogenous 37, unknown 26) to study rules responding to something.
- Basis: derived 799, inferred 608, stated 88, none 5, attributed 3, conjecture 3. Confidence: high 767, medium 412, low 327. `basis = stated` means a registered source states the cause of that specific change. Among `rule_content` events, 182 carry a batch label drafted by Claude (`inferred_batch_*`, not individually reviewed) and 108 the owner's own judgement (`owner_*`).
- Flags: 140 semantic-only (= form wording), 11 scope-change, 98 source-edition issues. 948 events are pre-1947 (913 hand-labelled, 35 mechanical).
- Rule: no causal claim without a registered source; where none states a cause the event has driver `unknown` with basis `none`.
- Wording events that also reorganise text count as `restructure` (or `rule_content`), so 140 not the 145 semantic-only rows of v0.4.

## Restructure and renumbering
`restructure` replaces the v0.3 RELOCATION category and the v0.4 STRUCTURAL consolidation_merge and reorganisation: merges (105 primary), re-orderings (29), moves (8) and splits (7) of material within the book, plus a secondary tag on events that also change a rule. The cross-Law relocation tags (`labels/relocations_{a..e}.json`, checked in verification G1) are still applied and show as `driver_subtype = relocation`. Law renumbering (244 Law-level rows, `restructure / renumber`) is recorded outside events, so it appears as `law_renumbering` rows in dataset 1 and as extra rows (`<pair>_N###`) in `substantive_changes.csv` (now 1,000 rows = 756 events + 244 renumberings); these are not in `event_labels_all.csv`.

## Known limits
0. **Basis on mixed events.** For the 64 `rule_content` events whose driver is `unknown` only because an unexplained change hides inside a restructure or wording label, `basis` and `confidence` still describe the original primary label (the editorial/restructure part), not the unknown-cause part, which has no source. Treat `driver = unknown` as the claim about cause; to be split into two rows or two evidence fields when these events are reviewed.
1. Unverified by a human. 2. 1902-1932 instruction sections are unsegmented (the 1907 new-ball-after-200-runs rule is missing as an event). 3. Several dataset editions are wrong or unreliable printings (see `DATA_INTEGRITY_FINDINGS.md`); their artefacts are labelled, not replaced. 4. Some web sources are unverified. 5. A few classifier blind spots (and/or, from/to, (a)/(b) swaps) and low-severity citation nits remain. 6. Taxonomy v1.0 is new and the 1,506 labels are mapped from v0.4 (not re-read); 304 real changes have no known cause, and 12 on-field subtypes plus 4 elasticity events await a human origin decision.

## Verifying
See `REVIEW_GUIDE.md` for the full guide to the UI. Quick start:
`.venv/bin/python rule_changes/review_app/server.py` then open http://127.0.0.1:8765. Verdicts append to `data/review/verdicts.jsonl`; run `scripts/08_build_labels.py` then `09_build_datasets.py` to fold them into `review_status` / `reviewer_notes`. Suggested order: events with driver on_field_play, external, economic or rule_interaction, `stated` (86), low-confidence driver `unknown`, `integrity = suspect`, scope changes, then a random sample.

## Latest verification (G1, G2)
G1 checked all 139 relocation tags (120 correct, 13 minor, 6 wrong; applied). G2 checked the 95 `stated` labels against their sources (62 justified, 33 needing fixes; applied: 9 lowered or replaced, quotes and chapter citations corrected, hidden content added as secondary tags, gender-neutral wording recategorised as wording). Reports: `verification/G1_relocation_tags.md`, `verification/G2_stated_causes.md`.
