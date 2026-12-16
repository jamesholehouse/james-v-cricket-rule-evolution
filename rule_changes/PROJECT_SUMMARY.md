# How do the Laws of Cricket change? Shape, origins, mechanisms and density dependence of rule change

State at 2026-12-16. This summary covers everything done so far; `PROJECT_SUMMARY_DETAIL.md` holds every number and the full sensitivity and novel-situation analyses.
Every figure here and in Appendix A is regenerated from the final labels (588 rule-content events: endogenous rulebook 378, endogenous play 147, exogenous 37, unknown 26).
The same data are shown in several ways on purpose (by time, by matches played, by origin, by mechanism, by kind of operation); figures that appear only in the appendix are referred to by their number (A1-A4).
Other notes: `NOVELTY_AND_NARRATIVES.md`, `LABELLING_GUIDE.md`, `TAXONOMY_v1.pdf`, `HANDOFF.md`, `DENSITY_DEPENDENCE.md`, `ORG_THEORY_NOTES_A.md` and `_B.md`.

## The work in one page

**The question.** The manuscript shows how the Laws of Cricket grow (words double every 48 years in time, but grow only as matches^0.40 in matches played). This sub-project asks what makes them change: how much is housekeeping and restructuring, how much changes the rules of play, and how far the causes lie inside the game and the rulebook (endogenous) or outside it (exogenous).

**What we built.** The 43 gaps between the 44 editions (1752-2019) are broken into 1,506 change events. Each is labelled on three axes (form, driver, origin) with the evidence for the label, and also carries an operation type (addition, modification, removal, relocation). 748 events are substantive; 588 of them change what the rules require (rule content) and are the focus below.

**Findings**
1. **Shape of change.** Change is bursty, driven by a few recodifications (1884, 1947, 1980, 2000, 2010-2017). Restructuring and renumbering are a large part of the churn (244 renumbering rows, 150 restructures), but they add no net text. Essentially all net growth (188,794 characters) comes through rule-content events.
2. **Origins.** Of 588 rule-content events, 64% are endogenous to the rulebook, 25% respond to play, 6% are exogenous and 4% are unknown; by net text 54% / 34% / 10%. Play outnumbers exogenous change in all 20 alternative definitions (ratio 2.3-6.1). The exogenous share has no trend (9%, 5%, 4%, 6%, 17%, 5% by era).
3. **Additions versus changes.** 25% of events add Laws or provisions, 71% modify existing ones, 3% remove. Modifications add more net text (116,000 characters) than additions (79,000). The mix of operations is similar across origins; conflict-driven change is 82% modification.
4. **Mechanisms.** Five derived groups: holes found through play (16%), rulebook conflict (18%), norms and fairness (21%), outside pressure (7%) and maintenance (38%). Norms and fairness fall (about 50% to 10%) and conflict rises (to about 32%) in the comparably labelled sample. About 11% of events respond to novel or unlegislated situations (tier A).
5. **Density dependence (Schulz).** Rule-content change per year rises with rulebook size (0.73 [0.40, 1.05]), but births of new Laws and provisions do not (0.15 [-0.17, 0.47]); modifications carry the size dependence (1.01 [0.66, 1.37]). Without recodification gaps the contrast shrinks (additions 0.43, modifications 0.70). Conflict-driven modification is superlinear.
6. **Matches axis.** Per match played, change falls steeply in every group and operation; additions fall fastest.
7. **Not a clock.** Change is strongly episodic (dispersion 36 against 1 for a Poisson clock), except change from outside pressure once recodifications are dropped; the per-word rate falls as the book grows (exploratory genome-style reading, section 9).

**Main caveat.** Labels are mostly inferred (only 88 events have a stated cause; 182 are batch drafts). Robust: play over exogenous; no clock; additions do not saturate with size. Fragile: the rulebook-internal majority (41%-76% across definitions); the era trends in mechanism groups; the size exponents once recodifications are removed.

## 1. Data and classification

