# What the cricket study found, and what to test in rugby

A briefing for Nicole Hampton, 2026-12-16. It condenses `PROJECT_SUMMARY.md` (cricket) and leaves out the genome and neutral-theory extension. The practical plan for rugby is in `RUGBY_HANDOFF.md`; this note says what the cricket results are, how solid they are, and which of them rugby can confirm or contradict.

## The question

How do the Laws of a sport change over time, and how far are the changes caused from inside (the game as played, or the rulebook's own structure) rather than from outside (economics, technology, society, weather)? Cricket gives one answer; the primary goal is to compare it with rugby using the same method.

## What was built for cricket

- The 44 editions of the Laws of Cricket (1752-2019) were compared edition by edition. The 43 gaps produced 1,506 change events.
- Each event is labelled on three axes: **form** (not a change, wording, restructure, rule content), **driver** (what prompted it: on-field play, rule interaction, external, economic, editorial) and **origin** (endogenous: play; endogenous: rulebook; exogenous; mixed; unknown).
- Each label carries an evidence grade. A cause is `stated` only if a source states it for that specific change; otherwise it is `inferred`. Of 588 rule-content events, only 88 have a stated cause, and 182 labels are draft batch labels not individually reviewed. Treat every share below with that in mind.
- 588 events change what the rules require ("rule content"); the results below use these.

## Main findings (cricket)

![growth](figures/headline/H1_growth_and_change.png)

**1. Growth and bursts.** The rulebook grows exponentially in time (words double about every 48 years) but only as a sublinear power law in matches played (words ~ matches^0.40). Change is bursty: a few recodification editions (1902, 1938-47, 2000-2017) account for a large share of all rule-content change.

![origins](figures/headline/H2_origins.png)

**2. Most change is endogenous.** Of 588 rule-content events, 64% are endogenous to the rulebook, 25% respond to play, 6% are exogenous and 4% are unknown. By net text added the split is 54%, 34% and 10%: exogenous changes are rarer but larger. Change prompted by play outnumbered exogenous change in every one of 20 alternative definitions we tried (ratio 2.3 to 6.1). The statement "the majority is rulebook-internal" is fragile (41% to 76% depending on definitions), so report ranges, not single numbers.

**3. No trend toward outside causes.** The exogenous share by era was 9%, 5%, 4%, 6%, 17% and 5%. Exogenous cases were weather and ground (11), equipment manufacture (10), medical safety (6), time saving (5), betting (4) and dress (1).

**4. Five kinds of pressure.** The driver subtypes were grouped by what put pressure on the rulebook:

| Group | Meaning | Share of 588 |
|---|---|---|
| G1 | holes found through play (a case or tactic the rules did not cover) | 16% |
| G2 | conflict inside the rulebook (two provisions clash, or one change forces another) | 18% |
| G3 | norms, fairness and tuning of established practice | 21% |
| G4 | outside pressure (equipment, medical, economic, weather) | 7% |
| G5 | maintenance and articulation (clarification, definition, consolidation) | 38% |

Among events labelled with the final scheme, G3 fell from about half of all change before 1932 to about 10% after 2000, while G1 rose from about 17% to about 31% and G2 jumped to 32% in 2001-2020. Counts before 1932 are small, and the early labels used an older vocabulary, so treat the trend as a hypothesis. The groups are computed from the driver subtypes by a single table (`scripts/23_dynamics_groups.py`), so rugby can redefine the table without changing the code.

**Additions versus modifications.** Each rule-content event also has an operation type: addition (new Law or provision, 25% of events), modification of an existing rule (71%) or removal (3%). Modifications add more net text (116,000 against 79,000 characters). In the density analysis, additions do not depend on rulebook size (0.15, -0.17 to 0.47) while modifications rise in proportion to it (1.01, 0.66 to 1.37); without recodification gaps the two exponents are 0.43 and 0.70, so the contrast is fragile. Rugby should report additions, modifications and removals separately (`scripts/26_additions_vs_changes.py`).

![density](figures/headline/H3_density_dependence.png)

**5. Density dependence (Schulz).** Schulz (1998) argued that the rate at which organisations make new rules first rises and then falls as the rulebook fills, because the code becomes crowded and the demand for new rules is met. We asked the same question of the Laws using Poisson models of events per edition gap, with gap length as exposure and rulebook size (words) or matches played as the density measure.
- New Laws and provisions (births) do **not** depend on rulebook size (exponent 0.15, 95% interval -0.17 to 0.47): no sign of saturation.
- Total rule-content change per year rises roughly in proportion to size (0.73, 0.40 to 1.05): a bigger book is revised more, not less.
- Change driven by conflict inside the rulebook rises faster than size (1.79, 1.17 to 2.40; 1.33 without recodification gaps). A possible reading is that conflicts scale with the number of interacting provisions. This is a hypothesis.
- Per match played, change falls as matches accumulate (every group, exponents between -0.3 and -1.0).
- Caveats: density and time are strongly correlated (r about 0.7 to 0.9), so exponents describe, they do not identify causes; the size exponent roughly halves (0.73 to 0.41) once recodification gaps are dropped; edition-level data give few events per gap.
- The aspect trees (LBW, no-ball, wide, follow-on, declaration, built by hand at every edition) show that births per provision have no clear density dependence, and that births rise when other provisions are suspended in the same gap (recycling, Schulz's H5). Rugby already has scrum trees, which are the natural counterpart.

## What to expect and what to test in rugby

These are hypotheses for rugby, not predictions we are confident about.
- **Exogenous share.** Rugby had professionalism (1995), television and video review, injury and concussion law, and the union and league split. Is the exogenous share much larger than cricket's 6% of events (10% of text)? Define exogenous exactly as cricket did, or the comparison is meaningless.
- **Mix of mechanisms.** Does rugby show the cricket pattern of falling norm-setting (G3) and rising conflict repair (G2) and play-found holes (G1) over time?
- **Density.** Do births in rugby saturate with rulebook size, unlike cricket? Does conflict-driven change again scale faster than size?
- **Bursts.** Do recodification editions (law counts jump: 1874, 1894, 1929, 1969, probably 2009) dominate? Always run results with and without them.
- **Trial laws.** Rugby records proposed and dropped variants; cricket does not. This is a chance to go beyond the cricket analysis.

## Cautions that cost cricket time

- Settle the label vocabulary before labelling anything; relabelling later is expensive and confounds era comparisons.
- Check every numeric "change" against raw OCR; the AI clean-up of the cricket texts invented numbers where OCR was illegible.
- Use the blind-test protocol: you label held-out events first, then compare with the drafts, then update the conventions. Cricket first drafts agreed with the expert's driver label in 2 to 4 of 6 cases.
- Report gap length and event counts for every era; recent rugby gaps (one to two years) will have few events each.
- Write every convention that moves a headline number (for example whether weather or the pitch is exogenous) in the labelling guide, with the reason.

## Where to look

- Method and schema: `LABELLING_GUIDE.md`, `schema/taxonomy_v1.json`, `TAXONOMY_v1.pdf`.
- Full cricket results and sensitivity analysis: `PROJECT_SUMMARY_DETAIL.md`.
- Plan for rugby, pipeline, code to change: `RUGBY_HANDOFF.md`.
- Schulz-style analysis code: `scripts/19_forces_figures.py`, `scripts/25_headline_figures.py`; aspect-level: `DENSITY_DEPENDENCE.md`.
