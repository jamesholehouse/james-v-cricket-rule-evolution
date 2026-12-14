# Density dependence of rule births in the Laws of Cricket

After Schulz (1998), "Limits to Bureaucratic Growth: The Density Dependence of Organizational Rule Births", *Administrative Science Quarterly* 43:845-876.
Script: `scripts/12_density_dependence.py`. Outputs: `data/density/pair_table.csv` (one row per edition gap per unit), `data/density/models.csv`,
`data/density/new_law_sizes.csv`, `figures/density/d1..d4`.

## What Schulz did (so what we copied)
- **Unit and events.** A rule is a written rule document. Vital events are birth (no predecessor), revision, suspension. Only births are modelled; revisions and
  suspensions enter as covariates.
- **Model.** Births per year in each subpopulation (a problem area under one rule-making body) as a Poisson count with log-mean linear in lagged density (rules in force the
  year before), a baseline for each subpopulation, suspensions in the same year (the "recycling" hypothesis), revisions, a time clock (population age) and covariates for
  the environment. Negative-binomial versions checked for overdispersion.
- **Hypotheses.** H1: births rise with density (bureaucratisation, "rules breed rules"). H3: births fall with density (absorption: rules pre-empt problems; sorting:
  frequent problems are codified first). H4: weaker or no negative effect in turbulent areas. H5: births rise with suspensions (recycling).
- **Result there.** Births fall with density in most populations (e.g. -0.079 per rule in the global administrative population), rise with suspensions, no support for H1;
  rule populations still grow, with decreasing increments.

## What we did
Two levels, each on all editions and on "reliable" editions only (events and years summed across the 11 unreliable printings; density taken at the start of the merged gap):
1. **Five aspect trees as five subpopulations.** Rule = provision. Births = `add`, suspensions = `remove`, revisions = other changes in `changes.csv`. Density = provisions
   present in the previous edition's tree. 174 edition gaps (137 reliable), 169 births.
2. **The whole code.** Births = new-Law or new-provision events that are not restructures (moves, merges, splits, re-orderings; form = restructure under taxonomy v1.0); suspensions = removals that are not restructures; density = words in the previous
   edition (the code has no rule count that is comparable across editions). 43 gaps (32 reliable), 114 births. (Under the older v0.4 categories only cross-Law relocations were excluded, giving 118 births and a whole-code exponent of +0.16 [-0.14, +0.46]; the aspect results are unchanged.)
The gap between editions (1 to 19 years) is the exposure. The density exponent is the slope of log births per year on log density: 0 is a constant rate, 1 means births
proportional to the number of rules (H1 in its strong form), negative means births slow as rules accumulate (H3).

## Findings (95% intervals from robust errors; see `figures/density/d3_density_coefficients.png`)
1. **No clear density dependence in the pooled data.** Exponent about +0.1 (five aspects pooled, +0.08 [-0.40, +0.55], reliable editions) and +0.11 for the whole code
   ([-0.17, +0.40]). Births per year are roughly flat as the rulebook fills. That is neither Schulz's clear decline nor the strong "rules breed rules" proportionality
   (exponent 1). The negative-binomial check, which allows for the large overdispersion (Poisson dispersion 4 to 22), gives -0.39 [-1.05, +0.26] for the aspects.
2. **The aspects differ.** Alone, follow-on (-1.66 [-3.24, -0.08]) and declaration (-1.37 [-2.40, -0.34]) show births slowing as they fill (reliable editions);
   L.B.W. (+0.79) and no-ball (+0.48) lean the other way but not significantly; wide ball (-0.25) is flat. Each has 22 to 74 births, so intervals are wide.
3. **Density and time cannot be separated.** Density is correlated with time at 0.7 to 0.9 within every aspect except declaration. Adding a time clock (as Schulz does with
   population age) turns the pooled density exponent strongly negative (-1.5 [-2.3, -0.7], reliable editions) with a large positive time effect (+1.8). That
   shows the data cannot say whether births slow because rules fill the space or speed up because time passes. Treat the sign as unidentified, not as a finding.
4. **Recycling.** Births per year rise with suspensions in the same gap (about +1.2 to +1.8 per suspension per year in the aspects model with a time clock; weaker without
   it). Consistent with Schulz's H5. Caution: a reworded provision can show as a removal plus an addition, which would create the same association mechanically.
5. **Sorting (Schulz's Table 6 analogue).** New Laws do not get smaller as the code fills: the 24 newly born Laws in reliable editions range from tens of characters to about
   10,000, and the largest appear at the recent recodifications (merged Laws). No sign of the "narrower, rarer problems later" pattern; the sample is small.
6. **Bursts.** Births per year are very uneven. The pooled aspect births spike at 1902 (about 15 per year over a two-year gap). Of the 31 provisions born then in the five
   aspects, 28 are printed in Notes to the Laws or Instructions to Umpires (all 13 of the no-ball ones), the first edition in which these sections carry rules about
   these aspects in the trees (the 1900 pamphlet has none). So the burst is the codification of a new kind of text, and it is also
   inflated by the incomplete 1900 printing; the two cannot be separated here. Other peaks: 1914 and 2000. Gaps that contain a recodification (1884, 1947, 1980, 2000,
   2017) do not have clearly higher aspect birth rates (recodification coefficient near 0).

## Caveats
- Few events: 169 aspect births in 137 to 174 gaps, mostly 0 or 1 per gap. Intervals are wide; "no evidence of density dependence" is not "evidence of none".
- Overdispersed counts and heavy clustering at recodifications; the Poisson robust errors may be too small, the negative-binomial ones are wider.
- Aspect "rules" depend on how the builders split sentences into provisions and on the parent policy; a different splitting changes both births and density.
- Edition dating: gaps are bounded by dataset editions, not by when a change was made (edition lag; Rait Kerr dates changes earlier than the first dataset edition that shows
  them). Unreliable printings are handled by merging, not by correcting dates.
- Schulz's covariates (enrolment, funding, legislation, president tenure) have no analogue in the data yet; the cause categories could supply one (e.g. a count of
  external-force and novel-event causes per gap).
- The Laws have a single rule-maker (MCC) that recodifies periodically; Schulz's universities legislate continuously. A different result is a finding about that difference,
  not necessarily a failure to replicate.
