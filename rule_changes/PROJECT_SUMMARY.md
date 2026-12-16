# How do the Laws of Cricket change? Origins, dynamics and a genome-style reading of rule evolution

State at 2026-12-15. This is the short summary; `PROJECT_SUMMARY_DETAIL.md` holds every number and the full sensitivity and novel-situation analyses.
Figures not shown in the main text are in Appendix A (all regenerated on 2026-12-16 from the final labels). Other notes: `NOVELTY_AND_NARRATIVES.md`, `LABELLING_GUIDE.md`, `TAXONOMY_v1.pdf`, `HANDOFF.md`, `DENSITY_DEPENDENCE.md`, `ORG_THEORY_NOTES_A.md` and `_B.md`.

## The work in one page

**The question.** The manuscript shows how the Laws of Cricket grow (words double every 48 years in time, but grow only as matches^0.40 in matches played). This sub-project asks what makes them change, and how far the causes lie inside the game and the rulebook (endogenous) or outside it (exogenous).

**What we built.** The 43 gaps between the 44 editions (1752-2019) are broken into 1,506 change events. Each is labelled on three axes (form, driver, origin) with the evidence for the label. 588 events change what the rules require (rule content); these are the events analysed below.

**Six results**
1. **Most change is internal to the rulebook, not caused by the outside world.** Of 588 rule-content events, 64% are endogenous to the rulebook, 25% respond to play, 6% are exogenous and 4% are unknown. By net text added the split is 54% / 34% / 10% (exogenous changes are rarer but larger). Play outnumbers exogenous change in every one of 20 alternative definitions we tried (ratio 2.3 to 6.1).
2. **Five mechanisms drive change** (derived from the driver subtypes): holes found through play (16%), conflict inside the rulebook (18%), norms and fairness (21%), outside pressure (7%) and rulebook maintenance (38%). Their mix shifts: norms and fairness fall and conflict rises in recent decades.
3. **The exogenous fraction is small and has no trend.** Share of events by era: 9%, 5%, 4%, 6%, 17%, 5%.
4. **Density dependence (Schulz).** Rule-content change per year rises with rulebook size, with an exponent of 0.73 [0.40, 1.05] (roughly proportional to size), but births of new Laws and provisions do not (0.15 [-0.17, 0.47]). Conflict-driven change is superlinear (1.79 [1.17, 2.40]). Per match played, change falls steeply as matches accumulate.
5. **Rule change is not a constant-rate clock.** It is strongly episodic (dispersion index 36 against 1 for a Poisson clock; 24 after dropping recodification gaps). The one exception is outside pressure, whose rate is clock-like once recodifications are dropped (dispersion 1.05, 18 events).
6. **A genome-style reading is promising but not yet tested.** Section 6 sets out the analogy and which tests the current data can and cannot support.

**Main caveat.** Labels are mostly inferred: only 88 events have a source that states the cause, and 182 labels are batch drafts. The robust claims are the ordering "play over exogenous" and the "no clock" result. The claim "the majority is rulebook-internal" is fragile (41% to 76% across definitions).

## 1. Data and classification

| | |
|---|---|
| Editions, gaps | 44 editions (1752-2019), 43 gaps |
| Events | 1,506: not a change 621, rule content 588, restructure 150, wording 147 |
| Evidence | stated cause 88 events, inferred 608, derived 799 |
| Matches axis | cumulative men's matches from 1877 (26 of the 43 gaps) |

Each event has three labels (full definitions in `LABELLING_GUIDE.md` and `TAXONOMY_v1.pdf`):
- **form**: what happened to the text (not a change, wording, restructure, rule content).
- **driver**: what prompted it, in five families (on-field play, rule interaction, external, economic, editorial) with 33 subtypes, or `unknown`.
- **origin**: where the cause lies (endogenous: play; endogenous: rulebook; exogenous; mixed; unknown). Origin is derived from the driver and follows where the cause arises, not the subtype name. For example, rolling and mowing norms are endogenous to play, while rain is exogenous.

Rule: "no claim without evidence". `basis = stated` only if a registered source states the cause of that event. Otherwise the label is `inferred` and flagged.

**How the labels were made.** Of the 588 rule-content labels, 298 were mapped across from the older v0.4 scheme. For the 266 events with no known cause, Claude drafted labels; five or six events per edition pair were held out as a blind test for the owner, and the rest were applied as batch labels (182). Owner-confirmed labels number 108. On the test sets Claude's first drafts agreed with the owner on the driver 2 to 4 times in 6, so the owner's judgement reshaped the conventions. Six events stay `unknown` by decision.

## 2. Where the rulebook grows, and what prompted it

![growth](figures/headline/H1_growth_and_change.png)

