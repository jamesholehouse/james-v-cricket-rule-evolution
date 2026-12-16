# Novelty and narratives: what is new here, and the stories the data can support

Working note for the write-up (2026-12-14). It collects the ideas we have had for what is novel about the rule-change dataset, the narratives that
different parts of the evidence support, and how this work differs from the existing cricket-Laws work. Numbers are from `PROJECT_SUMMARY.md` and
the CSVs in `data/final/`. Claims are marked **[solid]** (counted directly from the data), **[depends on labels]** (depends on our inferred
classification) or **[idea]** (not yet tested).

## 1. What is new

### 1.1 A cause-labelled record of change, not only a measure of size or structure
The existing quantitative work on the Laws (the Chia et al. manuscript, arXiv 2607.05586, per its abstract) measures the rulebook as a text, tree and
network: size growth in time and in matches played, Zipf-Mandelbrot word statistics, tree depth and branching, and cross-reference networks. That asks
*how the rulebook grows and is organised*. The present dataset asks *what changed between each pair of editions, at what level, and why*:
1,506 change events across 43 edition gaps, each with a form, a driver and an origin, an evidence basis and a confidence.
- **[solid]** It is event-level: every change is a row with old and new text, not an edition-level aggregate.
- **[solid]** Every causal claim carries a `basis` (stated, attributed, inferred, conjecture, derived, none), so "what a source says" is separated from
  "what we infer". 88 events have a stated cause; 6 substantive changes stay `unknown` because no cause could be found.

### 1.2 A three-axis taxonomy that separates what happened, what prompted it and where the cause lies
Form (what happened to the text) x driver (what prompted it) x origin (endogenous or exogenous). Most studies of rule change collapse these, so
"rule changes are mostly editorial" and "rule changes are mostly caused by play" cannot both be stated and compared. Here:
- **[solid]** Of 1,506 events, 621 are not changes at all (transcription and edition artefacts), 147 are rewordings, 150 are restructures and only
  588 change what a rule requires. The first thing the data teaches is how much apparent change is not change.
- **[depends on labels]** Of the 588 rule-content changes, 378 (64%) are endogenous to the rulebook (clarification, consequential changes, gap filling),
  147 (25%) respond to events in play, 37 (6%) come from outside the game, and 26 (4%) are of unknown origin.

### 1.3 A unit of analysis for rule evolution: the individual aspect tree
Five aspects (L.B.W., no-ball, wide ball, follow-on, declaration) were rebuilt by hand as content trees across every edition (nodes, parents, and
what each change meant in practice), then linked to the labelled events. This gives, for a single piece of regulation, its whole history as an evolving
tree with the reasons attached (annotated tree PDFs in `figures/aspects/`). No other cricket treatment does this.

### 1.4 Bridges to theories of rule dynamics
- Schulz-style density dependence of rule births, with the density measured as rulebook size, and by origin (new here: we can split births and revisions
  by cause). See section 3.
- Kimura-style fixation dynamics of rules (selection coefficients of rules; see 3.5): not started, parked as a separate project.
- Input to an agent-based model of rule growth: `data/final/forces_by_era.csv` is a table of observed event rates by driver subtype and era,
  intended as targets for the mechanisms in `agent-based-model-rule-growth` (see 3.4).

## 2. Distinguishing this work from other work on cricket's laws