| | |
|---|---|
| Editions, gaps | 44 editions (1752-2019), 43 gaps |
| Events | 1,506: not a change 621, rule content 588, restructure 150, wording 147 (748 substantive, plus 244 Law renumbering rows) |
| Evidence | stated cause 88 events, inferred 608, derived 799 |
| Matches axis | cumulative men's matches from 1877 (26 of the 43 gaps) |

Each event has three labels plus an operation type (definitions in `LABELLING_GUIDE.md` and `TAXONOMY_v1.pdf`):
- **form**: what happened to the text (not a change, wording, restructure, rule content).
- **driver**: what prompted it, in five families (on-field play, rule interaction, external, economic, editorial) with 33 subtypes, or `unknown`.
- **origin**: where the cause lies (endogenous: play; endogenous: rulebook; exogenous; mixed; unknown). Origin is derived from the driver and follows where the cause arises. Rolling and mowing norms are endogenous to play, rain is exogenous.
- **operation type** (`event_type`): addition (new Law, new provision), modification (numeric change, revision, officiating-relevant rewording), removal (provision or Law removed), relocation, renumbering. This is independent of the three axes.

The two views of the data are complementary. The edit-type view (editorial, causal, rule-reacting, restructure, renumbering, wording; figure 2.1) shows how much of the churn is housekeeping. The three axes answer which forces act. Both are computed from the same final labels.

Rule: "no claim without evidence". `basis = stated` only if a registered source states the cause of that event; otherwise `inferred`. The label builder refuses labels without rationale and registered sources.

**How the labels were made.** Of the 588 rule-content labels, 298 were mapped from the older v0.4 scheme. For 266 events with no known cause, Claude drafted labels; five or six events per edition pair were held out as a blind test for the owner, and the rest were applied as batch labels (182). Owner-confirmed labels number 108. On the test sets Claude's first drafts agreed with the owner on the driver 2 to 4 times in 6, so the owner's judgement reshaped the conventions. Six events stay `unknown` by decision.

## 2. The shape of change: time and matches

![substantive change by edition pair](figures/01_rule_change_over_time.png)
*Figure 2.1. All 748 substantive events by edition pair, by edit type. The largest rewrites are 2010-2017 (132 events), 1947 (118), 1980 (97), 1884 (91), 2000 (63).*

![growth](figures/headline/H1_growth_and_change.png)
*Figure 2.2. The rulebook grows exponentially in time and as a power law in matches; rule-content change is bursty.*

- **Edition-to-edition churn** (2.1): most substantive events in the big code years are renumbering (pink) and restructuring (orange), which change the form of the text, not the rules. Editorial change dominates 1902; rule-reacting-to-rule change (purple) is large in 1947, 1980, 2000 and 2010-2017.
- **Growth** (2.2a, b): words double every 47-48 years in time and follow words ~ matches^0.40, as the manuscript found. Cumulative rule-content changes since 1877 scale as matches^0.73 (play-driven), 0.39 (rulebook-driven) and 0.57 (exogenous). The rate of change per match played falls as matches accumulate (A1, f2).
- **Bursts** (2.2c): rule-content events per year are dominated by recodifications (1902, 1938-47, 2000-2017); long quiet stretches (1857-1884).
- **What prompted growth.** Net text added by cause: fairness and spirit about 39,000 characters, codification 36,000, gap filling 25,000, clarification 19,000, equipment manufacture 15,000. Restructures and rewordings net to about -8,000 characters (A1, f8 and f9).

## 3. Additions versus changes

![operations](figures/forces/f14_additions_vs_changes.png)
*Figure 3.1. Operation type of the 588 rule-content events: through time, by origin, by mechanism group, and net text.*

| Operation | Events | Net text added |
|---|---|---|
| Addition (new Law 66, new provision 80) | 146 (25%) | +78,930 characters |
| Modification (numeric 214, revision 174, rewording 27) | 415 (71%) | +115,787 |
| Removal (provision 12, Law 5) | 17 (3%) | -6,127 |
| Relocation | 10 (2%) | +204 |