- Words double every 47-48 years in time and follow words ~ matches^0.40, as the manuscript found (a, b). Change is not steady: rule-content events per year are dominated by a few recodifications (1902, 1938-47, 2000-2017; c).
- **What prompted growth** is asked three ways in H2a. Events: 64% rulebook, 25% play, 6% exogenous. Additions (146 new Laws or provisions): 71%, 18%, 6%. Net text added (188,794 characters): 54%, 34%, 10%. Essentially all net growth comes from rule-content events; restructures and rewordings net to about -8,000 characters.
- By cause, the largest text contributors are fairness and spirit (about 39,000 characters), codification (36,000), gap filling (25,000), clarification (19,000) and equipment manufacture (15,000).

![origins](figures/headline/H2_origins.png)

## 3. Endogenous versus exogenous: how to see it

Origin is a column in `data/final/substantive_changes.csv` (`origin`, plus `driver_subtype`, `basis` and `axes_label_source` for how far to trust it). To list the exogenous changes: filter `form == rule_content` and `origin == exogenous` (37 events). They are ground and weather 11, equipment manufacture 10, medical safety 6, time saving 5, betting 4 and dress 1. Examples:
- ball circumference reduced (1923-32, equipment manufacture); the bat blade must be wood (1968-80, equipment);
- stumps with metal fittings flagged as dangerous (1932-39, medical safety);
- over lengthened from four to five balls (1884-90, time saving); bets on players' runs (1755-74, betting);
- change of wickets after rain (1820-23, ground and weather).

Three points matter for interpretation.
- **Exogenous is a convention-dependent category.** Moving ground and pitch wholly to exogenous raises the exogenous share from 6% to 9%; treating unknowns as exogenous raises it to 11%. Across the 19 alternative definitions (excluding a constructed causal-core case) it ranges from 3% to 11% (H2c above).
- **Endogenous play is also fragile**: 13% to 43% (the top is a trusted subset, which over-represents causal changes). Treating `fairness_spirit` as non-play drops it from 25% to 16%.
- **No trend toward exogenous change**: shares by era are 9%, 5%, 4%, 6%, 17%, 5% (H2b). The 1981-2000 peak is a handful of equipment and safety changes.

## 4. Five dynamics of rule change

Instead of a cause for each event, the driver subtypes are grouped by what kind of exploration put pressure on the rulebook. The grouping is **derived** by one editable table in `scripts/23_dynamics_groups.py`, so it can be varied without relabelling.

| Group | What it means | Driver subtypes | Events |
|---|---|---|---|
| G1 holes found through play | a case or tactic the rules did not cover | gap_filling, single_incident, recurring_situation, bowling_innovation, tactic_abuse, equipment_exploit | 93 (16%) |
| G2 conflict inside the rulebook | two provisions clash, or one change forces another | conflict_resolution, consequential | 103 (18%) |
| G3 norms, fairness and tuning of practice | what the game should be like; adjusting established practice | fairness_spirit, avoid_draws, bowler_batsman_balance, legislated_practice, quality_of_play, elasticity_for_conditions, rolling and mowing norms | 124 (21%) |
| G4 outside pressure | forces from outside the game | equipment, medical, dress, legal, betting, time saving, fixtures, professionalism, weather | 39 (7%) |
| G5 maintenance and articulation | making existing rules clear, defined, consolidated | clarification, codification, notes revision, drafting omission, consolidation | 223 (38%) |
| unclassified | no cause found | no_cause_stated | 6 |

![dynamics](figures/forces/f12_dynamics_groups.png)

- Panel a uses all labels; panel d uses only events labelled under v1.0 (n = 17, 25, 11, 83, 37, 117 per era). **Use panel d for era comparisons.** The 298 labels mapped from the older v0.4 scheme could not use `gap_filling`, `recurring_situation` or `legislated_practice`, because v0.4 had no such options. That produces artefacts in panel a, for example a tiny G1 before 1932. A relabelling of those 298 events under v1.0 is the fix and is not yet done.
- In the comparable sample, **G3 (norms and fairness) falls from about half of all change before 1932 to about 10% after 2000**, while **G1 (holes) rises from about 17% to about 31%** and **G2 (conflict) jumps to 32% in 2001-2020**. The early rulebook was being tuned to what the game should be; the later rulebook is being repaired where its own parts collide and where play finds holes. Counts before 1932 are small.
- Moving a single subtype between groups changes shares by a few points; the one large move is `clarification_umpire_workability` into G1 (G1 doubles). We keep it in G5 because a clarification adds no new situation to the game.

## 5. Density dependence: Schulz's lens

Schulz (1998, *Limits to bureaucratic growth: the density dependence of organizational rule births*) argues that rule births in organisations rise and then fall as the rulebook fills (the code is crowded and the demand for new rules is already met). We test this with Poisson models of events per gap, using gap length as exposure and rulebook size (words) or matches played as the density measure.

