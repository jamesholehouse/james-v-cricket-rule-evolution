# Hand-labelling guide (events -> category + evidence)

> **Taxonomy v1.0 (2026-12-11).** Events are now described on three axes, **form**, **driver** and **origin** (`schema/taxonomy_v1.json`; summary in
> `DATA_BRIEF.md`). The label modules below were written, and are still validated, in the older *labeller vocabulary* (`cat`/`sub`, from
> `schema/label_input_vocabulary.json`, the former v0.4 scheme). `scripts/_taxonomy_v1.py` translates that vocabulary to the axes when
> `08_build_labels.py` runs, so existing modules need no changes. Mapping (cat/sub in the module to form / driver):
>
> | cat / sub in the module | form | driver |
> |---|---|---|
> | NOT_A_CHANGE / any | not_a_change | N/A |
> | SEMANTIC_WORDING / any; STRUCTURAL / wording_only, terminology | wording | editorial |
> | STRUCTURAL / consolidation_merge, reorganisation; RELOCATION / merge, split, pure_relocation | restructure | editorial |
> | STRUCTURAL / codification_definition, clarification_umpire_workability, notes_revision, documentary_first_appearance, drafting_omission, elasticity_for_conditions | rule_content (wording if the event is semantic-only) | editorial |
> | STRUCTURAL / consequential | rule_content | rule_interaction |
> | NOVEL_EVENT / any; ENJOYMENT / any | rule_content | on_field_play |
> | EXTERNAL_FORCE / any | rule_content | external |
> | ECONOMY / any | rule_content | economic |
> | UNCATEGORISED / no_cause_stated | rule_content | unknown |
>
> The secondary tag (`sec`/`secsub`) and relocation tags are translated the same way; the facet with the highest form rank
> (rule_content > restructure > wording > not_a_change) becomes primary, the other goes to `form_secondary` / `driver_secondary`.
> Origin is derived from driver, but **follows where the cause arises**: a hazard created by players (e.g. `2000_2008_E045`, deliveries over head height) is `endogenous_play` even under `external`/`medical_safety`, whereas hazards from the environment (weather, light; `2010_2017_E035`) are `exogenous`. `external`/`ground_and_pitch` defaults to `endogenous_play` (the pitch is part of the game, owner decision 2026-12-13); rain, covering and drying cases are overridden to `exogenous`. Overriding the derived origin needs a written reason. Form: `rule_content` if a rewording could change how the game is officiated; `wording` only for pure rewording, renaming or tidying. Subtype defaults: `recurring_situation` for unintended on-field happenings; `legislated_practice` for a deliberate standing practice the Laws already address; `tactic_abuse` for exploiting or breaking the Laws; `single_incident` needs a documented incident; `rule_interaction`: `consequential` (this provision must follow a change elsewhere), `conflict_resolution` (two provisions clashed), `gap_filling` (nothing covered the case: the default for a new ruling on a case the old text left open, because the case may have come from the rule-makers working through examples and no incident in play need be documented; its origin is `endogenous_rulebook`). `recurring_situation` only when the change is plainly about something routine in play (e.g. a bat bouncing up as a batsman dives) or the owner says so; its origin is `endogenous_play`. Override entries may also carry `evidence_add` (registered source ids). **For new work** (for example the classification of the 304 unknown-cause rule changes) set the axes directly in
> `labels/axes_overrides.json` (`event_id`, `sig`, `why`, `source` such as `owner_training_set` or `claude_inferred`, `set` with any of form, form_subtype, driver, driver_subtype, origin, the secondaries, basis, confidence, and optional `append` text for the rationale), validated
> against `schema/taxonomy_v1.json`. The `source` is stored in the `axes_label_source` column, so owner labels, inferred labels and the mapped v0.4 labels stay distinguishable. If an override changes the driver but not the origin, the origin is re-derived from the driver. A judgement without a documented source is stored with basis `inferred` and the reasoning in the rationale. The evidence rules below (rationale and registered source for every causal claim; `basis` `none` for an
> unknown driver; `derived` for not_a_change) still apply. A restructure must not hide a policy change: record the change as `rule_content`
> and the restructure as the secondary form.

Applies to every event that the builder (`scripts/08_build_labels.py`) cannot label mechanically. One label per event, written in a
module `rule_changes/labels/q<PAIR>.py` (one module per edition pair, e.g. `q1830_1835.py`), using the helper in `labels/_h.py`:

```python
"""Labels for 1830 -> 1835."""
from _h import make
PAIR = "1830_1835"
L, LABELS = make(PAIR)
ST, UN, NC, SW = "STRUCTURAL", "UNCATEGORISED", "NOT_A_CHANGE", "SEMANTIC_WORDING"
L("E012", "<what changed, concretely: quote key old/new words>", "ENJOYMENT", "bowler_batsman_balance", "medium", "stated",
  "<rationale: what the source says and why that is the cause>", ["S16"], sec="", secsub="", date="<when/dating evidence>",
  integrity="ok", note="")
```
Event ids (`E012`) are those printed by `.venv/bin/python rule_changes/scripts/show_events.py <PAIR> --unlabelled` (old/new text of each
event; use `--max-records 40 --chars 600` for more). Validate WITHOUT writing any project file:
`.venv/bin/python rule_changes/scripts/check_label_module.py rule_changes/labels/q<PAIR>.py`.
Never run `08_build_labels.py` and never edit another module, `sources.csv`, or data files (other agents work in parallel).