- **Through time** (3.1a): additions peak at the 1902 codification (12 events per year) and again in the 1930s and 2000s; modifications dominate the recent recodifications (about 27 events per year in the 2008-2010 gap).
- **By origin** (3.1b): additions are 18% of play-driven, 28% of rulebook-driven and 24% of exogenous events. The mix is similar across origins.
- **By mechanism** (3.1c): maintenance (G5) adds the most (35% additions, mainly definitions and notes); conflict repair (G2) is 82% modification and only 9% additions; holes found through play (G1) and norms (G3) are 22-24% additions.
- **Text** (3.1d): modifications add more text than additions in total (116,000 vs 79,000 characters), and play-driven additions and modifications add about the same text.

## 4. Endogenous versus exogenous

![origins](figures/headline/H2_origins.png)
*Figure 4.1. What prompted change and growth, origins through time, and range across 20 alternative definitions.*

Origin is a column in `data/final/substantive_changes.csv` (`origin`, with `driver_subtype`, `basis` and `axes_label_source` for how far to trust it). To list the exogenous changes: `form == rule_content` and `origin == exogenous` (37 events): ground and weather 11, equipment manufacture 10, medical safety 6, time saving 5, betting 4, dress 1. Examples: ball circumference reduced (1923-32), bat blade must be wood (1968-80), metal-fitted stumps flagged as dangerous (1932-39), over lengthened from four to five balls (1884-90), bets on players' runs (1755-74), wickets changed after rain (1820-23).

- **Events, additions, text.** Events: 64% rulebook, 25% play, 6% exogenous. Additions (146): 71%, 18%, 6%. Net text (188,794 characters): 54%, 34%, 10% (exogenous changes are rarer but larger: 6% of events, 10% of text).
- **No trend.** Exogenous shares by era: 9%, 5%, 4%, 6%, 17%, 5% (4.1b). The 1981-2000 peak is a handful of equipment and safety changes.
- **Convention-dependent.** Moving ground and pitch wholly to exogenous raises the exogenous share from 6% to 9%; unknowns as exogenous, to 11%. Range over 19 definitions: 3%-11% exogenous, 13%-43% play, 41%-76% rulebook (4.1c; the full 20-scenario sensitivity is in section 8).
- More views (A1): origin through time and by era (f1); driver subtypes (f3); driver mix by era (f4); forms through time (f7); additions by origin (f8); net text by cause (f9).

## 5. Five mechanisms of rule change

The driver subtypes are grouped by what kind of exploration put pressure on the rulebook. The grouping is **derived** by one editable table in `scripts/23_dynamics_groups.py`.

| Group | What it means | Driver subtypes | Events |
|---|---|---|---|
| G1 holes found through play | a case or tactic the rules did not cover | gap_filling, single_incident, recurring_situation, bowling_innovation, tactic_abuse, equipment_exploit | 93 (16%) |
| G2 conflict inside the rulebook | two provisions clash, or one change forces another | conflict_resolution, consequential | 103 (18%) |
| G3 norms, fairness, tuning of practice | what the game should be like; adjusting established practice | fairness_spirit, avoid_draws, bowler_batsman_balance, legislated_practice, quality_of_play, elasticity_for_conditions, rolling and mowing norms | 124 (21%) |
| G4 outside pressure | forces from outside the game | equipment, medical, dress, legal, betting, time saving, fixtures, professionalism, weather | 39 (7%) |
| G5 maintenance and articulation | making existing rules clear, defined, consolidated | clarification, codification, notes revision, drafting omission, consolidation | 223 (38%) |
| unclassified | no cause found | no_cause_stated | 6 |

![dynamics](figures/forces/f12_dynamics_groups.png)
*Figure 5.1. Mechanism groups by era, accumulation with matches played, rate per match, and shares among v1.0-labelled events only.*

- Panel a uses all labels; panel d uses only events labelled under v1.0 (n = 17, 25, 11, 83, 37, 117 per era). **Use panel d for era comparisons.** The 298 labels mapped from the older v0.4 scheme could not use `gap_filling`, `recurring_situation` or `legislated_practice` because v0.4 had no such options. A relabelling of those 298 under v1.0 is the fix and is not yet done.
- In the comparable sample, **G3 falls from about half of all change before 1932 to about 10% after 2000**, while **G1 rises from about 17% to about 31%** and **G2 jumps to 32% in 2001-2020**. Counts before 1932 are small.
- Moving a single subtype between groups changes shares by a few points; the one large move is clarification into G1 (G1 doubles). We keep it in G5 because a clarification adds no new situation to the game.