![density](figures/headline/H3_density_dependence.png)

- **No sign of saturation in births.** New Laws and provisions do not depend on size (0.15 [-0.17, 0.47]). Total rule-content change rises roughly in proportion to size (0.73), so a bigger book is revised more, not less. This is a different regime from Schulz's: the Laws are a revised code, not a code of new births.
- **Conflict is superlinear** (G2: 1.79 [1.17, 2.40]; 1.33 [0.83, 1.83] without recodification gaps). A plausible reading is that conflicts scale with the number of interacting provisions, faster than the number of provisions. This is a hypothesis, not a finding.
- **Per match played**, every group's rate falls (exponent between -0.3 and -1.0), least for conflict. The later rulebook changes less per match even though it is larger.
- **Aspect trees.** Five aspects (LBW, no-ball, wide, follow-on, declaration) were rebuilt as content trees at every edition (5-6 nodes at first appearance; 15-58 by 2019). Births per provision show no clear density dependence, and births rise when other provisions are suspended in the same gap (recycling, Schulz's H5). Density and time are collinear (r about 0.7-0.9), so exponents are descriptive.
- **Fragility.** The whole-code size exponent roughly halves when recodification gaps are dropped (0.73 to 0.41 [0.04, 0.78]). Details and the aspect-level analysis are in `PROJECT_SUMMARY_DETAIL.md` and `DENSITY_DEPENDENCE.md`.

![LBW tree](figures/aspects/lbw_tree_annotated.png)

## 6. Rules and genomes: a neutral versus adaptive reading (exploratory)

**The analogy.** Kimura's neutral theory says most substitutions that become fixed in a population are not selected; the rate of neutral fixation equals the mutation rate, independent of population size. It gives a clock. Selection shows up as departures from the clock and as elevated change at some sites. The Laws offer a way to ask whether rulebook growth is a neutral or an adaptive process.

| Genome | Rulebook |
|---|---|
| site, gene | provision, Law |
| mutation | a proposed or trialled change |
| fixation | adoption into a printed edition and survival there |
| substitution rate | rate of rule-content events per edition gap |
| non-synonymous versus synonymous | changes that alter what is required versus rewordings |
| genome bloat, non-coding DNA | notes, definitions and clarifications that add text without new requirements (G5) |
| selection pressure from environment | outside pressure (G4) and holes found through play (G1) |
| population size | number of rule-makers and players (the MCC committee is small; matches played is large) |

**What the current data can say** (script 24, `figures/forces/f13_neutral_vs_adaptive.png`):

![neutral](figures/forces/f13_neutral_vs_adaptive.png)

- **a. Non-synonymous share.** Of rule-content plus wording events, 61% to 92% (by era) alter requirements. Most change is not cosmetic. The count of wording events depends on diff granularity, so this is only a rough guide.
- **b. The clock is rejected.** Events per gap are over-dispersed relative to a Poisson clock (dispersion index 36 overall, 24 without recodifications; G5 25 and 34, G2 19 and 5, G1 16 and 3). The exception is outside pressure: G4 has dispersion 2.0, falling to 1.05 (p = 0.39, 18 events) without recodifications. So change that comes from outside looks like a steady background rate, while change that comes from inside is episodic. Recodification bursts are themselves a form of episodic change that no neutral clock would predict.
- **c. Per-site rate.** Events per 1,000 words per year fall with rulebook size (log-log slope -0.32), so the rate per unit of text is not size-independent. In a neutral world the per-site rate does not depend on the size of the system; here a larger book is changed less per word, which is more like increasing constraint (purifying selection, or text that is rarely touched) than like a neutral clock.

**What it cannot yet say.** Gene-level fixation needs provisions, not events: how long does a provision survive unchanged, how often is a change reversed, how heterogeneous are the rates across Laws. We have this only for the five aspect trees. The first step is a provision lifetime and reversal analysis (a survival curve, the analogue of the site frequency spectrum) and a rate heterogeneity analysis across Laws (are some Laws "fast-evolving" and others "conserved"?). Selection coefficients by rule type could then follow: a rule type whose variants spread and persist is "selected for". This is the parked Kimura project; the groups in section 4 give the rule-type categories.

## 7. Narratives and a possible collaboration

| Narrative | Evidence now | Status |
|---|---|---|
| A. The rulebook is mostly a self-organised system: its internal logic (maintenance, conflict, norms) produces most change | 64% of events, 54% of text; fragile to definitions | defensible as "about half to two thirds" |
| B. Outside shocks are rare but large (more text per event) | 6% of events, 10% of text; no trend | supported |
| C. Change is episodic, not a clock; recodifications dominate | dispersion 36; 1902, 1947, 2000 bursts | supported |
| D. The mix of mechanisms shifts: from tuning norms to repairing internal conflict | G3 about 50% to 10%; G2 12% to 32% | suggestive; small early samples, relabelling needed |
| E. Density dependence differs from Schulz: no births saturation, but change tracks size and conflict is superlinear | exponents in section 5 | descriptive; collinear with time |
| F. Rule change as molecular evolution: clock rejected, per-site rate falls with size | section 6 | exploratory; needs provision-level data |

What is new relative to histories of the Laws and the whole-code manuscript: a complete, evidence-tagged event table across 268 years, an explicit endogenous/exogenous axis with sensitivity analysis, and the match-count axis. See `NOVELTY_AND_NARRATIVES.md`.

**For a conversation with Schulz** (the owner's idea). The natural pitch is narratives D and E: a 268-year archive from a single rule-maker in which every rule change carries a cause label and an evidence grade, so rule births can be related to density and to what prompted the rule; and a regime where births do not saturate while revisions scale with size. Open questions to put to him: whether revisions and births should obey the same density logic, and how to define the organisational demand for rules in a code that is revised rather than created.

## 8. Limits, and what to do next

**Limits.** Labels are mostly inferred (88 stated, 182 batch drafts unreviewed); events are grouped diff records, not rules; edition labels can lag by one edition; recodifications inflate counts; the matches axis starts in 1877; word counts come from AI-cleaned texts.

**Robustness** (details in `PROJECT_SUMMARY_DETAIL.md` section 4.6): play over exogenous in all 20 definitions; the rulebook-internal majority is fragile; the density exponent is positive in all scenarios but halved without recodifications; random misclassification of batch labels moves shares by about 2 points at most, so the risk is systematic conventions.

**Next steps, in order of value**
1. Relabel the 298 mapped rule-content events under v1.0 (blind test set, then batch) so that eras are comparable (section 4).
2. A second coder on 40-60 events, for agreement figures and for the form definition.
3. Provision lifetimes, reversals and Law-level rate heterogeneity (the Kimura step); revision hazard per Law.
4. Re-run the density and growth results under the sensitivity scenarios.
5. A related-work search and the special-issue abstract (the owner's; abstract due 15 April 2027, paper 1 September 2027).
6. Republish the two claude.ai pages (still show v0.4 categories).

## 9. Reproduce

```bash
.venv/bin/python rule_changes/scripts/08_build_labels.py && .venv/bin/python rule_changes/scripts/09_build_datasets.py
.venv/bin/python rule_changes/scripts/19_forces_figures.py      # detailed figures and tables
.venv/bin/python rule_changes/scripts/21_sensitivity.py
.venv/bin/python rule_changes/scripts/23_dynamics_groups.py     # five groups, f12
.venv/bin/python rule_changes/scripts/24_neutral_vs_adaptive.py # f13
.venv/bin/python rule_changes/scripts/25_headline_figures.py    # H1-H3
.venv/bin/python rule_changes/scripts/20_summary_pdf.py         # this document as PDF
```
Run from the repo root. Every figure also exists as a vector PDF next to its PNG.

## Appendix A. Figure appendix

Every figure also exists as a vector PDF next to its PNG. Counts underlying all of them: 588 rule-content events; origin endogenous rulebook 378, endogenous play 147, exogenous 37, unknown 26.

### A1. Forces and origins
![Rule-content events through time by origin (endogenous: play, endogenous: rulebook, exogenous, unknown), and by era.](figures/forces/f1_origin_through_time.png)
*Rule-content events through time by origin (endogenous: play, endogenous: rulebook, exogenous, unknown), and by era.*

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

![Sensitivity of the headline results to 20 alternative definitions, with the random-misclassification test.](figures/forces/f10_sensitivity.png)
*Sensitivity of the headline results to 20 alternative definitions, with the random-misclassification test.*

![Rules that respond to novel or unlegislated situations (tiers A, B, C): share, growth with matches, rate per match.](figures/forces/f11_novel_situations.png)
*Rules that respond to novel or unlegislated situations (tiers A, B, C): share, growth with matches, rate per match.*


### A2. Density dependence (Schulz) and births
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


### A3. Edition-to-edition change (earlier figures, refreshed)
![Rule change over time, all events.](figures/01_rule_change_over_time.png)
*Rule change over time, all events.*

![Additions.](figures/02_additions.png)
*Additions.*

![Subtractions.](figures/03_subtractions.png)
*Subtractions.*

![Rulebook growth against amount of change.](figures/07_growth_vs_change.png)
*Rulebook growth against amount of change.*

![The most-changed Laws.](figures/09_most_changed_laws.png)
*The most-changed Laws.*

![Composition of change by era.](figures/10_composition_by_era.png)
*Composition of change by era.*


### A4. Evolving trees for individual aspects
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