## Fields
- `what`: what the rule change is, concretely, quoting the old/new wording. If the event is OCR/typography noise, say so.
- `cat`, `sub`: from `schema/label_input_vocabulary.json` (the v0.4 labeller vocabulary; see the note at the top). Categories: NOVEL_EVENT, EXTERNAL_FORCE, ECONOMY, ENJOYMENT, STRUCTURAL,
  SEMANTIC_WORDING, UNCATEGORISED, NOT_A_CHANGE. NOT_A_CHANGE subtypes: format_artefact, cleaning_artefact_numeric,
  segmentation_artefact, ocr_noise. SEMANTIC_WORDING (user-defined): a re-write that does not necessarily change what the rule
  requires but may change how it is read or enforced - subtypes modal_strength (may/must/shall/should), qualifier_scope
  (qualifying words), pronoun_gender, terminology_term, clarifying_rewrite. Pure gender-neutral/pronoun/terminology changes are
  "semantic only": keep them as events, category SEMANTIC_WORDING (or the cause category with a rationale containing "gender-neutral").
- `conf`: high / medium / low. `basis`: stated (a source states the cause of THIS change), attributed (a named person/body is
  reported as claiming it), inferred (you infer it from context; say so), conjecture, derived (NOT_A_CHANGE/artefacts), none
  (UNCATEGORISED only). UNCATEGORISED must have basis "none"; NOT_A_CHANGE must have "derived".
- **No claim without evidence.** A causal category (not UNCATEGORISED/STRUCTURAL/NOT_A_CHANGE/SEMANTIC_WORDING) needs a rationale and
  at least one registered source id. If no source gives a reason, use UNCATEGORISED / basis none / "no_cause_stated" and say what
  you searched. A preface that states the aim of a whole revision does not state the cause of one provision: use `inferred`.
- A restructure/merge label must not hide a policy change: describe the real change and add `sec="UNCATEGORISED", secsub="no_cause_stated"`.
- Do not trust numbers. The processed texts contain AI-clean-up inventions and OCR misreads (see DATA_INTEGRITY_FINDINGS.md). Early
  editions (1752-1830) also differ in capitalisation, long-s, spelling and punctuation: that is `format_artefact`/`ocr_noise`, not a change.
  Check raw OCR in `data/datasets/rule_texts/raw/<year>_raw.txt` for any numeric change and mark `integrity="suspect"` if unsupported.
- Edition lag: a change dated by Rait Kerr to year Y may appear only in a later edition; say so in `date`.
- Small wording changes may carry semantic information: label them SEMANTIC_WORDING with a rationale saying what could change in
  enforcement, rather than silently dismissing them. Do not label them as rule changes unless a source or the text shows the rule changed.
- Quotes must be exact. Never put a journalist's words in quote marks as if from MCC. Cross-reference other events by what they
  contain, never by event id.

## Evidence
- S16 = Rait Kerr, *The Laws of Cricket: Their History and Growth* (1950). Chronology of ~138 changes 1744-1947:
  `data/gold/raitkerr_chronology.csv` (serial, date, particulars, prior/later links, bold = his own claims of new information) and
  the full text `the_laws_of_cricket_rait_kerr_1950/the_laws_of_cricket_rait_kerr_1950.txt` (chapters 2-5 give causes; ch.6 the chronology).
  Draft labels for each serial: `data/categories/raitkerr_drafts.csv` (unreviewed; do not copy blindly). Cite as evidence `["S16"]` and
  put the serial number(s) in the rationale ("Rait Kerr serial 88"). Match events to serials by date and subject.
- Other registered sources: `data/evidence/sources.csv` (S01-S22; local texts in `data/evidence/text/`). Use WebSearch/WebFetch for
  further primary or good secondary sources (MCC, ACS, Wisden, Cricinfo, Wikipedia as last resort). New sources go into
  `data/evidence/new_sources_<yourgroup>.csv` with the same header as sources.csv and ids S<group>-NN (e.g. S31-01); record
  title, publisher/author, date, url, type, local_text (leave empty), reliability_note. Cite them by id in labels.
- Pre-1884 editions are segmented as heading blocks, so "Laws" in the early pairs are weak; judge by the text of the event.

## Output
Write the module(s) for your pairs, run the checker until it reports 0 problems and no events needing a label are missing, then
reply with: counts per category/basis, the events you were unsure about (with why), any questions for the project owner about
small wording issues (e.g. whether a may/must change should count as a rule change), and the new sources you added.