### 5.1 Rules responding to novel or unlegislated situations

![novel situations](figures/forces/f11_novel_situations.png)
*Figure 5.2. Tiers A (gap filling, single incident, recurring situation), B (adds player innovation, tactic abuse, equipment exploit) and C (adds equipment, medical, dress).*

- Tier A is 67 of 588 events (11%), B 93 (16%), C 111 (19%). Of 146 additions, 18 are tier A. `gap_filling` is 52 of the 67 and 39 of those 52 are batch labels (applied by default for a new ruling on a case the old text left open).
- The apparent rise by era (11%, 5%, 2%, 14%, 19%, 15%) is largely a labelling artefact: 78 of the 89 events in 1885-1932 carry v0.4 labels. Among v1.0-labelled events the share is flat: 18%, 16%, 18%, 25%, 22%, 22%.
- Growth with matches (1877 on): cumulative tier A scales as matches^0.79 against 0.67 for all events, but in the comparable subset 0.78 against 0.91, so there is no robust evidence that novel-situation rules grow faster or slower than other change. Per match played tier A falls as matches^-0.62 [-0.99, -0.25] (non-A -0.81 [-1.02, -0.60]).

## 6. Density dependence: Schulz's lens

Schulz (1998, *Limits to bureaucratic growth: the density dependence of organizational rule births*) argues that rule births in organisations rise and then fall as the rulebook fills. We test this with Poisson models of events per gap, with gap length as exposure and rulebook size (words) or matches played as the density measure.

![density](figures/headline/H3_density_dependence.png)
*Figure 6.1. Exponents of change rate on rulebook size and on matches played, by origin and mechanism group.*

![density by operation](figures/forces/f15_density_by_operation.png)
*Figure 6.2. The same exponents separately for additions (births), modifications and removals.*

