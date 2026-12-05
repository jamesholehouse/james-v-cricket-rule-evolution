# Organisation-theory notes A: Martin Schulz and rule dynamics, read against the cricket Laws data

Purpose: reading notes on the Schulz papers in `schulz-papers/` (plus the Argote book that is also in that folder, and a short web-sourced summary of March, Schulz & Zhou 2000). For each one: what it asks, its mechanism, data and method, findings, which concepts carry over to the cricket Laws dataset, and the limits on carrying them over. The last sections rank concrete analyses on the existing files and list open conceptual questions.

Conventions: numbers come from the PDFs (converted with `pdftotext`). Text marked **[inferred]** is my own reasoning or a mapping to cricket and is not a claim made by the paper. Text marked **[secondary]** comes from publisher or review pages, not from the book. Short phrases in quotation marks are the authors' own terms.

Not covered here: `Schulz-LimitsBureaucraticGrowth-1998.pdf` (already read by the owner; it is summarised only briefly below), and `jennings-et-al-2005-weber-and-legal-rule-evolution-the-closing-of-the-iron-cage.pdf` and `jsm-article-p17.pdf`, which were outside this brief.

---

## 1. Schulz (2003), "Impermanent institutionalization"

**Citation.** Schulz, M. (2003). Impermanent institutionalization: the duration dependence of organizational rule changes. *Industrial and Corporate Change*, 12(5), 1077–1098. (`1201077.pdf`)

**Question.** Does the hazard of changing a rule *version* rise or fall with its age (duration since the last change)? Specifically, why did earlier work find the hazard of **revision** falling with duration while the hazard of **suspension** rose, within the same organisation?

**Theory and mechanisms.**
- *Permanence* predicts negative duration dependence. Sources: institutionalisation (a rule is taken for granted more the longer it stands), parallel power of experts (Crozier), competency traps, "entanglement" with other rules that presuppose the focal rule, and liability of newness.
- *Impermanence* predicts positive duration dependence. A rule encodes the conditions of the moment it was written. As conditions drift the rule becomes obsolete and unencoded knowledge builds up, so pressure for revision or suspension grows. Each revision resets an "obsolescence clock", giving a saw-tooth hazard.
- *New mechanism: tolerance for obsolescence.* There is a latent, unobserved state called **"obsolete beyond repair" (OBR)**. Where obsolescence is tolerated, a version can drift into OBR. From that state revision is no longer possible and the version waits for suspension, usually during a radical overhaul of the rule system. OBR versions stay in the risk set for revision even though they can no longer be revised, and this biases the estimated duration effect on revision downward. Schulz presents this as a source of spurious negative duration dependence that is separate from unobserved heterogeneity.

**Data and method.**
- Reviews the empirical results of Schulz & Beck (2000, unpublished). Their data: personnel rules of a German bank (1970–1988, 13→131 rules, 899 versions) and the Stanford administrative rule book (1961–1987, 34→127 rules, 668 versions).
- Method: competing-risks event-history models (revision vs suspension) with the rule version as the unit and censoring at the end of observation. Exponential rates with episode splitting, and log(version age) as a covariate, which approximates a Weibull model: r = exp(a0 + a1 ln VersionAge + a2 Z).
- New in this paper: a Monte Carlo simulation. The true revision effect is set at a0 = −1.5, a1 = 0.2. Flow into OBR uses b1 = 0.2 with the baseline b0 varied over 12 levels from −8.2 to −1.6 (rates of about 0.0003 to 0.2). OBR→suspension uses c0 = −3.5, c1 = 0.2. Ten populations of 800 versions are run per level (96,000 versions), with censoring drawn uniformly on [0, 40] years.

