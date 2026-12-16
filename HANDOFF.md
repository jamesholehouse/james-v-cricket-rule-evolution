# Hand-over to a new Claude Code session on another machine

Written 2026-12-08. The original laptop stays in the office for about a month, so this repository is the only thing you can count on having.
Read this file, then `CLAUDE.md`, then `rule_changes/README.md`. Where an older note (`CLAUDE.md`, `rule_changes/CONTINUATION.md`) disagrees with
this file about the state of the work, this file is newer.

## 1. Setup

```bash
git clone https://github.com/jamesholehouse/james-v-cricket-rule-evolution.git cricket-rule-evolution
```

```bash
cd cricket-rule-evolution
```

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -r rule_changes/requirements.txt
```

- `rule_changes/requirements.txt` covers the `rule_changes/` work. The root `requirements.txt` belongs to the manuscript figures and is separate.
- The new requirements file has not been tested on a clean install. On the old laptop, scripts 10-16 ran under the system Python 3.11, not the venv.
- `pdftotext` (poppler-utils) is needed only to re-read PDFs.
- Run scripts from the repo root. The review UI is `.venv/bin/python rule_changes/review_app/server.py`, then http://127.0.0.1:8765.
- Pushing needs credentials set up on the new machine (the owner does this). The old laptop pushed over SSH.
- Add the upstream remote if needed: `ZaniuSchiaaa/cricket-rule-evolution`.

**Not in git (the owner must copy these separately if wanted):**
- `schulz-papers/` (about 11 MB, 9 copyrighted PDFs). Needed to re-check the organisation-theory reading. Do not commit them.
- `s41586-026-11310-z.pdf` at the repo root. Not part of this work; leave it untracked.
- The earlier approved plan file mentioned in older notes no longer exists. Ignore references to it.

## 2. How the owner wants you to work

- The owner is James Holehouse, a co-author of the cricket paper. Quality over efficiency.
- Do not commit or push unless asked.
- Ask about small judgement calls (their example: whether "may" becoming "must" counts as a significant change).
- Earlier work was checked by independent Opus agents at the owner's request. Ask before spawning agents again.
- No claim without evidence. `basis = stated` only when a source states the cause of that specific change.
- In the desktop app, files outside the session folder cannot be downloaded, so open the session in this repository.

## 3. The project

Dataset of year-to-year changes across 44 editions (1752-2019) of the Laws of Cricket, plus per-aspect rule trees and a developing
organisation-theory direction. The underlying paper is described in `CLAUDE.md` (`cricket_PNAS_format-6.pdf` is a 0-byte failed copy and has never
been read; ask for a good copy).

### Change dataset
- 1,506 events, all labelled on three axes (form, driver, origin; taxonomy v1.0 of 2026-12-11, see `rule_changes/schema/taxonomy_v1.json`) plus evidence basis and confidence: `rule_changes/data/categories/event_labels_all.csv`, final tables in
  `rule_changes/data/final/`. Relocation and renumbering are their own categories. Stated causes: `rule_changes/STATED_CAUSES.md`.
- Several verification rounds (`rule_changes/verification/`) found about nine in ten labels fully correct; stated-cause claims fared worst.
- **Human review has barely started** (`rule_changes/data/review/verdicts.jsonl`, 8 lines; about 750 rows queued). See `REVIEW_GUIDE.md`.
- Known data hazard: the AI clean-up of the digitised texts invented numbers where OCR was illegible (`DATA_INTEGRITY_FINDINGS.md`).

### Aspect trees
- Five built: L.B.W., no-ball, follow-on, wide ball, declaration (`rule_changes/data/aspects/<aspect>/`, spec in `ASPECT_TREES_SPEC.md`,
  checker `scripts/check_aspect.py`). Candidates for more: `ASPECT_CANDIDATES.md`.
- Each was rebuilt blind by an independent reviewer (`verification/H1`-`H5`). Some wide-ball (H4) items remain open.
- Figures: `scripts/11_aspect_trees.py`. Interactive viewer: `scripts/14_rule_tree_viewer.py` -> `review_app/trees.html`.
- Annotated PDFs: `figures/aspects/<aspect>_tree_annotated.pdf`. `scripts/15_lbw_annotated_tree.py` (L.B.W., hand-written labels);
  `scripts/16_annotated_trees.py` (other four, labels from `nodes.csv`, reasons pulled automatically from whole-Law cause labels, so a reason may
  cover more than the box that carries its number). The year colour bands differ between the two scripts. The wide and declaration PDFs and
  the reason pages have not been visually checked.

### Density dependence of rule births (after Schulz 1998)
Full write-up: `rule_changes/DENSITY_DEPENDENCE.md`; scripts 12 and 13.
- Pooled density exponent about +0.1 (interval spans zero); negative-binomial check about -0.4, also not significant.
- Strong "rules breed rules" (exponent 1) is ruled out. Schulz's negative dependence is not reproduced overall, though follow-on and
  declaration show it. Births rise with suspensions (possibly partly mechanical).
- Density and time correlate at 0.7-0.9, so they cannot be separated. Describe the result as inconclusive, not a failed replication.
- Whole code, log-log births against year: rate slope +0.05 (all editions) or +0.31 (reliable) after the v1.0 relabelling (was +0.15 / +0.43; restructures are now excluded from births).

### Organisation theory
- Reading notes: `ORG_THEORY_NOTES_A.md`, `ORG_THEORY_NOTES_B.md` (ranked analyses at the end of each).
- *The Dynamics of Rules* (March, Schulz & Zhou 2000) was not read; its notes come from web sources and are unverified.
- Suggested next analysis (not yet requested): provision lifetimes, with revision and removal as competing risks and age as the clock.

### Possible journal submission
European Journal of Risk Regulation special issue "Regulating Complex Adaptive Systems": abstracts due 15 April 2027, full paper 1 September 2027.
https://www.cambridge.org/core/journals/european-journal-of-risk-regulation/announcements/call-for-papers/regulating-complex-adaptive-systems

Advice already given to the owner (nothing drafted yet):
1. Lead: how a rulebook adapts, patching versus periodic restructuring (e.g. the no-ball tree contracts at the 1947 Code, 44 to 32 nodes, then
   regrows to 58 by 2019). Stress-test with the rule-lifetime analysis.
2. Also lead: a measurement method (edition diff plus cause taxonomy) that applies to any versioned legal text.
3. Empirical backbone after human review: causes and codification lag.
4. Speculative: whether rules about rules grow faster than the game (not run).
- Weak point: the call favours AI, platforms and data, so cricket must be framed as a long-run natural experiment.
- Gaps: human review, sensitivity to the tree parent policy, more aspects, ideally a legal-scholar co-author.

## 3b. Update 2026-12-11/12: taxonomy v1.0 (read this before the older sections)
The single `category`/`subtype` label was replaced by three axes: **form** (not_a_change, wording, restructure, rule_content), **driver**
(on_field_play, rule_interaction, external, economic, editorial, unknown, N/A) and **origin** (endogenous_play, endogenous_rulebook, exogenous,
mixed, unknown, N/A; derived from driver, overridable). Aim: study how far rule change is endogenous (tactical play, or the rulebook's own logic) versus
exogenous (technology, medicine, commerce, society). Full definitions: `rule_changes/schema/taxonomy_v1.json`; counts: `rule_changes/DATA_BRIEF.md`.
- Mapping from the old labels: `rule_changes/scripts/_taxonomy_v1.py`. The hand-written label modules keep the old vocabulary as input (validated against
  `schema/label_input_vocabulary.json`); the builder translates. v0.4 outputs and the discarded v0.4 review verdicts are in `rule_changes/legacy_v0.4/`.
- Rebuilt and checked: `08_build_labels.py`, `09_build_datasets.py`, then `10`, `12`, `13`, `14`, `16`, `aspect_grep.py`, the review UI and the guides were
  updated. Versus v0.4 only six events differ in their substantive/semantic status (five wording events that also reorganise text, now `restructure` or
  `rule_content`, and `1947_1952_E039`). Aspect-level density results are unchanged; the whole-code exponent moved from +0.15 to +0.11 (reliable editions)
  because all restructures (not only cross-Law relocations) are now excluded from births. Many figures were regenerated (`rule_changes/figures/`), so
  their diffs are large; the two published pages (gallery, tree viewer) were NOT republished and still show the v0.4 categories.
- `rule_changes/requirements.txt` now installs cleanly into `.venv` (matplotlib, scipy, statsmodels, rapidfuzz etc. all import).
- **Origin judgement calls left `unknown`**: driver subtypes avoid_draws, quality_of_play (on_field_play) and
  elasticity_for_conditions (editorial). `fairness_spirit` is now `endogenous_play` (owner decision 2026-12-12). `pronoun_gender` wording (5) is kept editorial; `drafting_omission` (7) is editorial, not rule_interaction.
- `rule_interaction` holds `consequential` (96), `gap_filling` (52) and `conflict_resolution` (7) after the 2026-12-12/14 classification. `external`/`ground_and_pitch` defaults to `endogenous_play` (owner decision 2026-12-13); rain/wet-ground cases are overridden to `exogenous`.
- **Classifying the unknown-cause `rule_content` events (2026-12-12 to 2026-12-14; 266 -> 6 left; COMPLETE).** Labels are applied through `labels/axes_overrides.json`;
  the column `axes_label_source` says who made each one: `owner_training_set` / `owner_test_set` (the owner's own judgement), `owner_confirmed_proposal`
  (Claude proposed, owner agreed one by one), `inferred_batch_<pair>` (Claude drafted a whole pair after a 5-event test set; NOT reviewed individually).
  Method per pair: read the events and any change document (stated cause? `basis = stated`, `evidence_add`), draft labels in `labels/drafts/p<pair>_draft.json`,
  hold out 5 events for the owner to label blind, compare, revise, then apply the rest as `inferred`/`low`. Events with no discoverable cause stay `unknown`
  (hard pile, left `unknown` by the owner, 2026-12-14): `1939_1947_E002`, `E003`, `E082`, `1968_1980_E014`, `E060`, `1980_1992_E012` (real change: the LBW full-toss line condition was dropped; ACS 1980 and the 1992 raw OCR both checked). `1980_1992_E009` was resolved as `not_a_change`/`ocr_noise`.
  All pairs are done. Every pair's batch labels (`inferred_batch_*`) are unreviewed drafts apart from an 8-label spot-check the owner agreed with. Test-set scores (Claude vs owner) were roughly 2-4/6 on driver and lower on subtype (the owner uses `fairness_spirit`, `tactic_abuse` and `gap_filling` more than Claude's first drafts did).
- **Decisions made 2026-12-12** (also in `LABELLING_GUIDE.md`, `schema/taxonomy_v1.json`, `TAXONOMY_v1.pdf`):
  form = `rule_content` if a rewording could change how the game is officiated, `wording` only for pure rewording/renaming/tidying; origin follows where the cause arises
  (hazards created by players are `endogenous_play` even under external/medical_safety; weather and light hazards are `exogenous`; ground_and_pitch defaults to `endogenous_play`, decided 2026-12-13); `fairness_spirit` is `endogenous_play`
  (Spirit of the Game = norm of how players behave in a match); `avoid_draws`, `quality_of_play`, `elasticity_for_conditions` still `unknown`; a transfer of authority from
  captains to umpires is policy (`fairness_spirit`), not `editorial`; `conflict_resolution` = two provisions clash, `consequential` = a provision must follow a change elsewhere,
  `gap_filling` = nothing covered the case; `tactic_abuse` = exploiting/breaking the Laws, `legislated_practice` = standing practice the Laws already address;
  where the MCC texts disagree with web sources on dates, the MCC texts win. Sources S40-01 .. S44-02 were registered from web-search summaries (low reliability, unread directly).
- **Forces figures and summary documents (2026-12-14).** `scripts/19_forces_figures.py` writes `figures/forces/f1..f9` (origin and driver through time and against cumulative matches; Schulz-style density fits by origin; model-system regularities; additions and net text growth by cause) and `data/final/forces_by_era.csv`, `forces_by_gap.csv`, `forces_fits.csv`, `additions_by_cause.csv`, `growth_by_cause.csv`. `PROJECT_SUMMARY.md` and `NOVELTY_AND_NARRATIVES.md` are rendered by `scripts/20_summary_pdf.py` to `PROJECT_SUMMARY.pdf` (16 pages). Verification of the PDF: key numbers cross-checked against the CSVs through `pdftotext`, every page viewed after rendering with `pdftoppm`. All figure scripts (10-13, 19) import `scripts/_figsave.py`, so each PNG (>= 300 dpi) is accompanied by a vector PDF. Origin plots count `rule_content` events only (not restructures, rewordings, artefacts or renumberings).
- **Sensitivity analysis (first version, 2026-12-14):** `scripts/21_sensitivity.py` -> `data/final/sensitivity_scenarios.csv`, `sensitivity_noise.csv`, `figures/forces/f10_sensitivity.{png,pdf}`; results in `PROJECT_SUMMARY.md` 4.6. Remaining: owner picks the scenarios to report; per-era sensitivity; second coder for the form definition; sensitivity of the aspect-tree and growth results.
- **Novel-situation rules (2026-12-14):** `scripts/22_novel_situations.py` (tiers A/B/C of driver subtypes; f11; `novel_situations_*.csv`). Era comparison is confounded by label provenance (pre-1947 labels mapped from v0.4 have no gap_filling); a v1.0 relabelling pass over the 298 mapped rule-content labels would fix it.
- Parked idea: Kimura-style fixation dynamics of rules (selection coefficients by rule type), see `NOVELTY_AND_NARRATIVES.md` 3.6.
- Possible next steps: spot-check more of the `inferred_batch_*` labels; review the uncommitted diff and commit it in logical pieces; republish the two claude.ai pages (still v0.4 categories); human verification of labels.
- Next planned: classify the 304 `rule_content` events whose driver is `unknown` (the 240 old UNCATEGORISED plus 64 that hid inside restructures). The
  owner will hand-label about 10%, then the rest are inferred from evidence, with hard cases left in a separate pile. Never invent a cause: evidence is required.
- Nothing is committed. `git status` shows the whole change as uncommitted edits.

## 4. Open items
- Human review of queued rows (the review UI now shows form/driver/origin; the 8 old verdicts were discarded at the owner's request).
- How to count absorbed-Law removal events (19 in 1939-1947, 4 in 1968-1980).
- 1902-1932 instruction sections are not segmented.
- Label `1992_2000_E024` is wrong.
- Remaining wide-ball items in `verification/H4_wide_tree.md`.
- Whether to build more aspects; whether to run the lifetime analysis; abstract for the special issue.

## 5. Pages already published (private, visible under the owner's claude.ai account)
- Figure gallery: https://claude.ai/artifact/9teVRa8s5LqSREnQFvszP4
- Rule-tree viewer: https://claude.ai/artifact/8VSffXwMShNZLv2G2gDsmc (its JavaScript was never previewed or syntax-checked)

To update either from a new session, read the artifact first, then publish with its `url`.

## 6. Caveats to carry into anything written
Labels and trees are AI-drafted and not human-reviewed. Many practical effects are inferred. Branching statistics depend on how provisions were
split and parented. Edition lag makes timing coarse.

## Related but separate
The old laptop's session was opened in `jamesholehouse`'s Regulatory-Proteome-Scaling project, a different study. Nothing there is needed for
the cricket work.

## Update 2026-12-15
- `PROJECT_SUMMARY.md` was restructured into a short 8-page summary (rendered to `PROJECT_SUMMARY.pdf`); the long version is `PROJECT_SUMMARY_DETAIL.md`.
- New: `scripts/23_dynamics_groups.py` (five derived mechanism groups, f12), `24_neutral_vs_adaptive.py` (Kimura-style tests, f13, exploratory), `25_headline_figures.py` (`figures/headline/H1-H3`).
- Next: relabel the 298 v0.4-mapped rule-content events under v1.0 (era comparisons of G1/G3 depend on it); provision lifetimes and Law-level rate heterogeneity for the Kimura step.
- Nothing from this session is committed or pushed.
- 2026-12-16: added `scripts/26_additions_vs_changes.py` (additions vs modifications vs removals, f14, f15); `PROJECT_SUMMARY.md` rewritten to cover everything (shape of change, additions vs changes, origins, mechanisms, novel situations, Schulz density, aspect trees, sensitivity, Kimura reading); old figures kept in Appendix A.