- **No saturation in births.** New Laws and provisions do not depend on size (0.15 [-0.17, 0.47]); this holds within play-driven (-0.02), rulebook-driven (0.21) and exogenous (0.03) events and in every mechanism group with enough events.
- **Modifications track size.** Modification per year rises in proportion to size (1.01 [0.66, 1.37]), so the per-word revision rate does not depend on size. Total rule-content change is 0.73 [0.40, 1.05]. Without recodification gaps the contrast shrinks: additions 0.43 [0.07, 0.78], modifications 0.70 [0.36, 1.05], so the "births flat, revisions proportional" statement is fragile.
- **Conflict is superlinear** (G2 modifications 2.21 [1.44, 2.97]; total G2 1.79 [1.17, 2.40], 1.33 [0.83, 1.83] without recodifications). A plausible reading is that conflicts scale with the number of interacting provisions. Hypothesis only.
- **Per match played** every group's rate falls (exponent -0.3 to -1.0); additions fall fastest (-1.15 [-1.45, -0.85]) against modifications (-0.66 [-0.85, -0.47]).
- **Aspect-level analysis** (`DENSITY_DEPENDENCE.md`): births per provision show no clear density dependence (+0.1); density and time are collinear (r 0.7-0.9); births rise when other provisions are suspended in the same gap (recycling, Schulz's H5); new Laws do not shrink as the code fills; births burst at 1902, 1914 and 2000. Birth-rate figures: A2.
- **Fragility.** All exponents are descriptive, not causal. Few events per gap, recodification bursts, and collinearity of size with time limit what they say.

### 6.1 Evolving trees of regulation for individual aspects

Five aspects (L.B.W., no-ball, wide ball, follow-on, declaration) were rebuilt by hand as content trees at every edition, with what each change meant in practice and its cause label (`data/aspects/`). Tree size grows from 5-6 nodes at first appearance to L.B.W. 24, no-ball 58, wide 23, follow-on 15, declaration 19 (2019); mean branching 1.6-2.8, depth 3-4.

![LBW tree](figures/aspects/lbw_tree_annotated.png)
*Figure 6.3. L.B.W. tree, 1774-2019: nodes coloured by year of introduction, numbered reasons from the cause labels. The other four aspects and the branching and growth comparisons are in A4.*

## 7. Model-system regularities

Cricket gives one rule-maker, a complete archive, a bounded domain, an external count of play (matches), and rare shocks. The regularities that are portable to other regulation (and to the agent-based model of rule growth): words double every 48 years; words ~ matches^0.40; rate of change per match falls with matches played; exogenous events are a few percent of change and carry about a tenth of the text; recodifications dominate. Era hazards by driver subtype and by matches are in `data/final/forces_by_era.csv`. Figures: A1 (f2, f6).

## 8. Sensitivity to our definitions

![sensitivity](figures/forces/f10_sensitivity.png)
*Figure 8.1. Twenty scenarios and a random-misclassification test.*

`scripts/21_sensitivity.py` changes one convention at a time (origin conventions, which events count as rule content, which labels are trusted) and recomputes the headline quantities.
- **Robust:** play outnumbers exogenous in every scenario (ratio 2.3-6.1, baseline 4.0). Exogenous share 3.5%-11.4% (18.5% only for the constructed causal core). Random misclassification of batch labels moves shares by about 2 points at most; the risk is systematic conventions, not random error.
- **Moderately sensitive:** the play share ranges from 13.5% to 42.7% (16% if `fairness_spirit` is not counted as endogenous play; 34% if `gap_filling` is attributed to play; 43% in the trusted subset).
- **Fragile:** "most change is rulebook-internal" (baseline 64%): 47% if consequential and conflict resolution are treated as unknown origin, 41% in the trusted subset, 76% among medium or high confidence events.
- **Density:** the size exponent is positive in all scenarios but roughly halves when recodification gaps are dropped (0.73 to 0.41 [0.04, 0.78]).
- **Not covered:** the form definition (is a rewording that might change officiating rule content?) needs a second coder.

## 9. Rules and genomes: a neutral versus adaptive reading (exploratory)

Kimura's neutral theory says most fixed substitutions are not selected, and the rate of neutral fixation equals the mutation rate, independent of population size. It gives a clock; selection shows as departures from it. Analogies: provision or Law as site; a proposed change as mutation; adoption into a printed edition and survival as fixation; rule-content events per gap as substitution rate; changes that alter requirements versus rewordings as non-synonymous versus synonymous; notes, definitions and clarifications that add text without new requirements (G5) as non-coding genome.

![neutral](figures/forces/f13_neutral_vs_adaptive.png)
*Figure 9.1. Non-synonymous share; clock test; per-site rate against size.*

- **a.** Of rule-content plus wording events, 61%-92% (by era) alter requirements. Rough guide only (depends on diff granularity).
- **b. The clock is rejected.** Events per gap are over-dispersed (index 36 overall, 24 without recodifications; G5 25 and 34, G2 19 and 5, G1 16 and 3). The exception is outside pressure: G4 2.0, falling to 1.05 (p = 0.39, 18 events) without recodifications.
- **c.** Events per 1,000 words per year fall with size (log-log slope -0.32). Modifications alone have a per-word rate that does not depend on size (exponent 1.01), so the decline comes from the births, which do not scale with size.
- **Cannot yet say:** provision-level fixation (lifetimes, reversals, Law-level rate heterogeneity). We have this only for the five aspect trees. This is the parked Kimura project; the groups in section 5 are the rule-type categories.

## 10. Narratives and a possible collaboration

| Narrative | Evidence now | Status |
|---|---|---|
| A. The rulebook is mostly a self-organised system: internal logic (maintenance, conflict, norms) produces most change | 64% of events, 54% of text; fragile to definitions | defensible as "about half to two thirds" |
| B. Outside shocks are rare but large | 6% of events, 10% of text; no trend | supported |
| C. Change is episodic, not a clock; recodifications dominate | dispersion 36; 1884, 1902, 1947, 1980, 2000 bursts | supported |
| D. The mix of mechanisms shifts from tuning norms to repairing internal conflict | G3 about 50% to 10%; G2 12% to 32% | suggestive; small early samples; relabelling needed |
| E. Density dependence differs from Schulz: births do not saturate, modification tracks size, conflict is superlinear | sections 3 and 6 | descriptive; collinear with time; weaker without recodifications |
| F. Additions and modifications behave differently | additions flat with size, fall fastest per match; modifications proportional to size | new; check against recodification removal |
| G. Rule change as molecular evolution: clock rejected, per-word rate of modification size-independent | section 9 | exploratory; needs provision-level data |

What is new relative to histories of the Laws and the whole-code manuscript: a complete, evidence-tagged event table across 268 years; an explicit endogenous/exogenous axis with sensitivity analysis; separate additions, modifications and removals; and the match-count axis. See `NOVELTY_AND_NARRATIVES.md`.

**For a conversation with Schulz.** The natural pitch is narratives E and F: a 268-year archive from a single rule-maker in which every rule change carries a cause label and an evidence grade, so births and revisions can be related to density and to what prompted them; and a regime where births do not saturate while revisions scale with size. Open questions: whether revisions and births should obey the same density logic, and how to define the organisational demand for rules in a code that is revised rather than created.

## 11. Limits and next steps

**Limits.** Labels are mostly inferred (88 stated, 182 batch drafts unreviewed); events are grouped diff records, not rules; edition labels can lag by one edition; recodifications inflate counts; the matches axis starts in 1877; word counts come from AI-cleaned texts; era comparisons before 1932 rest on labels mapped from the older vocabulary.

**Next steps, in order of value**
1. Relabel the 298 mapped rule-content events under v1.0 (blind test set, then batch) so eras are comparable.
2. A second coder on 40-60 events, for agreement and for the form definition.
3. Provision lifetimes, reversals and Law-level rate heterogeneity (the Kimura step); revision hazard per Law.
4. Re-run the density and growth results under the sensitivity scenarios, including additions and modifications separately.
5. A related-work search and the special-issue abstract (the owner's; abstract due 15 April 2027, paper 1 September 2027).
6. Republish the two claude.ai pages (still show v0.4 categories).

## 12. Reproduce

```bash
.venv/bin/python rule_changes/scripts/08_build_labels.py && .venv/bin/python rule_changes/scripts/09_build_datasets.py
.venv/bin/python rule_changes/scripts/10_make_plots.py          # figures 01-13
.venv/bin/python rule_changes/scripts/12_density_dependence.py; .venv/bin/python rule_changes/scripts/13_births_vs_time_loglog.py
.venv/bin/python rule_changes/scripts/19_forces_figures.py      # f1-f9, forces tables
.venv/bin/python rule_changes/scripts/21_sensitivity.py         # f10
.venv/bin/python rule_changes/scripts/22_novel_situations.py    # f11
.venv/bin/python rule_changes/scripts/23_dynamics_groups.py     # f12
.venv/bin/python rule_changes/scripts/24_neutral_vs_adaptive.py # f13
.venv/bin/python rule_changes/scripts/26_additions_vs_changes.py # f14, f15
.venv/bin/python rule_changes/scripts/25_headline_figures.py    # H1-H3
.venv/bin/python rule_changes/scripts/11_aspect_trees.py; .venv/bin/python rule_changes/scripts/15_lbw_annotated_tree.py; .venv/bin/python rule_changes/scripts/16_annotated_trees.py
.venv/bin/python rule_changes/scripts/20_summary_pdf.py         # this document as PDF
```
Run from the repo root. Every figure also exists as a vector PDF next to its PNG.

## Appendix A. Figure appendix

Every figure also exists as a vector PDF next to its PNG. All are regenerated from the final labels.

### A1. Forces, origins and growth (more views of sections 2, 4 and 7)
![Rule-content events through time by origin, and by era.](figures/forces/f1_origin_through_time.png)
*Rule-content events through time by origin, and by era.*

![Forces against matches played (1877 on): cumulative change and rate per match, by origin.](figures/forces/f2_forces_vs_matches.png)
*Forces against matches played (1877 on): cumulative change and rate per match, by origin.*

![Rule-content events by driver subtype, coloured by origin.](figures/forces/f3_driver_subtypes.png)
*Rule-content events by driver subtype, coloured by origin.*

![Driver mix by era.](figures/forces/f4_driver_by_era.png)
*Driver mix by era.*

![Forms of change (rule content, restructure, wording) through time.](figures/forces/f7_forms_through_time.png)
*Forms of change (rule content, restructure, wording) through time.*

![What prompted growth: new Laws and provisions by origin, through time and by cause.](figures/forces/f8_additions_by_origin.png)
*What prompted growth: new Laws and provisions by origin, through time and by cause.*

![Net characters of text added, by cause and by era.](figures/forces/f9_growth_by_cause.png)
*Net characters of text added, by cause and by era.*

![Model-system regularities: words against time (doubling time) and against matches played (power law).](figures/forces/f6_model_system_regularities.png)
*Model-system regularities: words against time (doubling time) and against matches played (power law).*


### A2. Density dependence and births (more views of section 6)
![Rate of rule-content change against rulebook size and matches, by origin, with Poisson fits.](figures/forces/f5_density_by_origin.png)
*Rate of rule-content change against rulebook size and matches, by origin, with Poisson fits.*

![Birth rate of provisions against density (aspect level).](figures/density/d1_birth_rate_vs_density.png)
*Birth rate of provisions against density (aspect level).*

![The same, reliable editions only.](figures/density/d1b_birth_rate_vs_density_reliable.png)
*The same, reliable editions only.*

![Rulebook growth and births through time.](figures/density/d2_growth_and_births.png)
*Rulebook growth and births through time.*

![Density coefficients from the birth models.](figures/density/d3_density_coefficients.png)
*Density coefficients from the birth models.*

![Size of new Laws against the size of the code.](figures/density/d4_size_of_new_laws.png)
*Size of new Laws against the size of the code.*

![Births against time, log-log, cumulative and per-gap rate.](figures/density/d5_births_vs_time_loglog.png)
*Births against time, log-log, cumulative and per-gap rate.*


### A3. Edition-to-edition change: records, additions, subtractions, structure
![Additions of passages (record level).](figures/02_additions.png)
*Additions of passages (record level).*

![Subtractions of passages (record level).](figures/03_subtractions.png)
*Subtractions of passages (record level).*

![Mergers of Laws and provisions.](figures/04_mergers.png)
*Mergers of Laws and provisions.*

![Splits of Laws and provisions.](figures/05_splits.png)
*Splits of Laws and provisions.*

![Changes with a cause, on a timeline.](figures/06_interesting_events.png)
*Changes with a cause, on a timeline.*

![Rulebook growth against amount of change.](figures/07_growth_vs_change.png)
*Rulebook growth against amount of change.*

![The most-changed Laws.](figures/09_most_changed_laws.png)
*The most-changed Laws.*

![Composition of change by era.](figures/10_composition_by_era.png)
*Composition of change by era.*


### A4. Evolving trees for individual aspects (more views of section 6.1)
![L.B.W. tree at every edition.](figures/aspects/lbw_tree_evolution.png)
*L.B.W. tree at every edition.*

![No-ball: annotated tree (nodes coloured by year of introduction, numbered reasons).](figures/aspects/noball_tree_annotated.png)
*No-ball: annotated tree (nodes coloured by year of introduction, numbered reasons).*

![Wide ball: annotated tree.](figures/aspects/wide_tree_annotated.png)
*Wide ball: annotated tree.*

![Follow-on: annotated tree.](figures/aspects/followon_tree_annotated.png)
*Follow-on: annotated tree.*

![Declaration: annotated tree.](figures/aspects/declare_tree_annotated.png)
*Declaration: annotated tree.*

![Branching distributions compared across the five aspects.](figures/aspects/aspects_branching_compare.png)
*Branching distributions compared across the five aspects.*

![Growth and dispersion of the aspect trees.](figures/aspects/aspects_growth_dispersion.png)
*Growth and dispersion of the aspect trees.*