**Findings.**
- Summary of the earlier evidence: about one rule in four is revised each year and about one in twenty is suspended (Schulz & Beck 2000).
- Empirical pattern: suspension hazards rise steeply with duration in both organisations. Revision hazard rises at the university but **falls** at the bank. Gamma-frailty models did not remove the bank's negative revision effect.
- Simulation: the mean estimated â1 falls as tolerance rises, from 0.210 (b0 = −8.2) to 0.147, 0.052, −0.198, and −0.528 (b0 = −1.6). The estimated duration effect on suspension stays positive and close to its true value whatever the tolerance.
- Interpretation: a positive true duration effect can look negative when tolerance for obsolescence is high. Schulz links tolerance to decentralised rule-making with no central monitor (the bank's area specialists). The university had a central editor of the rule book who monitored obsolescence. He also links it to rules that act as "trophies of bargaining" and are later forgotten.
- Limitations he states: the base is two organisations, obsolescence is unobserved, and the shape of obsolescence over time is unknown.

**Concepts that transfer to cricket.**
- *Rule history*: birth, then revisions, then suspension. A version is the unit at risk. Rules keep an identity across revisions. These map onto `law_identity/` (canonical Laws) and the aspect `nodes.csv` / `tree_by_edition.csv` (provisions, with `status` new/modified/moved/remove). **[inferred]**
- *Competing risks*: modification vs removal of a provision (`changes.csv` change_type `modify` vs `remove`). **[inferred]**
- *Duration dependence of version age*: editions since the provision was last modified. **[inferred]**
- *OBR and tolerance for obsolescence*: cricket has candidate analogues **[inferred]**: provisions that stay in print long after play has moved on and are then dropped in a whole-code recodification (1835? 1884, 1947, 1980, 2000, 2017). A test: are removals concentrated in recodification editions, and are removed provisions older, while modifications concentrate on younger versions?
- *Centralised monitor vs decentralised makers*: MCC acts as a single central editor, especially after 1947 with a professional drafting process. Schulz's argument would predict low tolerance and so positive revision duration dependence. That is a testable contrast between eras. **[inferred]**

**Caveats on transfer.**
- The data are edition-level, not continuous time. Gaps between editions range from 1 to about 30 years (`editions.csv` `gap_from_previous`), so durations are interval-censored and need a discrete-time or interval hazard model, not an exponential with weekly sub-spells.
- There is one rule-maker, so the bank/university contrast has to be replaced by an era contrast.
- Small risk sets: aspect trees have 22–82 nodes each.
- Recodification editions remove and re-add text for reasons of format. The `move` / `merge` / `split` change types must be kept separate from substantive removals.

---

## 2. Schulz (1992), "A depletion of assets model of organizational learning"

**Citation.** Schulz, M. (1992). A depletion of assets model of organizational learning. *Journal of Mathematical Sociology*, 17(2–3), 145–173. DOI 10.1080/0022250X.1992.9990104.

**Question.** How does heterogeneity in *initial assets*, combined with learning that slows the rate at which those assets are depleted, shape the time dependence of failure or change rates in a population? The paper contrasts this with the familiar case of heterogeneity in *fit*.

**Theory and mechanism.**
- Units (organisations, relationships, and explicitly also rules and laws) start with a stock of assets such as commitment, goodwill, agreement, or resources. Learning experiences, through search costs and setbacks, deplete the stock. The unit fails or changes when the stock is exhausted.
- Learning curves imply that depletion slows over time: D(t) = a·t^β with 0 < β < 1, against linear depletion D(t) = a·t.
- With F(t) = G(D(t)), the hazard is r(t) = [g(D(t)) / (1 − G(D(t)))] · dD/dt. That is, the hazard of the asset distribution evaluated at D(t), multiplied by the slope of depletion. Initial assets are assumed normally distributed (truncated at 0).

**Method.** Analytic derivation plus numerical evaluation and graphs. There are no empirical data.

**Findings.**
- With linear depletion of normally distributed assets the hazard rises over time (positive time dependence). This runs against the habit of treating heterogeneity as producing falling hazards. A higher mean of initial assets delays the rise; a larger variance flattens it.
- With slowed depletion, strong deceleration (β below about 0.4) gives a *falling* hazard. Moderate deceleration (β above about 0.45) gives a rising hazard in the long run, often after an initial dip. β around 0.425 gives a roughly flat hazard.
- Larger variance and stronger deceleration both tilt the hazard downward. A larger variance or a lower mean raises the initial ("infant") rate.
- The paper applies this to rules directly: young rules are scrutinised more and face more new situations, so their change hazard is high if their initial assets were low. Old rules change less because they are scrutinised less. Research on rule and law change should examine how agreement and commitment around rules are distributed and how they erode.
- Prediction: stable environments produce faster-slowing learning and therefore falling hazards. Variable environments produce near-linear depletion and therefore rising hazards. The paper flags these as untested.
- Implication: a falling hazard does not by itself establish its cause. Liability of newness, heterogeneity of fit, and slowed depletion can all produce one.

**Concepts that transfer to cricket.**
- An *asset* or *goodwill stock* attached to each Law or provision, and the idea that the sign of duration dependence depends jointly on the spread of initial support and on how fast scrutiny declines. **[inferred]**
- Possible proxies **[inferred]**: whether a provision was born contested (a stated cause with dispute, or `category` EXTERNAL_FORCE or NOVEL_EVENT) or as tidy-up, to stand in for low initial assets. Early-life scrutiny could be proxied by how soon after birth the first modification arrives.
- The main use is as an alternative explanation to check against: a falling hazard of provision modification with age need not mean institutionalisation.

**Caveats.** The model is purely theoretical. Assets are unobservable. With edition-level data and a few dozen provisions per aspect, the hazard shape cannot be estimated finely enough to separate β regimes.

---

## 3. Schulz (1998b), "A model of obsolescence of organizational rules"

**Citation.** Schulz, M. (1998). A model of obsolescence of organizational rules. *Computational & Mathematical Organization Theory*, 4(3), 241–266. (`A_1009628528090.pdf`)

**Question.** What drives rules to become obsolete, and what does obsolescence look like over time? Which environmental shifts and which rule characteristics speed it up?

**Theory and mechanism.**
- Model: a *flow of conditions*. A rule is surrounded by conditions that are either consistent (C) or inconsistent (I) with it. New conditions arrive at rates g_c and g_i. Conditions switch between sets with probabilities p_ci and p_ic, or drop out with p_c and p_i. Obsoleteness is O_t = I_t / (I_t + C_t).
- Specifications and results:
  1. Equal starting levels and equal arrival rates: O stays at 0.5. Growing complexity of the world does not by itself produce obsolescence.
  2. Unequal starting levels: O converges to 0.5 from wherever it starts. Rules are written when conditions are favourable (low I0), so obsoleteness rises. Schulz calls this an "entropy model": improbable order decays.
  3. Symmetric erosion: same limit of 0.5, but O rises faster when conditions turn over faster ("in a fast changing world obsolescence proceeds faster").
  4. Asymmetric flows (g_i > g_c, p_ci > p_ic), which he argues follow from **text specificity**, bounded rationality, and opportunism: O settles well above 0.5.
- General result: when the starting level is low, obsoleteness rises with *decreasing increments*. Environmental change can also *reduce* obsolescence (revivals).

**Data and method.**
- Stanford University "Administrative Guide" policies, Feb 1961 to Jun 1990, compiled from revision notices. 219 policies were born, with a mean of 2.27 revisions per policy. About 68% of versions ended by revision and 13% by suspension. There are 660 versions and 443 revision events.
- Method: exponential hazard models of revision (SAS Lifereg, signs flipped) with 6-month sub-spells and ln(version age) as the duration term.
- Covariates: content dummies as specificity proxies (reimbursement, benefits, staff = specific; faculty, donors = unspecific); environment (federal higher-education legislation, 3-year moving average; share of federal funding; change in student numbers); size of the rule area; and controls for ln(number of prior revisions), ln(rule age, updated only at revisions), a time trend, and a founding-period dummy.

**Findings (Table 1).**
- The ln(version age) coefficient is 0.035 (n.s.) with controls only. It becomes 0.080* once content dummies are added, and 0.089** and 0.090** in the fuller models. So the revision hazard **rises with version age, with decreasing increments** (coefficient < 1). Schulz reads the growth of the coefficient as more controls are added as hidden heterogeneity masking the effect.
- Content effects: reimbursement +0.59, benefits +0.37, staff +0.46, faculty −0.50 (all significant); donors −0.56 (n.s.).
- Environment: legislation +0.16*** (significant); federal funding and student growth n.s. Size of rule area is n.s.
- Controls: ln(prior revisions) about +0.32 to +0.44 (Schulz suspects spurious occurrence dependence). ln(rule age) about −0.13 to −0.17: rules stabilise with age even though their versions age toward revision. Time trend about −0.08 to −0.10 per year: a declining overall revision rate.
- Key conceptual claim: there is an **obsoleteness clock reset at each revision**, the reverse of the liability-of-newness clock. Persistence theories fit larger units (rules, organisations) better than smaller ones (versions). "Organizations persist by replacing their rules, and rules persist by replacing their versions." The "iron cage" adapts.
- Note: in the Discussion section the proposition numbers for specificity and environment are swapped relative to where they were defined. This is a slip in the paper.

**Concepts that transfer to cricket.**
- The *version age vs rule age* distinction, the *obsoleteness clock*, and *prior revisions* as a separate covariate. **[inferred]** For a provision or a Law: editions (or years) since last modification; editions since birth; count of prior modifications.
- *Text specificity → faster obsolescence* **[inferred]**. Laws heavy in numbers (measurements, run penalties, lead thresholds; `event_type` = `numeric_change`, 443 events) may be revised more often than general provisions ("the umpire shall decide"). `numeric_audit` and event types allow a crude specificity proxy, per canonical Law or per aspect provision.
- *External conditions* **[inferred]**: Schulz's legislation variable could be replaced by dated changes in cricket's environment, such as the introduction of covered pitches, overarm bowling disputes, one-day cricket from the 1960s, international governance (ICC), television and technology. This would need an external dated series, which does not yet exist in the repo.
- *Revivals* (obsolescence reversing) **[inferred]**: provisions removed and later re-added (`status = new` after an absence in `tree_by_edition.csv`).

**Caveats.** Revision notices give exact dates. Cricket editions do not, which blurs the duration term. The Stanford Guide had many independent policy areas, whereas the Laws are a single integrated code that is often revised as a whole. Content dummies proxy specificity only weakly; Schulz says so himself.

---

## 4. Zhu & Schulz (2019), "The dynamics of embedded rules"

**Citation.** Zhu, K., & Schulz, M. (2019). The dynamics of embedded rules: How do rule networks affect knowledge uptake of rules in healthcare? *Journal of Management Studies*, 56(8), 1683–1718. DOI 10.1111/joms.12529.

**Question.** How does a rule's position in a *citation network of rules* affect how often it is revised, and what kinds of knowledge those revisions take up?

**Theory and mechanisms.**
- The starting point is March & Simon's organisation as a "complicated mosaic" of interdependent performance programmes. Rules are repositories of knowledge that learn through "knowledge uptake" revisions.
- Ties are directed. *Outbound* ties (the focal rule cites others) come from the focal rule's own revisions. *Inbound* ties (others cite the focal rule) come from non-local decisions. Inbound ties expose the rule to other contexts and create **"rule strain"** (by analogy with role strain).
- Hypotheses:
  - H1: having an inbound network raises the revision hazard.
  - H2: inbound network size has a non-zero effect of unknown sign (cumulative strain vs "entanglement").
  - H3: denser inbound ego-networks (citing rules that cite each other, i.e. redundant exposure) lower revisions. Sparse networks span structural holes.
  - H4: a newly arrived inbound tie raises revisions for a limited time (exposure to newness).

**Data and method.**
- Clinical practice guidelines (CPGs) of a Canadian regional health organisation, 1989–2010. Paper archives before Aug 2002, digital backups every 3–4 months after that. 802 CPGs in total, growing from 13 (1989) to 712 (2010). Growth was fast for about 12 years and then levelled off, which the authors note is consistent with density-dependent rule births. Citation ties kept growing and exceeded the number of CPGs after 2005.
- Each guideline is split into 1/5-year sub-episodes (37,966). Fixed-effect (within-guideline) logit models.
- Dependent variables: any revision, plus *external* revisions (the healthcare literature references changed) and *internal* revisions (no reference change).
- Controls: rule density, word count, number of cited publications, version age, prior revisions, period dummies (paper / digital / regionalisation), and having an outbound network.

**Findings.**
- H1 supported strongly: having an inbound network gives coefficients of 1.69–2.14 (p < .001). At means, the revision probability is about 3.5 times that of an unconnected rule. This holds for both internal and external revisions.
- H2 not supported: size n.s. in every model.
- H3 partly supported: density is n.s. for all revisions but negative for *external* revisions (−3.63*). A fall in density from 0.7 to 0.5 raises the probability of external revision from 0.191 to 0.327.
- H4 partly supported: a new tie within 3 months gives +0.479* for all revisions and is significant for internal revisions but not for external ones. The effect fades as the window lengthens.
- Controls: outbound network n.s. Rule density positive (0.018***). Word count positive. Version age positive (sqrt term, about 0.30–0.32***), meaning positive duration dependence again. Prior revisions strongly negative (about −3.9, sqrt). Cited publications negative.
- Overall interpretation: "exposure to differences" drives revision. Revision is path-dependent and network-dependent but not dependent on network size. Rule networks are suggested as a finer mesh of Weber's "iron cage".
- Limitations they state: no tie strength, citation ties only, single organisation, and tie formation not modelled.

**Concepts that transfer to cricket.**
- Directed *rule networks* built from cross-references. The aspect `links.csv` files already record directed relations: `cross_reference`, `depends_on`, `interacts`, `exception_to`. Counts are LBW 178, no-ball 345, follow-on 112, wide 134, declaration 74. **[inferred]**
- *Inbound vs outbound* ties per provision. *Presence of an inbound tie*, *ego-network density*, and *new-tie arrival* as edition-level covariates for the hazard of `modify` in `changes.csv`. **[inferred]**
- Cross-aspect links such as no-ball↔wide and follow-on↔declaration give a small inter-aspect network. **[inferred]**
- The *internal vs external revision* split is roughly analogous to the dataset's cause categories **[inferred]**: changes prompted by outside events (EXTERNAL_FORCE, NOVEL_EVENT) vs internal tidy-up (STRUCTURAL, SEMANTIC_WORDING).

**Caveats.**
- The cricket `links.csv` relations are coded by content, partly by inference (`interacts`). Only `cross_reference` is an explicit textual citation like a CPG hyperlink. Analyses should run on `cross_reference` alone and on all relations, separately.
- The links exist only within five aspects, not across the whole code.
- Fixed-effect logit discards non-changers, which would leave very few cricket provisions.

---

## 5. Zhu & Schulz (2023), "Internal versus external knowledge sourcing of organizational rules"

**Citation.** Zhu, K., & Schulz, M. (2023). Internal versus external knowledge sourcing of organizational rules: an exploratory study of CPGs in a healthcare organization. *Industrial and Corporate Change*, 32(6), 1352–1371. DOI 10.1093/icc/dtad055.

**Question.** What drives rules to form *knowledge-sourcing ties*, i.e. references to other rules or internal documents (internal sourcing) and to research publications or outside guidelines (external sourcing)?

**Theory.**
- Rules are inherently *incomplete* because rule-makers are boundedly rational and rule-making processes are myopic. Incompleteness produces *knowledge gaps* when a rule is applied. Sourcing ties close the gaps: "encoding" holds evidently relevant knowledge, while "sourcing" points to potentially relevant knowledge.
- Hypotheses:
  - H1: sourcing rises with version age (obsolescence).
  - H2: sourcing rises with rule-system size (finer division of labour, more interdependence and clashes).
  - H3: sourcing rises during system renewal (waves of births and revisions).
  - H4: existing ties of one kind reduce new ties of the same kind (indirect sourcing makes direct ties redundant).
  - H5: the cross-kind effect is asymmetric. Internal ties suppress external sourcing more than the reverse, because cited rules themselves cite external sources.

**Data and method.** The same CPG archive: 802 CPGs, 1,567 versions, 1989–2010. Dependent variable: whether new internal or new external references were added at a revision. Fixed-effect logit on 1/5-year sub-episodes; 213 guidelines and 11,830 sub-episodes (external), 186 and 9,771 (internal). Controls: inbound network presence and density, prior revisions, words, period dummies.

**Findings.**
- H1 supported: sqrt(version age) about +1.79 to +1.92 (external) and +0.85 to +0.95 (internal), p < .01.
- H2 supported: system size has small positive per-CPG coefficients, significant for both kinds.
- H3 partly supported: renewal is significant for external sourcing only.
- H4 supported: external→external −1.508**, internal→internal −0.631**.
- H5 supported: internal→external −1.004**; external→internal −0.205 (n.s.).
- Time-period effects show sourcing intensifying over historical time.
- Discussion points: rules shift from "advice giver" (cited when young) to "advice seeker" (citing others when old); existing sourcing networks can lock rules into inferior sources. The authors reject institutional (legitimacy) and transaction-cost explanations as alternatives.
- Limitations they state: single organisation, knowledge gaps not measured directly, only written sources observed.

**Concepts that transfer to cricket.**
- *Formation of cross-reference ties* as an event in its own right. Within the Laws this would be the appearance of new `cross_reference` / `depends_on` links between editions in `links.csv`. Version age, code size (number of Laws or provisions per edition from `law_identity/law_nodes.csv`), and renewal (events per edition pair) would be the predictors. **[inferred]**
- *External sourcing* is mostly absent from the printed Laws. They seldom cite outside sources, apart from regulations of other bodies and playing conditions. Possible analogues **[inferred]**: references to "playing conditions", "regulations of the governing body", or "the ICC" in later editions, which defer rule content to outside sources. This is a plausible, testable trend for 1980–2019.
- *Incompleteness → gaps → sourcing*. Instructions to Umpires, Notes, and later the "Spirit of Cricket" preamble can be read as gap-closing devices. **[inferred]**

**Caveats.** CPG references are explicit and dated to the version; most cricket "links" are analyst-coded. Few cricket editions sit within each era. External references in the Laws are sparse and would need a new text search (`aspect_grep.py`) to count.

---

## 6. `org-learning-book.pdf`: identified as Argote (2013)

**Citation.** Argote, L. (2013). *Organizational Learning: Creating, Retaining and Transferring Knowledge* (2nd ed.). New York: Springer. ISBN 978-1-4614-5250-8, DOI 10.1007/978-1-4614-5251-5. (226 pp. PDF; 1st ed. 1999.) **This is not a Schulz book.** It cites March, Schulz & Zhou (2000) only in passing, as an example of knowledge embedded in rules.

**Chapters:**
1. Organizational learning curves: an overview
2. A theoretical framework
3. Organizational forgetting
4. Organizational memory
5. Group learning
6. Knowledge transfer
7. Managerial and strategic implications

I read Chapters 1–4 (the ones relevant to rules and learning) and the table of contents. Chapters 5–7 I skimmed through the table of contents only.

**Chapter 1, learning curves.**
- Unit cost or other performance outcomes fall as a power function of cumulative output: y = a·x^b, ln y = c + b ln x. The progress ratio is p = 2^b. The modal progress ratio in Dutton & Thomas's 108 programmes is about 81–82%, with a range of 55–107%.
- Rates vary widely between organisations, including organisations making the same product.
- Methodological advice: control calendar time as a separate variable from cumulative experience; control scale; allow plateaus (a quadratic term); measure output per period correctly.

**Chapter 2, framework.**
- Experience interacts with context to create knowledge. Experience can be classified by dimension: direct vs indirect, novelty, success vs failure, ambiguity, timing and *recency*, rareness, heterogeneity, pace.
- Context: specialist vs generalist, culture, structure, *performance feedback*, *aspiration levels* (Cyert & March: performance below aspiration triggers problemistic search near the problem), slack, power, networks.
- Evidence on rare and failure events: serious failures (airline, mining, launch accidents) are learned from more, and their effects decay more slowly.

**Chapter 3, forgetting.**
- Knowledge stock K_t = λ·K_{t−1} + q_t, with λ < 1 meaning depreciation.
- Estimates: Liberty ships λ ≈ 0.75 per month (93% CI about 0.65–0.85; only about 3.2% of a stock remains after a year). Fast-food franchises λ ≈ 0.80–0.83 per week. Automotive: depreciation significant but slower.
- Faster depreciation went with higher turnover: about 25% per month (fast food), about 10% (shipyards), 1–2% (auto). Interruptions and records loss are other causes.
- Lockheed L-1011: unit costs rose after production cuts, consistent with forgetting (Benkard 2000).

**Chapter 4, memory.**
- Repositories of knowledge: individuals, routines and rules, technology, structure, and transactive memory.
- Written rules and routines buffer against turnover: turnover hurts most when the organisation "uses few rules and routines", among other conditions. Yates's history of the shift from memory held in individuals to written rules and procedures (railways, scientific management).

**Concepts that transfer to cricket.** All **[inferred]**:
- *Experience stock with depreciation*: a geometrically discounted stock of past rule changes (or past problems), K_e = λ·K_{e−1} + changes_e, as a predictor of change in the next edition. Estimating λ tests whether recent rule-making experience matters more than cumulative experience. This is a cleaner form of the "recent revisions" covariates in Schulz.
- *Calendar time vs cumulative experience* as rival clocks. For the Laws: years vs number of editions vs cumulative changes.
- *Rare, serious failures* as triggers: the Laws' stated causes (`STATED_CAUSES.md`, `final/stated_cause_changes.csv`) include incident-driven changes. These could be compared with routine ones.
- *Aspiration and performance feedback*: needs a game-level performance measure (e.g. balance of bat and ball, draws, scoring rates), which the repo does not have.

**Caveats.** Argote's evidence is about production performance, not rule change. The Laws are an output of learning (an encoding of lessons), not a performance measure. Applying learning-curve logic to them means treating rule-making itself as the "production" whose cost or quality changes, or treating the code as memory. Either is an analogy, not a reuse of her model.

---

## 7. March, Schulz & Zhou (2000), *The Dynamics of Rules* (web sources only; book not read)

**Citation.** March, J. G., Schulz, M., & Zhou, X. (2000). *The Dynamics of Rules: Change in Written Organizational Codes*. Stanford, CA: Stanford University Press. About 228 pp. DOI 10.1515/9781503618411.

**Chapters** (from the Google Books table of contents):
1. Introduction
2. Rules at Stanford
3. Speculating about rule dynamics
4. An event history approach
5. Explaining patterns of rule birth
6. Explaining patterns of rule change
7. Regularities in rule dynamics
8. Toward an understanding of rules

**Content** [secondary, publisher and review pages, paraphrased]:
- Data: the written rules of Stanford University, coded from its archives. Academic rules (student contact, honour system, faculty appointment and tenure, faculty governance) run back to the university's early decades; a table in the book covers academic rule changes from 1891 to 1987. Administrative rules cover accounting, purchasing, and similar functions.
- Framework: rule change is driven by the interplay of (i) periodic external shocks such as government regulation, (ii) the experience of individual rules as they age and are revised, and (iii) the spread of effects through an interconnected set of rules, so that a change in one place prompts adjustments elsewhere, including later changes to the same rule.
- Attention to rule-making is described as being "mobilized, satiated, and redirected". Rule change also involves politics, symbolic competition, and problem-solving.
- Reviewed by E. Ostrom (APSR 2002), who praised the breadth of its questions. A Contemporary Sociology review was also found but not read.
- Schulz (2003) describes the Stanford project as having studied problem generation, rule ecologies, and competency accumulation, but not duration dependence. This is from the PDF, so it is verified.

**From memory, not verified here, treat as unconfirmed:** the book is usually summarised as finding that (a) rule births slow as the number of rules in an area rises (density dependence, as in Schulz 1998a), (b) revision rates fall with a rule's age and number of past revisions (competency/stabilisation), and (c) recent changes raise near-term rule activity. Check against the book before citing.

**Relevance.** This is the template study. Its outcome variables (birth, revision, suspension) and its "ecology of rules" framing are what the cricket dataset is closest to. Its three-way decomposition (external shocks, rule ageing, contagion through linked rules) is a natural organising scheme for a cricket paper. **[inferred]**

---

## 8. Schulz (1998a) ASQ, for completeness (owner's own reading; not re-read here)

Poisson / negative-binomial models of yearly rule births, with lagged rule density, suspensions treated as "recycling", revisions, multiple time clocks, and subpopulations by problem area and rule-making body. Density dependence of births is negative (absorption: preemption, codification traps; sorting by recurrence) and is weakened by turbulence.

---

## Concrete analyses these papers suggest for the cricket data (ranked by feasibility)

Throughout, the observation unit is an **edition step** (43 consecutive pairs, `editions.csv` with `gap_from_previous`). Time can be counted in editions or years, and both should be reported. Use `substantive_change == 1` or exclude `semantic_only`, NOT_A_CHANGE, renumberings, and pure relocations unless the question is about restructuring.

### A. Ready now (existing files only)

1. **Rule births vs code size (density dependence, Schulz 1998a; Zhu & Schulz 2019 Fig. 2).**
   - Outcome: births per edition step (`event_type` ∈ {`new_law`, `new_provision`} in `categories/event_labels_all.csv`, filtered to substantive).
   - Predictors: lagged code size from `law_identity/law_nodes.csv` (Laws or units per edition) or `law_lineage.csv`; gap in years as exposure (offset); lagged removals ("recycling", `law_removed` / `removed_provision`); lagged revisions.
   - Model: negative binomial with log(gap) offset. Split by `section` (main vs Instructions / One-day / Single-wicket as subpopulations) and by era (pre-1835 / 1835–1946 / 1947+). With n = 43 this is mostly descriptive. Report the sign and a confidence interval, not a fine functional form.

2. **Provision-level duration dependence (Schulz 1998b, 2003).**
   - Build version spells from `aspects/<a>/tree_by_edition.csv`. A spell starts at `new` or `modified` and ends at the next `modified` (revision) or absence (removal; cross-check `changes.csv` change_type `remove`). Spells still present in 2019 are censored. `merge` and `split` need a coding decision.
   - Fit a discrete-time complementary log-log model of revision and of removal (competing risks) on log(version age in years and in editions), log(provision age), prior modifications, era dummies, aspect fixed effects.
   - Pooled n is about 210 nodes across five aspects, with roughly 200 modify events and roughly 70 removals. Small but usable.
   - Tests: is version-age dependence positive (obsolescence) or negative (institutionalisation)? Does the removal hazard rise with age while the revision hazard falls (Schulz's OBR signature)?

3. **Recodification concentration ("radical change" vs incremental, Schulz 2003).**
   - Share of removals and moves falling in full recodifications (1774, 1835?, 1884, 1947, 1980, 2000, 2017, as listed in `editions.csv` / `DATA_BRIEF.md`) vs other editions. Compare the age at removal of provisions dropped in recodifications with those dropped in between.
   - Sources: `changes.csv` (all aspects), plus `event_labels_all.csv` events per pair.

4. **Rule-network exposure (Zhu & Schulz 2019).**
   - From `aspects/<a>/links.csv`, compute per provision per edition: inbound degree (rows where it is the `target`; needs target strings parsed to node ids, since some targets are free text), outbound degree, inbound ego-density.
   - Fit a logit or cloglog of `modify` at the next step (from `changes.csv`), with node fixed effects only if there are enough changers. Run on `cross_reference` + `depends_on` only, and on all relations.
   - Also the **new-tie arrival** effect: was a new inbound link added in the previous step?

5. **Text specificity → change rate (Schulz 1998b).**
   - Per canonical Law: share of `numeric_change` events or the count of numbers in the Law text, against its revision rate per edition at risk (`law_lineage.csv` gives first and last edition). Compare highly specific Laws (pitch and equipment dimensions, over length, follow-on lead) with general ones (umpire's discretion, fair and unfair play).

6. **Experience stock with depreciation (Argote Ch. 3).**
   - K_e = λ·K_{e−1} + changes_e (per Law or whole code). Profile the likelihood over λ ∈ [0, 1] in a model of change counts at the next edition. λ = 1 means cumulative experience matters; λ near 0 means only the most recent edition matters. Use years rather than editions to define the decay.
   - Sources: `final/substantive_changes.csv` (`pair`, `canonical_law`).

### B. Feasible with modest new coding

7. **External shocks vs internal ageing (March, Schulz & Zhou's three drivers; Schulz 1998b legislation).** Build a dated list of exogenous events (e.g. round-arm and over-arm controversies, covered pitches, one-day cricket from 1963, World Series Cricket 1977, ICC playing conditions, technology and DRS). Test whether event counts or `category` EXTERNAL_FORCE / NOVEL_EVENT rise in the following edition. Rait Kerr's chronology (`gold/raitkerr_chronology.csv`) gives year-level dating for 1744–1947, which helps because it is finer than editions.

8. **Contagion and recency between Laws.** Does change in Law X at step t raise the chance of change in linked Law Y at t+1? This needs a Law-level link matrix. Option 1: derive one from the cross-reference records (574 mechanical "cross-reference pointer" labels in `changes_all_records_labelled.csv`). Option 2: aggregate aspect links to canonical Laws.

9. **External sourcing over time (Zhu & Schulz 2023).** Use `scripts/aspect_grep.py` to count references to outside authorities ("playing conditions", "governing body", "ICC", "regulations") per edition, and test their growth against code size and renewal.

10. **Initial assets (Schulz 1992).** Classify each provision's birth as contested or incident-driven vs tidy-up (from `basis`, `category`, and `STATED_CAUSES.md` in the labels). Check whether contested births have a higher early revision hazard.

### C. Needs new data (lowest feasibility)

11. **Performance feedback and aspiration (Argote Ch. 2; Cyert & March).** Needs match-outcome series (draw rates, runs per wicket, over rates) by period to test whether shortfalls trigger rule search in the affected aspect.

12. **Tolerance for obsolescence measured directly.** Needs evidence of provisions known to be ignored in practice before removal, e.g. from Wisden or MCC minutes. This would turn the OBR state into something observed.

---

## Open conceptual questions

- **What is the cricket "rule"?** A canonical Law, an aspect provision node, or an event? Schulz's results depend on the unit: rules stabilise while versions do not. Run analyses at two levels (Law, provision) and compare.
- **Which clock?** Years, editions, or cumulative changes. Edition timing is itself endogenous: MCC republishes when there is enough to change. This may mechanically produce apparent positive duration dependence measured in years and negative dependence measured in editions.
- **Single rule-maker vs population.** Density dependence in Schulz is partly about competition for attention among rule-making bodies and problem areas. With MCC as sole author (sharing with ICC in later decades), "subpopulations" would have to be aspects, sections, or Law families.
- **What counts as suspension?** Removal in a recodification can be a real abolition, a merge, or a move into Notes or Appendices. The relocation taxonomy helps, but some "deaths" are rewrites.
- **Are aspect `links.csv` relations comparable to CPG citations?** Most are inferred interactions, not printed cross-references.
- **Is the Laws' "environment" observable?** Schulz's legislation measure worked because it was explicit and dated. Cricket's equivalent (technology, commercial formats, international governance) needs a defensible dated series.
- **Does the biological framing line up?** The owner's prior paper treats rule accretion as an evolving regulatory system. Schulz's obsolescence clock, OBR, and network strain are behavioural-organisational mechanisms. Which of them have analogues in the regulatory-network models, and which are specific to deliberating rule-makers? (Open question, not addressed by these papers.)

---

## Sources consulted (web)

- Stanford GSB book page: https://www.gsb.stanford.edu/faculty-research/books/dynamics-rules
- Google Books (table of contents): https://books.google.com/books/about/The_Dynamics_of_Rules.html?id=JT4LyDfDDw8C
- APSR review abstract (Ostrom): https://www.cambridge.org/core/journals/american-political-science-review/article/abs/dynamics-of-rules-change-in-written-organizational-codes-by-james-g-march-martin-schulz-and-xueguang-zhou-stanford-stanford-university-press-2000-228p-5500-cloth-2495-paper/E250D132037A5FE2934395E4A954C35F
- Publisher record: https://www.sup.org/books/business/dynamics-rules
