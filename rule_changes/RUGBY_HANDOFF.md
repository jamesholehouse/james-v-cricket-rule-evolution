# Handoff: extending the rule-change framework from the Laws of Cricket to the Laws of Rugby

Written 2026-12-16 for Nicole Hampton, who is starting the rugby version (men's rugby union only; see section 9). Read `PROJECT_SUMMARY.md` first (8 pages), then `HANDOFF.md`, `LABELLING_GUIDE.md` and `schema/taxonomy_v1.json`. Everything is under `rule_changes/` in the cricket repo and is run from the repo root with `.venv/bin/python`.

Rugby data inspected: `github.com/nicoleahampton/rugby_rules` (README, the two CSVs, directory listings, three text samples). **Facts marked (check) come from that quick look, not from a full audit.**

## 1. Aim and what carries over

The aim is the same: measure what makes the Laws change and how far the causes are endogenous (the game, the rulebook) or exogenous (outside the game), then compare with cricket. The cricket work produced six transferable things:

| Transferable | Cricket file |
|---|---|
| A change-event dataset built from edition diffs, with evidence per label | `scripts/01-09`, `data/final/substantive_changes.csv` |
| A three-axis taxonomy (form, driver, origin) plus evidence grade | `schema/taxonomy_v1.json`, `LABELLING_GUIDE.md` |
| Five derived mechanism groups (holes in the game, rulebook conflict, norms and fairness, outside pressure, maintenance) | `scripts/23_dynamics_groups.py` |
| Core analyses: growth, origins, density dependence, clock tests | `scripts/19, 21, 22, 24, 25` |
| Sensitivity of results to definitions | `scripts/21_sensitivity.py` |
| A coding protocol with blind test sets | `PROJECT_SUMMARY.md` section 1, `labels/drafts/` |

## 2. What the rugby data are (check)

- 46 editions, 1845 to 2026, so 45 gaps. Gaps are irregular: five years until the 1920s-1940s, then four to five years, then one to two years from 1993 (1993, 1994, 1995, 1997, 1998, 2000, 2002, 2003, 2005, 2006, 2009, 2011, 2015, 2016, 2018, 2020, 2021, 2023-2026). Exposure must therefore be gap length (as in cricket) and recent gaps will hold few events each.
- Layout: `data/text_files/{original_texts,cleaned_texts,cleaned_relavent_texts}`, flattened and original hierarchical trees (yaml), interdependency networks (gexf), `rugby_laws_per_year.csv`, cumulative test-match counts from 1871, and six notebooks (text statistics, trees, networks, scrum trees and growth).
- The cleaned texts look like the cricket pipeline (OCR then clean-up). Read the repo's own account of the clean-up before trusting numbers; cricket's AI clean-up **invented numbers** where OCR was illegible (`DATA_INTEGRITY_FINDINGS.md`). Rugby has numbers everywhere (distances, scoring values, ball and pitch dimensions), so check numeric changes against raw OCR.
- Housekeeping issues seen: `cleaned_texts` has no 2015 file although `original_texts` does; `rugby_laws_per_year.csv` stops at 1997 (the later editions are missing); a misspelt file name (`cummulative_match_counts.csv`); original file names mix "laws", "rules" and "laws-of-rugby"; the 2026 text opens with copyright front matter that must be stripped before diffing; the 1845 text is a short list of rules in roman numerals (about 800 words) and the 1929 text has diagrams and notes mixed with the laws.
- Law identity is unstable: law counts go 37 (1845), 59 (1874), 50 (1884), 20 (1894-1919), 36 (1929-1949), 27 (1969-1979), 28 (1985-1997). These are recodifications. Cricket needed a canonical-Law table (`04_build_law_table.py`, 142 canonical Laws) to follow Laws across renumbering; expect to need the same.

## 3. Pipeline to rebuild (in order)

1. **Freeze the edition list and the text per edition.** One file per edition, one year label, a note on what it contains (laws only, laws plus regulations, laws plus the plan, etc.). Decide what counts as the Laws (cricket dropped country-specific and non-gameplay segments; document the same for rugby, e.g. regulations versus laws, and the definitions section).
2. **Segment into Laws and units** (`01_segment_laws.py`, `01b_segment_eras.py`). The segmenting rules were era-specific in cricket; rugby will need its own per-era rules. Test on a few editions first.
3. **Diff consecutive editions** (`02_diff_editions.py`) with the token-level classifier that separates wording from substance, then follow Laws across editions and group records into events (`04`, `06`).
4. **Mechanical checks** (`07`, `08a-c`): numeric audit, presence in an independent transcription, text found elsewhere. 41% of cricket events were not changes at all (OCR noise, format, segmentation), so budget for a large "not a change" class.
5. **Gold chronology.** Cricket validated the diff against Rait Kerr's chronology (138 serials). Find the rugby equivalent: a source that lists law changes by date, ideally with reasons. Candidates to look for (not verified): World Rugby's published law-amendment summaries for recent decades, the RFU and IRB annual reports and minutes, and rugby history websites. This source is also what lets you mark `basis = stated`.
6. **Label** with the taxonomy (section 4), using the blind-test protocol (section 5).
7. **Build datasets and figures** by running the analysis scripts with the rugby inputs (section 6).

## 4. Adapting the taxonomy (decide this first, before labelling anything)

Keep the top level identical so results are comparable: **form** (not_a_change, wording, restructure, rule_content, baseline), **driver family** (on_field_play, rule_interaction, external, economic, editorial) and **origin** (endogenous_play, endogenous_rulebook, exogenous, mixed, unknown, N/A). Rewrite only the subtypes, and keep a table mapping each rugby subtype to a cricket subtype or to the five groups, so that `23_dynamics_groups.py` works on both sports.

Cricket subtypes that need rugby equivalents (suggestions to be checked by someone who knows the game's history):
- bowling_innovation, bowler_batsman_balance: replace by contest-and-continuity balance (attack versus defence, scrum, breakdown, line-out, kicking).
- equipment_exploit, tactic_abuse: keep; rugby has many (for example tactics at the ruck, maul and scrum).
- avoid_draws: probably not applicable; consider ball-in-play time and spectacle (quality_of_play).
- medical_safety: likely a major category in rugby (scrum engagement, tackle height, head injuries). Apply the cricket rule: origin follows where the cause arises. Hazards created by players are endogenous_play; hazards from the environment are exogenous.
- betting_stakes, time_saving, professionalism: professionalism (1995) and broadcasting (television match official, game length) may be large exogenous or economic drivers. Define them before labelling.
- legal_social, dress_fashion, equipment_manufacture (ball, boots, protective equipment): keep.
- New rugby-specific processes to represent: **trial laws and experimental variations** (a change is trialled, then adopted, modified or dropped). Record the trial status as an extra field. This is directly useful for the fixation analysis (section 7): it gives proposed and rejected variants, which cricket lacks.
- **Operation type** (`event_type`: new_law, new_provision, numeric_change, revision, rewording, removed_provision, law_removed, relocation, renumbering) is separate from the three axes and is kept the same in rugby, so additions, modifications and removals can be compared across sports (`scripts/26_additions_vs_changes.py`).
- Scoring-value changes (the value of a try and other scores) and other rule-of-the-game constants are rule_content with a numeric change; the numeric audit applies.

**Lessons from cricket that are costly to repeat**
- Fix the vocabulary before labelling. Cricket's 298 early labels used an older vocabulary with no `gap_filling`, `recurring_situation` or `legislated_practice`, so era comparisons of the mechanism groups are confounded by label provenance. Pilot the vocabulary on about 100 events from across all eras, settle the conventions, then label everything under the final scheme.
- "Rule content if a rewording could change how the game is officiated; wording only for pure rewording." Decide the rule early and write it down.
- "No claim without evidence": `basis = stated` only when a registered source states the cause of that specific change; otherwise `inferred`. Never invent a cause. A label with an unknown cause stays `unknown` with basis `none`.
- Every convention that moves a headline result (for example whether the pitch or weather counts as exogenous, or whether a norm of fair play counts as endogenous play) should be written in the labelling guide with a date and the reason.

## 5. Labelling protocol (what worked)

1. Read the events and any change document; register sources (`data/evidence/sources.csv`).
2. Draft labels in a drafts folder; decide form, then driver, subtype and origin.
3. Hold out five or six events per edition pair as a **blind test set** for the domain expert to label first. Compare, record the expert's labels with a provenance tag, update the conventions, then apply the rest as batch labels (basis `inferred`, confidence `low`). Record provenance for every label (`axes_label_source`).
4. On cricket, first drafts agreed with the owner on the driver in 2 to 4 of 6 cases and less on subtype, so expect the expert's judgement to reshape the scheme.
5. Plan a second coder (someone other than the main domain expert) on 40 to 60 events and report agreement. Cricket still lacks this.

## 5b. Verification of the data and the labels (what we did in cricket, in order)

Do these in rugby too, and keep a short log for each step (what was checked, what was found, what was changed).

**A. Verify the text and the events before labelling**
1. **Numeric audit** (`07_audit_numeric_cues.py`): every change that involves a number is checked against the raw OCR text, not only the cleaned text. In cricket the AI clean-up had invented ball, bat and bail dimensions where OCR was illegible, and the "changes" were not real. Expect the same in rugby (distances, scoring values, dimensions).
2. **Presence in an independent transcription** (`08a_acs_presence.py`, `08c_text_found_elsewhere.py`): is the changed wording also found in an independent copy of the Laws or a change document? For rugby, find an independent transcription for a sample of editions.
3. **Mechanical classification of the diff** (`08b_classify_text_diff.py`): separates wording-only edits from substantive ones before any human sees them. About 41% of cricket events turned out not to be changes at all (OCR noise, format, segmentation), so label those `not_a_change` with basis `derived`, and keep the reason (for example `ocr_noise`).
4. **Edition integrity**: flag editions that are wrong or unreliable printings and events whose integrity check is "suspect" (cricket flagged 19); later analyses can drop them as a sensitivity scenario. Remember that edition labels are not exact printing dates and some changes appear one edition late.
5. **Gold chronology check**: run the diff on a few pilot pairs and compare with an independent chronology of law changes. Cricket recovered 11 of 11 pilot-pair entries before the diff was trusted.
6. **Independent review of the output**: cricket had five verification reports (A-E, `verification/`) written by a separate reviewer; each finding was applied or rejected with a reason. In rugby, ask someone other than the labeller to review a sample of events and record what changed.

**B. The rule for what a label may claim**
- Every label needs a rationale and at least one registered source id. The label builder (`08_build_labels.py`) refuses to build otherwise.
- `basis = stated` only if a registered source states the cause of that specific change. A preface that states the aim of a whole revision gives `inferred`. Other bases: `attributed`, `conjecture`, `derived` (for example not_a_change), `none`.
- An event whose cause is unknown must have driver `unknown` and basis `none`. Never invent a cause.
- Corrections go in an overrides file keyed by event id and a content signature (`sig`), so a correction cannot silently attach to the wrong event if the pipeline changes. A later override for the same event replaces the whole label, so edit the existing entry instead of adding a second one.

**C. Labelling with a train-test split** (done separately for each edition pair)
1. The labeller drafts labels for all events in the pair, using the conventions in the labelling guide. These go in a drafts folder.
2. **Hold out** five or six events from the pair as a **blind test set**. The domain expert labels these first, without seeing the drafts. (Choose them to span the kinds of event in the pair, not only the easy ones.)
3. **Compare** the expert's labels with the drafts event by event and say plainly where they agree and disagree (cricket first drafts agreed on driver in 2 to 4 of 6 cases, with subtype lower).
4. Record the expert's labels with the provenance tag `owner_test_set`. Where the expert chooses between options, record the choice and the reason in the label's rationale and in the labelling guide.
5. **Revise the conventions** in the labelling guide from the disagreements, and re-apply the revised conventions to the drafts.
6. Apply the remaining draft labels as **batch labels** (basis `inferred`, confidence `low`, provenance `inferred_batch_<pair or range>`). Batch labels are not individually reviewed.
7. **Check a random sample** of the batch labels (cricket checked 8, and the owner agreed with them) and report the agreement.
8. Proposals the expert accepted without changes get provenance `owner_confirmed_proposal`. Labels carried over from an earlier vocabulary get a "mapped from" provenance. Keep `axes_label_source` populated for every event, because era comparisons depend on it.

Report in every analysis how many events in each era are expert-labelled, batch-labelled or mapped. Prefer the expert and batch labels made under the final vocabulary for era comparisons.

**D. The unknowns**
1. Before settling for `unknown`, make a real attempt: read the surrounding events and any change document, search for contemporary accounts, check whether a registered source states a reason. Cricket resolved 260 of 266 unknown-cause events this way.
2. If no cause can be found, keep driver `unknown`, basis `none`, and write down what was tried. Cricket left six events unknown on purpose. A "hard pile" (events that resist classification) should be reviewed once more by the expert at the end, then closed.
3. Some subtypes have no reliable origin (in cricket `avoid_draws`, `quality_of_play` and `elasticity_for_conditions`), so their origin stays `unknown`. Do not force them into endogenous or exogenous.
4. The analyses must handle unknowns openly: report them as their own category, and include sensitivity scenarios that send all unknown origins to endogenous play or to exogenous (the best and worst cases for each).

**E. After labelling**
- Run the sensitivity analysis (`21_sensitivity.py`): change one convention at a time (origin conventions, which events count, which labels are trusted) and recompute the headline results. Report ranges, not single numbers.
- A Monte Carlo of random misclassification of the batch labels gives the random-error risk; the larger risk is systematic conventions.
- Aim to have a second coder code 40-60 events independently and report agreement. Cricket has not yet done this, and it is also the only way to test the form definition (is a rewording that might change officiating rule content?).
- Rebuild all datasets and figures from the final labels whenever the labels change (`08_build_labels.py`, then `09_build_datasets.py`, then the analysis scripts) so no figure is based on an old label set.

## 6. Analyses to replicate, and what to change in the code

| Analysis | Cricket script | What to parametrise |
|---|---|---|
| Rulebook growth: words against time and against matches | `19_forces_figures.py`, `25_headline_figures.py` | edition list; the matches file (see below) |
| Origins of events, additions, net text | `19`, `25` | origin mapping `ORIGIN_BY_SUBTYPE` in `_taxonomy_v1.py` |
| Sensitivity to definitions | `21_sensitivity.py` | the scenarios, which name cricket subtypes; the recodification set `{1835, 1884, 1947, 1980, 2000, 2010, 2017}` |
| Additions, modifications, removals | `26_additions_vs_changes.py` | the event_type to class mapping |
| Five dynamics groups | `23_dynamics_groups.py` | `MAP` and `ALT_MAP` |
| Density dependence (Schulz): Poisson GLM, robust errors, exposure `log(years)`, covariate log words or log matches | `19`, `25` | era bins; edition years |
| Constant-rate clock and per-site rate | `24_neutral_vs_adaptive.py` | recodification gaps |
| Aspect trees (rule trees per topic) | `11_aspect_trees.py`, `15`, `16` | rugby topics; the repo already has scrum trees (`scrums.ipynb`) |
| Summary PDF | `20_summary_pdf.py` | document names |

Hard-coded cricket assumptions to remove: the era bins (1744-1830, etc.); the recodification years; the event-id pattern `<year>_<year>_E###`; the tier lists in script 22; the label modules keyed by cricket edition pairs.

**The exposure variable needs a decision.** Cricket uses cumulative men's matches (from 1877). The rugby repo has cumulative men's test matches from 1871 (5,749 by 2026). Test matches are a thin measure of rugby played (most play is club, school and amateur, and the sport is split between union and league). Treat the matches axis as one of several: report time and rulebook size as the primary axes, and ask whether a participation measure (registered players, clubs) can be found for at least the later decades. Say which is used in every figure.

**Recodification gaps.** Identify them early (the law-count jumps in section 2 are candidates: 1874, 1894, 1929, 1969, and probably the 2009 and later reorganisations; check). Run every density and clock result with and without them. In cricket, dropping them halved the size exponent.

## 7. Cross-sport comparison and extensions

- Report the same quantities side by side: origin shares of events, additions and net text; the group mix by era; density exponents by origin; the dispersion index; the per-site rate against size. Pre-register which differences would count as supporting or contradicting a common mechanism, because two sports with different label sets invite post hoc stories.
- Compare like with like: use only events labelled under the final vocabulary for era comparisons (the cricket lesson above), and report the labelled-sample size in every era.
- The Kimura-style question (neutral versus selected rule change) needs provision-level persistence: how long a provision survives unchanged, how often a change is reversed. Rugby trial laws provide variants that were proposed and dropped, so the student may be able to estimate fixation rates directly. See `PROJECT_SUMMARY.md` section 6.
- The cricket work found that outside pressure is rare (6% of events, 10% of net text) and has no trend. Professionalism, television, injury law and the league split may make rugby's exogenous share very different. Define "exogenous" the same way, because that is the headline contrast.

## 8. Suggested order and checkpoints

1. Week 1: read the cricket documents; audit the rugby repo (clean-up method, missing 2015, post-1997 law counts); fix the edition list and the definition of "the Laws".
2. Weeks 2-3: segmentation and law identity; run the diff on three pilot pairs and compare with a history source.
3. Week 4: taxonomy adaptation and conventions, piloted on about 100 events; agree the vocabulary with the domain expert.
4. Then: full event table, labelling with blind test sets, datasets.
5. Then: growth, origins and sensitivity; groups; density and clock; aspect trees (scrum first).
6. Last: cross-sport comparison and write-up.

Checkpoint after each step: the number of events, the share that are not changes, the label provenance table, and a sample of 20 events read by a second person.

## 9. Decisions made (2026-12-16)

- **Scope:** men's rugby union only (rugby league and women's laws are out of scope).
- **Domain expert:** Nicole Hampton, who is also the student and the owner of the rugby repo, is the main domain expert. Consequence: the blind-test protocol still works (she labels the held-out events before seeing the drafts), but she cannot also be the independent second coder. Find a second coder for the 40-60 event agreement sample (the project owner, or another person with some knowledge of the game).
- **Exposure:** primarily cumulative men's test matches; other participation measures (registered players, clubs, matches below test level) are not ruled out, so build the analysis scripts to take the exposure variable as a parameter and report results for each measure used.
- **Repo and sharing:** the rugby repo belongs to the student, so the texts and data are hers to publish. The cricket repo can be shared with her directly (fork or copy; keep the provenance and the note that the cricket labels are mostly inferred).
- **Aim:** the cross-sport comparison (section 7) is the primary goal; other ways of publishing the rugby work (a stand-alone rugby paper, a data paper, the Kimura-style fixation analysis using trial laws) remain open, so keep the rugby dataset and the code usable on their own.
- **Still to settle:** the authorship and credit plan for any joint paper; the copyright position of the World Rugby texts when redistributed (check before releasing texts publicly); who the second coder is.
