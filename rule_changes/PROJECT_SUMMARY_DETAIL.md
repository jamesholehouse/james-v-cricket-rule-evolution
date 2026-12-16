# The rule-change project: detailed reference (sections 4.1-4.8 with all numbers)

This is the long version. The short, restructured summary is `PROJECT_SUMMARY.md` (rendered to `PROJECT_SUMMARY.pdf`).

State at 2026-12-14. A single document to write the work up from. Companion notes: `NOVELTY_AND_NARRATIVES.md` (what is new, framings),
`LABELLING_GUIDE.md` and `TAXONOMY_v1.pdf` (the coding scheme), `DATA_BRIEF.md` (files), `HANDOFF.md` (how to resume), `STATED_CAUSES.md`
(changes whose cause a source states), `DENSITY_DEPENDENCE.md`, `ORG_THEORY_NOTES_A.md` and `_B.md` (theory reading notes).

## 1. What this is

Edition-to-edition changes in the Laws of Cricket, for all 44 editions (1752-2019), i.e. 43 consecutive edition gaps (diffed from the 1744 code
via Rait Kerr's baseline). For each change we record what happened to the text, what prompted it and where the cause lies, with the evidence for
the claim. The sub-project sits beside the whole-code analysis of the manuscript (*Three Centuries of the Laws of Cricket Reveal Core Principles of the
Evolution of Regulatory Mechanisms*: rulebook size, Zipf-Mandelbrot word statistics, tree depth, cross-reference networks) and answers a different
question: not how the rulebook grows, but what makes it change.

**The headline questions**
1. How do the Laws evolve in detail, on a time axis and on a matches-played axis?
2. Which forces change them, and how far are those forces endogenous (the game or the rulebook itself) or exogenous (outside the game)?
3. Can the Laws serve as a model system for the study of regulatory evolution in general, and as a source of targets for the agent-based model
   of rule growth?

## 2. The dataset

| Quantity | Value |
|---|---|
| Editions / consecutive gaps | 44 / 43 |
| Change events (grouped diff records) | 1,506 (5,551 records inside them, plus 574 mechanical records) |
| Form: not a change / rule content / restructure / wording | 621 / 588 / 150 / 147 |
| Rule-content events by origin | endogenous rulebook 378, endogenous play 147, exogenous 37, unknown 26 |
| Rule-content events by driver | editorial 227, rule interaction 155, on-field play 146, external 44, economic 10, unknown 6 |
| Evidence basis, all events | derived 799, inferred 608, stated 88, none 5, attributed 3, conjecture 3 |
| Registered sources | about 70 (`data/evidence/sources.csv`); texts in `data/evidence/text/` |
| Gold chronology | Rait Kerr 1950 ch. 6, 138 serials (1744-1947), transcribed from page images (`data/gold/raitkerr_chronology.csv`) |

### How it was built (pipeline: `scripts/run_pipeline.sh`)
1. Segment each edition into Laws and units (`01_segment_laws.py`, `01b_segment_eras.py`).
2. Diff consecutive editions into candidate change records (`02_diff_editions.py`), with a token-level classifier that separates wording from substance.
3. Follow Laws across editions (`04_build_law_table.py`: 142 canonical Laws) and group records into events (`06_group_events.py`).
4. Mechanical checks: numeric audit, presence in ACS transcriptions, text found elsewhere (`07`, `08a-c`).
5. Labels: hand-written modules per pair plus `labels/axes_overrides.json`; `08_build_labels.py` enforces "no claim without evidence".
6. Datasets (`09_build_datasets.py`), figures (`10`, `12`, `13`, `19`), aspect trees (`11`, `15`, `16`), taxonomy PDF (`17`), stated causes (`18`).
7. Validation: the diff recovered 11/11 pilot-pair entries of Rait Kerr's chronology; Opus verification reports A-E (`verification/`) were applied.

### Data-integrity lessons (`DATA_INTEGRITY_FINDINGS.md`)
- The AI clean-up of the digitised texts can **invent numbers** where OCR was illegible (ball, bat and bail sizes in several editions); a numeric "change"
  needs a check against raw OCR and an independent transcription (ACS codes, MCC documents).
- Edition labels are not exact dates, and some changes appear one edition late; some editions are wrong or unreliable printings (flagged `source_edition_issue`).
- 621 of 1,506 events are not changes at all (OCR noise, format, segmentation artefacts). Example resolved this week: `1980_1992_E009` looked like a change to
  Law 28 ("bail"/"pulling") but the 1992 raw OCR is degraded on the same page ("slumps"), so it is `not_a_change / ocr_noise`.

## 3. The classification (taxonomy v1.0)

Three axes; each has an explicit `unknown` or `N/A`, so nothing is forced into a box. Full definitions: `schema/taxonomy_v1.json`, `LABELLING_GUIDE.md`, `TAXONOMY_v1.pdf`.

| Axis | Question | Values |
|---|---|---|
| **form** | What happened to the text? | not_a_change, wording, restructure, rule_content (baseline for the first edition) |
| **driver** | What prompted it? | on_field_play (bowling_innovation, tactic_abuse, equipment_exploit, single_incident, bowler_batsman_balance, avoid_draws, quality_of_play, fairness_spirit, recurring_situation, legislated_practice); rule_interaction (consequential, conflict_resolution, gap_filling); external (equipment_manufacture, ground_and_pitch, dress_fashion, medical_safety, legal_social); economic (betting_stakes, time_saving, fixtures_scheduling, professionalism); editorial (codification_definition, clarification_umpire_workability, consolidation, reorganisation, relocation, renumbering, notes_revision, documentary_first_appearance, drafting_omission, elasticity_for_conditions, wording); unknown |
| **origin** | Where does the cause lie? | endogenous_play, endogenous_rulebook, exogenous, mixed, unknown, N/A; derived from the driver, overridden with a written reason |
| evidence | How do we know? | `basis` (stated, attributed, inferred, conjecture, derived, none) and `confidence` (high, medium, low) |

A second thing an event does goes in `form_secondary` or `driver_secondary` (for example a rule change that also moves text).

### Coding conventions decided with the owner (2026-12-12 to 14)
- **Form:** `rule_content` if a rewording could change how the game is officiated; `wording` only for pure rewording, renaming or tidying. A "restructure" must not hide a policy change.
- **Origin follows where the cause arises, not the driver subtype.** A hazard created by players is `endogenous_play` even under `external / medical_safety`
  (deliveries over head height); environmental hazards (weather, light) are `exogenous`. `fairness_spirit` is `endogenous_play` (the Spirit of the Game is a norm of how players behave). `ground_and_pitch` defaults to
  `endogenous_play` because pitch preparation is part of the game; rain and wet-ground cases are overridden to `exogenous`. `avoid_draws`, `quality_of_play` and `elasticity_for_conditions` stay origin `unknown`.
- **Subtypes:** `tactic_abuse` = exploiting or breaking the Laws; `legislated_practice` = a deliberate standing practice the Laws already address, with no documented incident; `single_incident` needs a documented incident;
  `consequential` = this provision must follow a change elsewhere; `conflict_resolution` = two provisions clashed; `gap_filling` = nothing covered the case (the default for a new ruling on an uncovered case, since it may have come from the rule-makers working through examples, with no incident in play);
  `recurring_situation` only when the change is plainly about something routine in play.
- **Authority transfers** between captains, umpires and sides are policy (`fairness_spirit`), not editorial; the editorial reading is kept as the secondary driver.
- **Evidence rule:** `basis = stated` only if a registered source states the cause of that specific change; a preface that states the aim of a whole revision gives `inferred`. An unknown cause must have basis `none`. Where MCC texts and web sources disagree on dates, the MCC texts win.

### Qualitative coding protocol (how the 266 unknown-cause events were classified)
Method used for every edition pair, 2026-12-12 to 14:
1. Read the events and any change document; if a registered source states the cause, `basis = stated` plus the evidence ids.
2. Draft labels (`labels/drafts/`); decide form first, then driver, subtype and origin.
3. Hold back 5-6 events as a **blind test set** for the owner to label; compare, record the owner's labels (`owner_test_set`), then apply the rest as batch labels (`inferred_batch_<pair>`, basis `inferred`, confidence `low`).
4. Agreement between the first drafts and the owner on the test sets was about 2/6 to 4/6 on driver and lower on subtype. The owner's judgement shifted conventions (more `fairness_spirit`, `tactic_abuse`, `gap_filling` than first drafts used) and the conventions were rewritten and applied to the earlier drafts.
5. Events with no discoverable cause stay `unknown`. Six remain: `1939_1947_E002`, `E003`, `E082`; `1968_1980_E014`, `E060`; `1980_1992_E012`.

Provenance of the 588 rule-content labels (column `axes_label_source`): 298 mapped from the earlier v0.4 labels (many with stated causes), 182 Claude batch drafts not individually reviewed (an 8-label random sample was checked and agreed), 57 owner-confirmed proposals, 47 owner test-set labels, 3 owner training-set labels, 1 owner decision.

## 4. What the data show

Figures are in `figures/` (refreshed from the final labels); `figures/forces/` is new. Every figure exists as a vector PDF next to its PNG (PNGs are at 300 dpi or more); use the PDFs for the paper. Numbers marked (d) depend on our inferred labels.

### 4.1 The evolution of the Laws, on a time axis and a matches axis
![forces over time](figures/forces/f1_origin_through_time.png)
- Rule-content changes per year are very uneven: bursts at 1902, 1938-1947, 2000 and the 2008-2017 codes; long quiet stretches (1857-1884).
- Words in the rulebook grow exponentially in time (doubling time about 48 years); against cumulative matches played (men's matches, 1877 on) they follow a sublinear power law, words ~ matches^0.40,
  matching the manuscript. Cumulative rule-content changes since 1877 scale as matches^0.73 (play-driven), 0.39 (rulebook-driven), 0.57 (exogenous) (d).
- The rate of change per match played falls steeply as matches accumulate (f2a): the later rulebook changes less per match, even though it is larger.
![vs matches](figures/forces/f2_forces_vs_matches.png)
![model system](figures/forces/f6_model_system_regularities.png)
Earlier figures (`figures/01-13*.png`): 01 rule change over time; 02-03 additions and subtractions; 04-05 mergers and splits; 06 changes with a cause on a timeline; 07 growth vs change;
08 Rait Kerr's chronology vs detected changes; 09 most-changed Laws; 10 composition by era; 11-13 review queues, label accuracy and label support.

### 4.2 The forces and their origins (d)
**What the origin figures count.** Only events with form `rule_content` (588): changes to what the rules require. Restructures (merges, splits, moves, re-orderings), rewordings, artefacts and renumberings are excluded. It is not only additions: by event type the 588 are numeric changes 214, revisions of existing provisions 174, new provisions 80, new Laws 66, rewordings that change officiating 27, removed provisions 12, relocations that change meaning 10, removed Laws 5. Births (new Law or provision, 146) are analysed separately in 4.3.

![driver subtypes](figures/forces/f3_driver_subtypes.png)
![driver by era](figures/forces/f4_driver_by_era.png)
- Of 588 rule-content changes, 64% are endogenous to the rulebook (378), 25% respond to play (147), 6% exogenous (37), 4% unknown (26).
- Play-driven changes outnumber exogenous ones four to one. Largest play subtypes: `fairness_spirit` 53, `bowler_batsman_balance` 24, `tactic_abuse` 20, `ground_and_pitch` 15 (endogenous by convention).
- Exogenous changes: ground and weather 11, equipment manufacture 10, medical safety 6, time saving 5, betting 4, dress 1.
- Share of known-origin changes that are exogenous by era: 1744-99 11%, 1800-49 12%, 1850-99 2%, 1900-49 3%, 1950-79 8%, 1980-99 14%, 2000-19 7%. No monotonic trend.
- Era hazards for the agent-based model: `data/final/forces_by_era.csv` (events per year and per 1000 matches by driver subtype and era).
- Of the 88 events with a stated cause, 41 are causal (play, economic, external) and 8 rule-interaction; the rest editorial (`STATED_CAUSES.md`). Stated causes cluster in the pre-1947 period because Rait Kerr explains them.

### 4.2b What prompted growth: additions and net text added (d)
Two ways of asking "what prompted growth", both restricted to rule-content events (`data/final/additions_by_cause.csv`, `growth_by_cause.csv`):
- **Additions** (new Laws or provisions, 146 events): rulebook-driven 104 (71%), play-driven 27 (18%), exogenous 9 (6%), unknown 6 (4%). By subtype: codification_definition 32, clarification_umpire_workability 32, gap_filling 16, fairness_spirit 14, notes_revision 10.
- **Net text added** (characters of new text minus old text, summed over each event's records; 188,794 characters in all): rulebook-driven 102,282 (54%), play-driven 64,758 (34%), exogenous 19,248 (10%), unknown 2,506 (1%).
  Exogenous changes are 6% of events but 10% of net growth, so each adds more text than the typical change (equipment specifications 15,000 characters; ground and pitch 7,000). Largest single contributors: `fairness_spirit` (about 39,000), `codification_definition` (36,000), `gap_filling` (25,000), `clarification_umpire_workability` (19,000), `equipment_manufacture` (15,000).
- Restructures, rewordings and artefacts add no net text (net -8,000 characters in all). So essentially all growth of the rulebook comes through rule-content events.
- Play-driven share of text growth (positive additions only): 15-39% in every era before 1980, 66% in 1980-99, 30% in 2000-19 (f9b); rulebook-driven dominates elsewhere. Growth and additions are lumpy: the 1902 codification (Notes and Instructions) and the 1939 and 2000-2019 recodifications dominate.
- Against matches played (1877 on), cumulative net characters scale roughly as matches^0.46 (rulebook), ^1.2 (play) and ^1.3 (exogenous): play-driven and outside-driven growth accelerate with matches, rulebook-driven growth does not. This is based on few large steps (1980, 2000), so treat it as descriptive.
![additions](figures/forces/f8_additions_by_origin.png)
![growth](figures/forces/f9_growth_by_cause.png)

### 4.3 Density dependence of rule change (after Schulz 1998)
![density by origin](figures/forces/f5_density_by_origin.png)
- Whole-code Poisson models with gap length as exposure (`data/final/forces_fits.csv`): rule-content changes per year rise with rulebook size, exponent 0.73 [0.40, 1.05]; against matches 0.35 [0.11, 0.59].
  Births (new Law or provision) do not depend on size (0.15 [-0.17, 0.47]) or on matches (-0.19 [-0.54, 0.15]).
- By origin the exponents are similar (play 0.67, rulebook 0.79, exogenous 0.66 on size).
- Share of rule-content events that are births: 18% play-driven, 28% rulebook-driven, 24% exogenous (exploratory).
- The earlier aspect-level analysis (`DENSITY_DEPENDENCE.md`, `figures/density/`): births per provision show no clear density dependence (+0.1); density and time cannot be separated (correlation 0.7-0.9);
  births rise with suspensions in the same gap (recycling, Schulz H5); new Laws do not shrink as the code fills; births burst at 1902 (codification of Notes and Instructions), 1914 and 2000.
- Caveat for all of 4.3: edition-level data, few events per gap, recodification bursts, density and time collinear. Treat exponents as descriptive.
![births vs time](figures/density/d5_births_vs_time_loglog.png)

### 4.4 Evolving trees of regulation for individual aspects
Five aspects (L.B.W., no-ball, wide ball, follow-on, declaration) were rebuilt by hand as content trees at every edition, with what each change meant in practice and its cause label
(`data/aspects/<a>/`; spec `ASPECT_TREES_SPEC.md`). Tree size grows from 5-6 nodes at first appearance to: L.B.W. 24, no-ball 58, wide 23, follow-on 15, declaration 19 nodes (2019), with mean branching 1.6-2.8 and depth 3-4.
- Annotated trees: `figures/aspects/<aspect>_tree_annotated.pdf` (nodes coloured by year of introduction, numbered reasons from the cause labels), tree evolution small multiples (`*_tree_evolution.png`), branching distributions
  (`*_branching.png`, `aspects_branching_compare.png`), growth and dispersion (`aspects_growth_dispersion.png`).
- A labelled interactive viewer exists (`review_app/trees.html` via `scripts/14_rule_tree_viewer.py`); the published claude.ai copies still show the old v0.4 categories and should be republished.
![lbw tree](figures/aspects/lbw_tree_annotated.png)

### 4.5 Findings of the whole-code manuscript (for context)
Rulebook size grows exponentially in time and as a sublinear power law in matches (words ~ matches^0.4, unique words ~ ^0.5, leaves ^0.41, nodes ^0.45); Zipf-Mandelbrot fits are good every year but the exponent varies 0.7-0.9
(punctuated); trees get deeper and show phase transitions (branching around 1939); interdependency networks show falling Gini of in-strength and rising reciprocity, clustering and modularity; central Laws shift from gameplay to officiating.
This sub-project reproduces the size scaling independently from the processed texts (f6a, b).

### 4.6 Sensitivity of the headline results to our definitions
`scripts/21_sensitivity.py` changes one convention at a time (19 scenarios besides the baseline) and recomputes the headline quantities
(`data/final/sensitivity_scenarios.csv`, `figures/forces/f10_sensitivity.png`). Scenario groups: how origin is derived from the driver (ground and pitch,
fairness and spirit, authority transfers, the three subtypes whose origin is unknown, economic drivers, medical safety, gap filling, consequential and
conflict resolution, and best/worst cases for the unknown origins); which events count as rule content (drop rewordings and relocations, drop recodification gaps, drop
suspect events, causal core only); and which labels are trusted (owner-labelled or stated-cause events only, drop Claude's batch labels, confidence medium or high).
![sensitivity](figures/forces/f10_sensitivity.png)
- **Robust:** play-driven changes outnumber exogenous ones in every scenario (ratio 2.3 to 6.1; baseline 4.0). The exogenous share of rule-content events stays between 3.5% and 11.4% (18.5% only when
  restricted to the causal core by construction). Random misclassification of the batch labels barely matters (even flipping half of them at random moves the shares by about 2 points at most: `sensitivity_noise.csv`);
  the risk is systematic conventions, not random error.
- **Moderately sensitive:** the play share ranges from 13.5% to 42.7% (16% if `fairness_spirit` is not counted as endogenous play; 34% if `gap_filling` is attributed to play; 43% in the trusted subset).
  The exogenous share moves from 4.6% (ground and pitch all endogenous) to 9.3% (ground and pitch all exogenous) of known-origin events.
- **Fragile:** the claim that most change is rulebook-internal (baseline 64%). It falls to 47% if `consequential` and `conflict_resolution` events are treated as origin unknown, and to 41% in the trusted subset
  (owner-labelled or stated-cause events, which over-represent causal changes); it rises to 77% among medium or high confidence events. The majority claim depends on trusting the editorial and rule-interaction labels.
- **Density dependence:** the exponent of the rate of rule change on rulebook size is positive in every scenario but roughly halves, 0.73 [0.40, 1.05] to 0.41 [0.04, 0.78], when recodification gaps are dropped
  and to 0.44 [0.02, 0.86] when only medium or high confidence events are kept. For play-driven and exogenous changes separately the intervals include zero in those two scenarios.
- **Not covered by this analysis:** the form definition (is a rewording that might change officiating `rule_content`?) cannot be varied mechanically, because it depends on judgement per event; it needs a second coder on a sample.

### 4.7 Rules that respond to novel or unlegislated situations
`scripts/22_novel_situations.py` -> `figures/forces/f11_novel_situations.{png,pdf}`, `data/final/novel_situations_by_era.csv`, `novel_situations_fits.csv`. Three cumulative tiers of driver subtype (editable in the script):
**A** (core) gap_filling, single_incident, recurring_situation; **B** adds new player behaviour (bowling_innovation, tactic_abuse, equipment_exploit); **C** adds new outside conditions (equipment_manufacture, medical_safety, dress_fashion).
Considered and left out: legislated_practice (already addressed by the Laws), consequential and conflict_resolution (arise inside the rulebook), fairness_spirit, avoid_draws and bowler_batsman_balance (norms or feedback, not new situations).
![novel situations](figures/forces/f11_novel_situations.png)
- **Fraction of rule change (rule-content events).** Tier A 67 of 588 (11%); B 93 (16%); C 111 (19%). Of the 146 additions (new Laws or provisions), 18 (12%) are tier A. Composition of tier A: gap_filling 52, recurring_situation 12, single_incident 3.
  Documented single incidents are rare; `gap_filling` is 78% of tier A and 39 of those 52 are batch labels where gap filling was applied as the default for a new ruling on a case the old text left open (a convention, see section 3).
- **By era.** Tier A share: 11% (1745-1830), 5%, 2% (1885-1932), 14%, 19%, 15% (2001-2020). This rise is **largely a labelling artefact**: 78 of the 89 events in 1885-1932 carry labels mapped from the older v0.4 scheme, which had no gap_filling. Among events labelled under v1.0 only
  (owner or batch labels) the tier A share is roughly flat: 18%, 16%, 18%, 25%, 22%, 22%. The defensible statement is that about 15-25% of rule change in the comparably labelled sample responds to novel or unlegislated situations, with no clear trend.
- **Growth with matches played (1877 on, 26 gaps).** Cumulative tier A changes scale as matches^0.79, B 0.77, C 0.82, against 0.67 for all rule-content changes. But in the comparably labelled subset tier A scales as 0.78 against 0.91 for all events, so there is no robust evidence that novel-situation rules grow faster or slower than other change.
  Per match played the rate of tier A changes falls as matches^-0.62 [-0.99, -0.25] (non-A: -0.81 [-1.02, -0.60]; Poisson, exposure = matches in the gap); the intervals overlap. Against rulebook size, tier A's exponent is 1.08 [0.45, 1.71] against 0.69 [0.37, 1.00] for the rest.
- **Reading.** The number of novel-situation rules keeps growing with matches played but at a falling rate per match (about matches^-0.6), the same qualitative pattern as for all rule change. To say more, the pre-1947 events need relabelling under v1.0 (a second pass over the 298 mapped rule-content labels) so that the tiers are comparable across eras.

### 4.8 Exploration dynamics: five groups of content change

Script 23 derives `dynamics_group` from `driver_subtype` (and origin for `ground_and_pitch`) through one editable table. Counts over the 588 rule-content events: G1 holes found through play and innovation 93; G2 conflict inside the rulebook 103; G3 norms, fairness and tuning of established practice 124 (includes `legislated_practice` and rolling/mowing norms); G4 pressure from outside the game 39 (includes weather cases of `ground_and_pitch`); G5 rulebook maintenance and articulation 223; 6 unclassified. Figure: `figures/forces/f12_dynamics_groups`. Among events labelled under v1.0 only, G1 rises from about 17% before 1932 to 31% after 2000, and G2 jumps to 32% in 2001-2020 (the 2000 recodification). Per-match rates fall for every group, least steeply for G2 (exponent -0.32). Moving a single subtype between groups changes shares by at most a few points, except moving clarification into G1, which doubles G1. Group labels are derived, so the same caveat about batch labels applies.

### 4.9 Additions versus modifications versus removals

`scripts/26_additions_vs_changes.py` -> `figures/forces/f14_additions_vs_changes`, `f15_density_by_operation`, `data/final/operation_class_counts.csv`, `operation_class_fits.csv`, `operation_class_fits_no_recodification.csv`. Operation class from `event_type`: addition (new_law 66, new_provision 80), modification (numeric_change 214, revision 174, rewording 27), removal (removed_provision 12, law_removed 5), relocation 10.
- Net text: additions +78,930, modifications +115,787, removals -6,127, relocations +204 (total 188,794 characters).
- Mix by origin: additions 18% of play, 28% of rulebook, 24% of exogenous events. By group: G5 35%, G1 24%, G4 23%, G3 22%, G2 9% additions (G2 82% modifications).
- Density on words (events per year, exposure = years): additions 0.15 [-0.17, 0.47]; modifications 1.01 [0.66, 1.37]; removals 0.25 [-0.27, 0.77] (17 events). Without recodification gaps: additions 0.43 [0.07, 0.78]; modifications 0.70 [0.36, 1.05]. By group, modifications: G1 1.35 [0.72, 1.98], G2 2.21 [1.44, 2.97], G3 0.64 [0.37, 0.91], G4 1.00 [0.63, 1.37], G5 0.73 [0.27, 1.19].
- Per match played (26 gaps): additions -1.15 [-1.45, -0.85]; modifications -0.66 [-0.85, -0.47]; removals -1.09 (11 events).

## 5. How this supports the three goals
1. **Evolution in detail:** the event table, the era/gap tables and the figures in 4.1, on both axes; the aspect trees in 4.4.
2. **Forces and origins:** the taxonomy (section 3), the origin and driver figures (4.2), the density-by-origin fits (4.3), and the era hazard table for the agent-based model.
3. **Model system:** cricket gives one rule-maker, a complete archive, a bounded domain with an external count of play, and rare shocks; the same measurements (rate against size, origin split, tree branching, networks) are portable
   to other regulation (the manuscript compares the US Code). Candidate narratives and framings: `NOVELTY_AND_NARRATIVES.md`.

## 6. Limits and caveats
- Labels are mostly inferred. Of 588 rule-content labels only 88 events have a stated cause; 182 batch labels are unreviewed. Origin is derived from the driver, so conventions matter (sensitivity table to be done).
- Edition lag: dataset editions are not exact printing dates, so the x-position of an event can be off by one edition.
- Events are counts of grouped diff records, not rules; recodification years inflate counts (2000, 2008-10, 2017) and counts depend on how text was segmented.
- The matches axis exists only from 1877 (26 of the 43 gaps).
- Word counts come from the processed (AI-cleaned) texts, not the manuscript's own pipeline; the fitted exponent reproduces the manuscript's 0.40.
- The 6 unknown-cause events are left unknown on purpose.

## 7. Ideas and open items
- **Kimura-style fixation dynamics of rules** (owner idea, 2026-12-14): estimate selection coefficients of rule types from the persistence, spread and reversal of rule variants. Separate project; first step is provision lifetimes and reversals in the five aspect trees.
- Suggested analyses not yet done (`ORG_THEORY_NOTES_B.md` section 5): revision hazard per Law with random effects; sorting by depth of new nodes in the trees; consolidation and migration counts; edition lag; cause-specific births versus revisions (a first look is in 4.3).
- A sensitivity table for the origin conventions; a second coder on a random sample; human review of the batch labels.
- Older open items: `HANDOFF.md` section 4 (a wrong label on `1992_2000_E024`, absorbed-Law removal counting, unsegmented 1902-1932 instruction sections, remaining wide-ball items).
- Writing: the special-issue abstract (European Journal of Risk Regulation, due 15 April 2027, full paper 1 September 2027) and a good copy of `cricket_PNAS_format-6.pdf`.

## 8. Reproduce
```bash
.venv/bin/python rule_changes/scripts/08_build_labels.py && .venv/bin/python rule_changes/scripts/09_build_datasets.py
.venv/bin/python rule_changes/scripts/10_make_plots.py          # figures 01-13
.venv/bin/python rule_changes/scripts/12_density_dependence.py  # density models and d1-d4
.venv/bin/python rule_changes/scripts/13_births_vs_time_loglog.py
.venv/bin/python rule_changes/scripts/19_forces_figures.py      # figures/forces and data/final/forces_*.csv
.venv/bin/python rule_changes/scripts/11_aspect_trees.py; .venv/bin/python rule_changes/scripts/15_lbw_annotated_tree.py; .venv/bin/python rule_changes/scripts/16_annotated_trees.py
.venv/bin/python rule_changes/scripts/17_taxonomy_pdf.py; .venv/bin/python rule_changes/scripts/18_stated_causes.py
```
Run from the repo root.