| | Histories and commentaries (Rait Kerr 1950; MCC and ACS accounts; Wikipedia; Cricinfo timelines) | Chia et al. manuscript (whole-code statistics) | This dataset |
|---|---|---|---|
| Unit | selected, famous changes | edition (whole text, tree, network) | each change between consecutive editions (1,506 events; 588 substantive) |
| Question | what happened and who decided | how the rulebook grows and is structured | what changed, at what level, and why |
| Causes | narrative, often implicit | not addressed | explicit label with evidence basis and confidence |
| Method | prose and chronology | statistical physics of text and networks | event extraction, taxonomy, evidence registry, human-in-the-loop labelling |
| Completeness | chronologies list what the author judged important (Rait Kerr's list has 138 serials to 1947) | all 44 editions | all 43 gaps from 1744 to 2019, including changes no history mentions |

The distinction follows from the level of detail: because every event is a row, the dataset can be tested against a historian's list (our diff found
all 11 of 11 pilot-pair entries in Rait Kerr), can reveal changes that no history records, and can count the non-changes (621 events are artefacts).
We have not checked the literature beyond a short web search and the project's own reading notes, so a proper related-work search should precede the write-up.
Relevant adjacent literatures we have read (notes in `ORG_THEORY_NOTES_A.md`, `ORG_THEORY_NOTES_B.md`): Schulz on rule dynamics, Jennings et al. on legal
rule evolution, Copeland and Babiak on sport rule learning.

## 3. Narratives the evidence can support

Each narrative lists the evidence, the figure, and what would weaken it.

### 3.1 "The Laws are mostly maintained from the inside" [depends on labels]
- 64% of rule-content changes are endogenous to the rulebook, 25% respond to play, 6% to outside forces.
- Figures: `figures/forces/f1_origin_through_time.png`, `f3_driver_subtypes.png`.
- Sensitivity (`PROJECT_SUMMARY.md` 4.6): the majority claim is the most fragile result. Rulebook-internal share is 64% at baseline, 47% if consequential and conflict-resolution events are treated as unknown origin, and 41% in the trusted subset of owner-labelled or stated-cause events. Present it as "about half to two thirds", not as a firm majority.
- Weakens it: the rulebook share is dominated by `clarification_umpire_workability`, `consequential` and `codification_definition`, whose cause is
  often the act of rewriting itself (2000, 2008-10, 2017 recodifications). Counting events rather than rules inflates recodification years.
- Defensible form of the claim: whatever the rulebook-internal share, play-driven changes outnumber outside forces about four to one (147 to 37).

### 3.2 "Play, not society, shapes the rules" [depends on labels]
- 147 play-driven changes against 37 exogenous; the largest play subtypes are `fairness_spirit` (53), `bowler_batsman_balance` (24), `tactic_abuse` (20).
- Exogenous causes are specific and enumerable: ground and weather (11), equipment manufacture (10), medical safety (6), time saving (5), betting (4), dress (1).
- The exogenous share is not rising monotonically (1800-49: 12%, 1850-1949: 2-3%, 1980-99: 14%, 2000-19: 7%), so there is no simple trend toward more outside influence.
- Weakens it: whether the pitch is part of the game was a judgement call (decided 2026-12-13: ground and pitch counts as endogenous except rain and wet-ground cases);
  alternative conventions shift about 15 events from play to exogenous (share of known-origin changes that are exogenous: 4.6% to 9.3%; see the sensitivity analysis).

### 3.3 "Rule change scales with the size of the rulebook, but births do not" [partly solid]
- Poisson regressions with the gap length as exposure (`data/final/forces_fits.csv`, `figures/forces/f5_density_by_origin.png`): rule-content changes per year rise with the
  number of words in the previous edition with exponent 0.73 [0.40, 1.05]; against cumulative matches (1877 on) 0.35 [0.11, 0.59]. Births (new Law or provision) show no
  dependence: 0.15 [-0.17, 0.47] on size, -0.19 [-0.54, 0.15] on matches.
- Origins behave alike: play 0.67, rulebook 0.79, exogenous 0.66 on rulebook size; all confidence intervals overlap, so we cannot say that exogenous changes scale differently.
- Share of rule-content events that are births: 18% for play-driven, 28% for rulebook-driven, 24% for exogenous (Fisher test for play vs others p = 0.04; exploratory, one of several comparisons).
- Weakens it: size and time are strongly correlated (the earlier aspect-level work found density and time inseparable, `DENSITY_DEPENDENCE.md`), recodification editions create
  bursts, and words in an edition depend on OCR clean-up. Read the exponents as descriptive.

### 3.4 "A regulatory system with a small number of recurring mechanisms" (for the agent-based model)
The 588 rule-content changes fall into a small number of driver subtypes, each with a rate per year and per 1000 matches that can be read off `forces_by_era.csv`.
For the model this suggests:
- an endogenous clock (rule interaction and editorial changes that follow from other changes: consequential 96, gap filling 52, conflict resolution 7),
- a stochastic stream of play-driven problems (fairness, balance, tactics, incidents) that decelerates per match, and
- a rare, bursty exogenous stream (equipment, medicine, weather).
- Targets to match: words grow exponentially in time (doubling time about 48 years) and as matches^0.40; cumulative rule-content changes since 1877 scale as matches^0.73 (play), 0.39 (rulebook), 0.57 (exogenous) (`f6_model_system_regularities.png`, `f2_forces_vs_matches.png`).
- Weakens it: these are descriptive power laws on 26 edition gaps with a matches axis.

### 3.5 "Cricket as a model system for regulatory evolution" [idea]
Why cricket: a single rule-making body over 268 years, a complete archive, a bounded domain with a known physical process (the match), an external count of play (matches played),
and rare outside shocks. The same measurements (rate against size, cause-origin split, tree branching, cross-reference networks) could be repeated on other regulation (the
companion US Code dataset, SI Fig. S14, is already in the paper). Fixation dynamics (below) would add a population-genetic reading.

### 3.6 Kimura-style fixation dynamics of rules [idea; stored for a separate project]
Owner's idea (2026-12-14): treat each rule version as a variant that can spread, persist or be lost, and ask which kinds of rules carry which selection coefficients, as in Kimura's
neutral theory. Possible inputs: provision lifetimes and reversals from the aspect trees (for example rules introduced and then reversed, such as stumping off a no-ball, 1912 to 1947),
persistence of provisions across recodifications, and the driver and origin labels as covariates. First step: quantify persistence and reversal of provisions in the five aspect trees.

## 4. Candidate framings for the paper (to choose between)

1. **Data paper.** The dataset, the taxonomy, the evidence registry and how it was built, with the validation against Rait Kerr. Strongest for reuse.
2. **Endogenous versus exogenous change in a rulebook.** The special-issue angle (European Journal of Risk Regulation, abstract due 15 April 2027; full paper 1 September 2027): how far does a long-lived
   regulatory system change in response to the world, and how far to itself? Uses sections 3.1 to 3.3.
3. **Model system.** Cricket as a testbed for regulatory evolution theory, with the agent-based model as the generative counterpart (3.4, 3.5).
4. **Method note.** Human-in-the-loop labelling with a blind test set, written down as a protocol (test-set scores: driver agreement of Claude with the owner was about 2/6 to 4/6, subtype lower).

## 5. Things to do before the claims can be firm
- Human review of the 182 batch-labelled rule-content events (`axes_label_source = inferred_batch_*`); the sample of 8 the owner checked agreed.
- Done (first version): sensitivity of the origin shares to 20 definitional scenarios (`scripts/21_sensitivity.py`). Still to do: per-era sensitivity, the form definition (needs the second coder), and the choice of which scenarios the owner wants reported.
- A second coder on a random sample, to give an agreement figure.
- A related-work search beyond the notes in this repository.

## Added 2026-12-16: additions versus modifications
Narrative: additions and modifications behave differently. Additions (146 events) do not depend on rulebook size (0.15 [-0.17, 0.47]) and fall fastest per match played (-1.15); modifications (415) track size (1.01 [0.66, 1.37]) and carry more net text (116,000 vs 79,000 characters). Caveat: without recodification gaps the exponents are 0.43 (additions) and 0.70 (modifications), so the contrast is not robust. Relevant to Schulz, who studied births. Details: `PROJECT_SUMMARY_DETAIL.md` section 4.9.
