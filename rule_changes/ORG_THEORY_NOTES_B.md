# Organisation-theory notes B: legal rule evolution, sport rule learning, and the cricket Laws

Reading notes on two papers (Jennings, Schulz et al. 2005; Copeland & Babiak 2026), with Schulz (1998) read only for its hypotheses and
discussion, and a map from them onto this dataset. Written 2026-12-05 from full-text reads (pdftotext) of the PDFs in `schulz-papers/`.

Conventions:
- Everything in the paper sections is what the paper says, with page numbers where useful. Numbers are copied from the papers' tables and text.
- **[Inferred]** marks my own reading, interpretation or suggestion, not the authors'.
- **[Data check]** marks a quick tally I made from this repo's files while writing. These are descriptive only and depend on segmentation (see caveats).
- In the Jennings et al. PDF the minus signs in Table 2 are encoded as a control character that plain `pdftotext` drops. The signs below were
  recovered by re-extracting with that character mapped to "-", and they agree with the prose.

---

## 1. Jennings, Schulz, Patient, Gravel & Yuan (2005)

**Citation.** Jennings, P. D., Schulz, M., Patient, D., Gravel, C., & Yuan, K. (2005). Weber and legal rule evolution: The closing of the iron
cage? *Organization Studies*, 26(4), 621-653. doi:10.1177/0170840605051496. (The authors' note says Jennings and Schulz collaborated as equals.)

### Research question
Does a law, as an institution, show the "inexorable proliferation and refinement of rational legal rules" that Weber predicted as part of the
"closing of the iron cage", in the way earlier work found for bureaucratic rules? Two parts: (a) **proliferation**: does the stock of legal rules
grow through births and through revisions that produce new related rules? (b) **refinement**: is there continual refinement of existing sections
and of the law as a system, with fewer redundancies? Then: are the *sources* of births and revisions the ones Weber named (courts and legal
professionals, political parties, economic expansion, shock events such as war)? They frame this as asking "what?" first (descriptive stocks and
flows) and then "how?" and "why?" (models of sources).

### Theory and mechanisms
- **Weber's stage model of legal rationalisation**: custom -> codification with a class of legal professionals -> replacement of less rational by
  more formally and substantively rational rules, ending in "modern law", ideally "a logically clear, internally consistent, and, at least in
  theory, gapless system of rules" (Weber 1968: 656). Its implications: the stock of rules should grow; redundancy should fall; both should be
  driven by Weber's historical factors.
- **Sources of rule evolution (hypotheses)**:
  - H1 (courts): the birth rate rises with recent higher-court citations of the Act; a section's revision rate rises with citations of that
    section. Mechanism: a judicial interpretation makes a rule notorious (signalled as troublesome or useful), drawing lawmakers' attention.
  - H2a (party): births and revisions are higher when progressive (pro-regulation) parties control the state.
  - H2b (transitions): births and revisions are lower during political transitions ("lame duck").
  - H3 (economy): births and revisions rise with regional economic output.
  - H4 (shocks): births and revisions rise in wartime.
- **Rule regimes** (from March, Schulz & Zhou 2000): an overhaul that yields "a new rule book with a radically transformed structure" starts a new
  regime. No directional hypothesis: more modularity might raise local adaptation (more change), or a better-structured system might absorb new
  problems (less change; citing Schulz 1998).
- **Interdependence of changes**: changes come in waves; either *functional interdependence* (interdependent rules must change together, e.g.
  several appeal sections amended together in 1962) or *attention interdependence* (March et al. 2000: attention to one rule spreads to others).
- **Their proposed synthesis: functional differentiation** (Blau 1970; Luhmann 1982; Schulz 1998). It "reduces redundancies in an evolving system
  by differentiating the system into functionally independent cliques of rules that are tied together by a commonality of purpose". It produces
  **punctuated equilibria** when a change needs simultaneous adjustment of all parts but the system lacks the energy to start it. It is
  backward-looking and favours revision over birth. They liken the outcome to Simon's (1962) "architecture of complexity" (greater modularity,
  independent adaptation of parts), and also note a "dark side": path dependence, inefficiency, a "veil of ignorance" towards neighbouring
  domains, possible goal displacement.

### Data and methods
- **Object**: the British Columbia Water Act, 1914-2002 (coded through 2003 in figures). Rule unit = a **law section**. Sources: Statutes of BC
  (SBC) and Revised Statutes of BC (RSBC) in the UBC Law Library; started at 1914 because earlier archives did not let them trace section
  precursors.
- **Scale**: 303 sections in 1914, 61 in 2002; 2,118 section versions over the period. Section versions begin by enactment or modification
  (amendment, re-enactment) and end by amendment, repeal or re-enactment; sections in force at the end are right-censored.
- **Stocks**: number of sections in force and their cumulated text area (square metres of printed text; Figure 1).
- **Content coding**: 72 "content dimensions" in 7 major groups (Physical Operations, Bureaucratic Actors, Constituent Actors, Ends, License
  Procedures, Non-License Procedures, Externalities); each section coded for the dimensions it taps.
- **Dependent variables**: (1) annual count of section **births** (archive's "enactment"): 87 births over the period, mode 0, maximum 25 (in 1929);
  (2) whether a section is **revised** (archive's "amendment"): 683 amendments in total. An amendment "substantially" modifies a section's
  meaning but keeps its main purpose; most amendments *reduced* the text (removing redundancy, simplifying language, or moving content into
  regulations). Effective date used, not assent date. Rule deaths and the big contractions are **not modelled**, because they look historically
  unique and much of the "dead" content survived in other rules.
- **Covariates**: higher-court citations (from Lexis; births model: Act citations in the last five years; revision model: cumulative citations of
  the section); progressive-party control dummy (NDP and earlier equivalents = progressive; Liberal, Social Credit and equivalents =
  conservative; the coalition period in the 0 category); political transitions (election year in the birth model; election within 360 days
  before/after in the revision model; regimes switched in 1916, 1929, 1933, 1941, 1952, 1972, 1974, 1991); lagged real Canadian GDP (1986 $);
  WWI (1914-18) and WWII (1939-45) dummies. Controls: three rule regimes (1914-39, 1940-79, 1980-2002, last omitted), a 1929 dummy (a spike of
  births already in committee before the crash, treated as an anomaly), and in revision models a "previous amendment" dummy.
- **Models**: Poisson regression of annual birth counts (negative binomial checked; no overdispersion), SAS GENMOD; exponential hazard-rate
  model of revisions with split spells (33,853 time slices, 637 events in spells), version age and prior refinement as history terms, SAS
  LIFEREG. (The Poisson model reports 85 observations although the text gives 87 births; the paper does not explain the gap.)

### Main findings
- **The stock declines, not grows**: from 303 sections (1914) to 61 (2002). Much of it is one event: the 352 sections of the 1936 RSBC became
  81 in the 1939 Act, through (1) recombination of sections, (2) moving licensing procedure into regulations, (3) moving hydro-power-for-utilities
  sections into a new Public Utilities Act (1938). Text area fell in parallel, so it is not just merging small sections into big ones. Water law
  was meanwhile becoming *more* important and contested (expert interviews).
- **Punctuated equilibrium**: expansion 1914-39, collapse 1939, expansion 1939-79, a second decline 1979, expansion after 1980.
- **Revisions dominate births**: most change after promulgation is amendment of existing sections, not enactment of new ones. Changes come in
  waves; annual intensities fluctuate strongly, which they read as evidence of external shocks.
- **Refinement / functional differentiation**: the number of content dimensions tapped stayed about constant (all 7 groups throughout), but
  sections per content dimension fell from about 23 (1914) to about 5 (2002): issues once covered by large overlapping blocks are later covered
  by small blocks or single sections, i.e. less redundancy and fewer potential contradictions.
- **Table 2** (unstandardised coefficients, SE in parentheses):

| Variable | Births (Poisson) | Revisions (hazard) |
|---|---|---|
| Recent higher-court citation | 0.0568*** (0.0180) | 0.1261** (0.0354) |
| Progressive party in control | 1.2295*** (0.3468) | 1.1422*** (0.1134) |
| Political transition | -2.1718*** (0.7344) | -1.2289*** (0.1605) |
| Lagged real GDP | -0.2283** (0.1010) | -0.3400*** (0.0305) |
| WWI | 0.3164 (0.4422) | 0.4218*** (0.1563) |
| WWII | 0.0362 (0.6362) | 2.2135*** (0.1600) |
| Regime 1 (1914-39) | -2.4048* (1.6172) | -6.1661*** (0.4774) |
| Regime 2 (1940-79) | -0.9500 (1.099) | -4.1895*** (0.3704) |
| 1929 | 6.0148*** (0.8395) | 1.2540*** (0.3421) |
| Previous amendment | n/a | 0.5139*** (0.1031) |

  So: H1 supported (courts raise births and revisions; extra tests say the court effect is larger during overhauls); H2a and H2b supported;
  H3 **reversed** (GDP is negatively associated with births and revisions); H4 partly supported (wars raise revisions, not births; few birth events
  limit power). Per-rule revision hazards are *higher* in the latest regime once the smaller number of rules at risk is accounted for, so
  relative volatility rose; they speculate a new punctuation may be coming. Shock events, depressions and political upheaval are **not**
  associated with the points of punctuation: "the 'usual suspects' for massive change ... did not appear to play a dominant role".
- **Implications they draw**: Weber would not have predicted (1) contraction; (2) revision outweighing birth (rationalisation as "rumination
  rather than innovation", learning in the sense of Schulz 2001); (3) punctuated equilibria; (4) the negative economic effect. They suggest a
  rule system's trajectory depends on its origin: "the larger and more diverse the legacy of rules, the more likely that a newly formed rule
  system will contract" (preliminary support from the US Clean Water Act over 30 years).

### Concepts and measures transplantable to the cricket Laws
- **Stocks and flows**: number of rule units in force and total text, per edition; births vs revisions vs deaths per step.
- **Rule regimes** defined by overhauls that produce a structurally new rule book (cricket: the recodifications).
- **Births vs revisions ratio** as a test of "proliferation by birth" vs "rationalisation by revision".
- **Redundancy / functional differentiation**: rule units per content dimension; the content-coded section x dimension matrix.
- **Revision hazard per rule** with a prior-revision term and version age (recurrent-event, split-spell design).
- **Court citation as attention signal**: a rule made notorious by a dispute is more likely to be revised.
- **Functional vs attention interdependence** for waves of co-occurring changes.
- **Not modelling deaths when content migrates**: their stated reason for leaving out deaths is exactly what the cricket RELOCATION tags address.

### Caveats on transferability
- A statute under a parliament with courts, parties and elections has no direct cricket analogue: the MCC is a private club whose authority over
  the Laws is conventional [Inferred]. Court citations, party control and elections have no obvious cricket counterparts; possible proxies are
  disputes and incidents recorded by Rait Kerr, or changes in MCC committee personnel [Inferred], neither currently coded.
- Their time unit is the year with exact effective dates; the cricket data are **editions** at irregular intervals (1 to 27 years apart), so
  rates need an exposure offset and timing is only bounded.
- The Water Act began as a consolidation of heterogeneous earlier provisions; their own explanation for contraction is that origin. Cricket's
  1744/1752 code is a short single code that grew, a different starting condition [Inferred]; their "legacy size predicts contraction" idea
  would predict growth for cricket, at least early on.
- Their own caveats: one law, one region, one type of law (resource law); a "wet" jurisdiction under a single provincial government.

---

## 2. Copeland & Babiak (2026)

**Citation.** Copeland, A. A., & Babiak, K. (2026). From play to policy: Examining rule modifications in sport through organizational learning
and performance feedback lenses. *Journal of Sport Management*, 40, 17-29. doi:10.1123/jsm.2024-0370.

### Research question
"How do sport organizations modify their rules over time to manage performance deviations relative to organizational goals?" They argue that
institutional accounts of sport rule change (field-level pressures, isolated rules) miss four things: rule books are large systems with intrinsic
properties (March et al. 2000; Schulz 1998); modifications take different forms (create, revise, remove); rules are modified repeatedly
(e.g. the NFL chop-block rule, revised until finally banned); and organisations pursue goals beyond institutional pressure.

### Theory and mechanisms
- **Organisational learning**: rules store knowledge (Levitt & March 1988; Beck & Kieser 2003), so a rule modification is evidence that something
  was learned.
- **Performance feedback** (Cyert & March 1963; Greve): when performance deviates from a goal, the organisation searches for a fix. Rules are
  *local* resources, so modifying them is **exploitative search** (Levinthal & March 1981; March 1991).
- **Goals of the NFL Competition Committee (CC)**, built from the CC's published criteria (improve the game; officiating; coaching; can the
  player apply it; player protection) and CC statements, with hypotheses:
  - Competitive balance: H1 modifications rise with margin of victory; H2 rise with home-team winning percentage.
  - Fan appeal: H3 fall with points per game; H4 fall with yards per game.
  - Adherence and enforcement: H5 rise with infractions (penalties).
  - Player health and safety: H6 rise with injuries.
  - Financial performance: H7 rise with revenues (slack funds analytic search; they note the opposite argument too).
- Controls: commissioner tenure ("regime", following March et al. 2000 on administration tenure) and media coverage (Factiva count of articles in
  five top US newspapers mentioning NFL, rule and competition committee).

### Data and methods
- **Object**: NFL rule books for 22 seasons, 2001-2022; abstract reports "an archival collection of 10,277 National Football League rules"
  (the models use 669 rules in 19 chapters with 10,047 rule-year observations, so 10,277 is probably rule-years [Inferred]). Rule books were
  OCR'd with AWS Textract, structural markers (chapter / section / article) added by hand, and parsed with Python; accuracy checked by comparing
  manual and computational counts of markers.
- **Hierarchy**: chapters > sections > articles. A rule *birth* = a new chapter, section or article vs the previous year. A rule *change* = a
  revision (text of a chapter, section or article altered, each independently of its children) or a deletion; revisions and deletions are pooled,
  following Schulz & Beck (2002).
- **Annual decision process**: the CC meets each off-season; a change needs at least 75% of owners.
- **Predictors** (regular season; standardised): margin of victory, home-team win %, points per game, yards per game, penalties called and
  accepted, injuries (injured-reserve or injury transactions Aug-Feb), league revenues. Points and yards were collinear (VIF for yards 12.64), so
  they were combined into a points-to-yards ratio. The text speaks of change "the following season" [so predictors precede the rule-book change].
- **Births**: chapter-year counts, 400 observations with 389 zeros; zero-inflated negative binomial (overdispersion confirmed). Four models with
  different inflation variables (none; infractions; regime tenure; both).
- **Changes**: mixed-effects logistic regression of change (1/0) per rule-year, random intercepts for chapter and for rule within chapter; robust
  SEs; models 7-8 Winsorise predictors at 5/95%; models 6 and 8 add a linear year trend. Rule-years in the birth year are excluded.

### Main findings
- **Births** (ZINB): margin of victory and home win % never significant (H1, H2 not supported). Points-to-yards ratio positive and significant
  in models 1-3 (e.g. 1.898***, model 3), the wrong sign for H3/H4. Infractions negative, marginally significant only in model 4 (-4.197*; the
  text calls this a 98.8% decrease in expected births per SD), so H5 not supported. **Injuries positive and significant** in all models
  (4.103*** to 4.722***): H6 supported. Revenues negative (-4.437** to -4.529** in models 1-3, n.s. in model 4), H7 rejected. In model 4's
  inflation part, regime tenure is positive and marginal (1.919*): long-tenured commissioners produce more structural zeros (fewer births).
- **Changes** (mixed logit): margin of victory positive but n.s. (H1 not supported); **home-team win % positive and significant in all models**
  (0.184** to 0.291***; model 8: +29.7% odds of a change next season per SD), H2 supported; points-to-yards ratio positive and significant only
  without the time trend (H3/H4 partial, and wrong sign); **infractions positive and significant in all models** (0.462** to 0.619**), H5
  supported; injuries positive without the trend, negative n.s. with it (H6 partial); revenues negative and significant with the trend
  (-1.067**, -1.302**), H7 partial. Regime age (commissioner tenure) negative and significant in all models (-0.366*** to -0.670***).
  Variance: rule-within-chapter random intercept significant (about 1.1), chapter-level not (about 0.14).
- **Interpretation they offer**: learning/performance-feedback theory explains **incremental change (revisions, deletions)** better than
  **radical change (births)**. Births may follow novel problems and field-level institutional pressure (the injury effect; citing Schulz 1998
  that rules are created when novel problems arise) and exploratory rather than exploitative search. Learning is "mediated by the organization
  of the rule books" and the NFL "converts their experience of applying all rules into modifications of specific rules". Practical points: clear
  goals and processes, exploratory search (the 2024 kickoff rule borrowed from the XFL) and explicitly temporary rule trials.
- **Their limitations**: no stakeholder/CC member data; multiple goals may conflict and the design cannot separate them; feedback cadence may
  differ in other sports (they cite IFAB-governed football, where many leagues on different calendars apply one body's rules).

### Concepts and measures transplantable to the cricket Laws
- **Birth vs change split, with different models**: births counted at the container level (chapter-year; for cricket, Law-step or
  aspect-step), changes as per-rule binary events with random effects for rule and container.
- **Hierarchical rule book** (chapter / section / article) as the structure through which learning is mediated, matching the Law / provision
  hierarchy here and the content trees in `data/aspects/`.
- **Goal-relevant performance metrics** as triggers (balance between bat and ball, draws, enforcement trouble, injuries).
- **Regime tenure** of the rule-making leadership as an inertia variable.
- **Enforceability as a goal**: the chop-block quote ("this rule ... always ends up at the top" of officials' difficulties) parallels the
  cricket STRUCTURAL `clarification_umpire_workability` subtype.
- **Iterated revision of one rule until a terminal form** (chop block): measurable here as revision chains of one node in an aspect tree.

### Caveats on transferability
- 22 annual rule books versus 44 irregular editions over 267 years: cricket cannot be modelled year by year with annual performance data, and
  the lag between a problem and a new edition can be decades.
- Performance metrics for cricket (runs per wicket, draw rates, dismissal-type shares, over rates) would have to be assembled from outside this
  repo, and for the 18th-19th centuries are thin or absent [Inferred].
- NFL goals are partly published (CC criteria). The MCC's stated aims exist for some codes (preface source S01 for 1947/1980/1992/2000) but not
  per change; in this dataset the closest analogue is the event-level cause label, which is a different kind of evidence (documented reasons
  rather than inferred goal deviations) [Inferred].
- Their results are mixed and several signs run against hypotheses; effect sizes for births are very large per SD (99% changes) on 11 non-zero
  chapter-years, so they are fragile [Inferred].
- The NFL is a single league that both runs the competition and writes the rules; the MCC writes Laws that many competitions apply, often with
  their own playing conditions, so feedback to the MCC is indirect [Inferred; this is the IFAB situation Copeland & Babiak flag].

---

## 3. Schulz (1998), hypotheses and discussion only

**Citation.** Schulz, M. (1998). Limits to bureaucratic growth: The density dependence of organizational rule births. *Administrative Science
Quarterly*, 43(4), 845-876.

Data (for orientation): a large US research university; administrative rules ("Administrative Guide", 1961-1990, six subpopulations:
personnel, accounting, procurement, general organisation, services, external property) and academic rules (1889-1987; made by the Academic
Council 1891-1967 and the Faculty Senate from 1968; student vs faculty rules).

Hypotheses:
- H1 (bureaucratisation): rule birth rate **increases** with rule density (rules breed rules).
- H2 (differential problem supply): birth rates are higher in boundary-spanning areas, areas with many agency problems, and wide/heterogeneous areas.
- H3 (absorption / sorting): birth rate **declines** with rule density. *Absorption*: rules absorb problems by preemption (one rule per issue)
  and codification traps (stretching old rules to new problems). *Sorting by recurrence*: frequent problems are codified first, so the remaining
  pool holds ever rarer problems and arrivals slow.
- H4 (turbulence): negative density dependence is stronger in calm areas, weaker (closer to zero) in turbulent ones, because new problem
  sources replenish the pool.
- H5 (recycling): birth rate increases with the number of suspensions (repeals) of other rules: suspended rules release problems.
- Also tested: local (subpopulation) vs global density (community-ecology question) and liability of newness (population age).

Discussion points: negative density dependence in most populations; essentially no support for H1; recycling supported in most populations;
**local density and suspension effects stronger than global** (administrative model 4: local density -.063 vs global -.041; likelihood-ratio
100.07 on 2 df), favouring "multiple, independent rule populations"; turbulence only partly supported (accounting, calm, strong negative density
dependence; personnel, turbulent, none; but procurement, turbulent, also strongly negative, perhaps intentional comprehensive absorption);
revision activity has little effect on births and does not remove the density effect; no liability-of-newness effect. Rule stocks still grew
(Guide 34 rules in 1961 to 123 in 1990; senate rules 0 to 257), but "with shrinking increments": the "second law of bureaucracy". Sorting
cannot be cleanly separated from absorption; his suggestive test compares titles of rules born in 1963 (broad, recurrent issues) and 1983
(niche issues such as surplus property sales). Learning implication: codified experience makes new experience scarce, so learning by
codification declines.

---

## 4. Where cricket fits in organisation theory

### The organisational form
The Laws of Cricket are a single rule book, kept by one rule-making body (the MCC from its 1788 code; earlier codes by committees of
"Noblemen and Gentlemen" and clubs; general knowledge, not checked against Rait Kerr here) for a game played by many independent agents (players, captains, bowlers inventing new deliveries, umpires) who adapt to
the rules and so create new problems for the rule-maker. It sits between the three cases above [Inferred throughout this subsection]:
- Like the BC Water Act, it is a **codified body of formal rules interpreted by specialists** (umpires, later MCC Laws sub-committees) and
  periodically **recodified** (the dataset has editions for the years usually named as major codes, 1788, 1835, 1884, 1947, 1980, 2000 and
  2017 [general knowledge; confirm against S01/Rait Kerr before coding a recodification dummy], plus intermediate revisions).
  Unlike the Act, it has no legislature, courts, parties or elections; the "court" role is closest to umpires' decisions and public disputes,
  and the "parliament" role to MCC committees.
- Like the NFL rule book, it governs **play** and its triggers include balance between sides, fairness, enforceability and safety. Unlike the
  NFL, the rule-maker does not run the main competitions for most of the period and editions are irregular, so feedback is slower and indirect.
- Like Schulz's university, it is a **rule population** whose births can be analysed by density, with natural subpopulations (Laws, aspects).

### Weber's iron cage
Weber's prediction is proliferation plus refinement towards a "gapless system". Cricket offers the one thing the BC and NFL cases lack: the
**early stages of Weber's own stage model**. The 1744/1752 code records customs; later codes add formal definitions, umpire instructions,
notes and (from the 2000 code) a Preamble on the Spirit of Cricket [general knowledge, Inferred]. The data can show whether the cage "closes":
- **[Data check]** `law_identity/law_nodes.csv` summed per edition: total characters grow from about 5,000 (1752) to 13,000 (1884-1900),
  28,000-30,000 (1914-1932), 53,197 (1939), 44,867 (1947), 73,171 (1980), 136,791 (2000) and 182,212 (2019). The number of Laws falls at
  recodifications (72 in 1939 to 47 in 1947; 47 in 1968 to 42 in 1980) while text keeps growing in the long run. This looks like Jennings et
  al.'s pattern for the *count* of units (contraction at overhauls) but not for *text* (the Water Act lost text too). Caveat: early law counts
  jump around (e.g. 43 in 1828, 14 in 1830), and 1902-1932 instruction sections are unsegmented, so these numbers need cleaning before use.
- So cricket may be a case of **growth with periodic consolidation**: proliferation (Weber) and functional differentiation (Jennings et al.)
  together, rather than either alone [Inferred].

### Legal rule evolution (Jennings et al.)
Direct analogues exist for nearly every construct: rule unit (Law, or provision in an aspect tree), births and revisions (`event_type` and
aspect `change_type`), regimes (recodifications), redundancy (provisions per concept; cross-references in `links.csv`), migration and
recombination (RELOCATION merge/split; renumbering). Their decision not to model deaths because content migrated is solved here by explicit
relocation tags. Their courts-as-attention mechanism has a cricket counterpart in documented incidents (NOVEL_EVENT `single_incident`,
`tactic_abuse`, `bowling_innovation`) [Inferred].

### Performance feedback and learning in sport (Copeland & Babiak)
The cricket cause taxonomy already separates triggers that look like performance feedback (ENJOYMENT: `bowler_batsman_balance` 16,
`avoid_draws` 14, `fairness_spirit` 10; ECONOMY `time_saving`) from novel problems (NOVEL_EVENT 12) and internal rationalisation (STRUCTURAL
475, of which `clarification_umpire_workability` 72). Copeland & Babiak's conclusion that learning explains revisions better and births follow
novel problems is directly testable with these labels: do births carry NOVEL_EVENT causes more often than revisions do? [Inferred] Note that
only 73 events have a causal (non-structural, non-wording) category, and 240 are UNCATEGORISED with no stated cause.

### Density and ecology (Schulz 1998)
The aspect trees give **local rule populations** (five aspects, each a subpopulation with its own density per edition), and the Laws give a
global population. Schulz's local-vs-global test, recycling via removals, and turbulence (aspects under heavy pressure from playing innovation,
such as no-ball and L.B.W., vs calmer ones such as follow-on or declaration) can all be posed [Inferred]. The tree structure adds something Schulz
could not test: **where** in the hierarchy births occur. Sorting by recurrence predicts that later births are rarer contingencies; in a content
tree those should be deeper exceptions and provisos rather than new top-level concepts [Inferred; a proposed operationalisation].

### What the cricket data could contribute that is new
1. **Span**: 1744/1752-2019 (about 275 years), against 90 years (BC Water Act), 98 years (Schulz's academic rules), 22 years (NFL). It covers
   the custom-to-code transition Weber described, which no organisational rule study I read here observes.
2. **Classified causes at event level with an evidence basis** (`stated` / `derived` / `inferred` / `none`, with registered sources). The three
   papers infer causes from covariates; here causes are partly documented per change, so covariate models can be checked against stated reasons.
3. **Content trees within a rule area with branching factors**: a finer measure of differentiation and modularity than "sections per content
   dimension", tracked edition by edition, with re-parenting as an explicit event.
4. **Relocation and renumbering as separate event classes**: merges, splits and pure moves, plus 244 Law renumberings, so "death" vs "absorbed
   into another rule" can be distinguished, the gap Jennings et al. state.
5. **Edition lag**: Rait Kerr's dated decisions vs the first edition that prints them (`gold/raitkerr_chronology.csv`, `date_evidence`, aspect
   `notes`), a measure of the delay between decision and codification that annual-statute studies do not have.
6. **Recodifications as periodic review**: regimes here are recurrent, documented events with stated aims (source S01 for 1947/1980/1992/2000),
   so one can test whether consolidation, births and revisions concentrate at recodifications, and whether (as Jennings et al. found for courts)
   attention effects are larger then.

### Main cautions for any of this
All labels are agent-drafted and unreviewed; some dataset editions are wrong or unreliable printings (`DATA_INTEGRITY_FINDINGS.md`); editions are
irregular, so every rate needs the gap in years as exposure; record and event counts depend on segmentation, and 621 of 1,506 events are
NOT_A_CHANGE; the 1907 new-ball rule is a known missing event; and the MCC's authority, membership and procedures changed over time in ways
not coded in the repo.

---

## 5. Concrete analyses suggested (ranked by feasibility with existing data)

Every rate below should use the edition gap as exposure (`data/editions.csv` `gap_from_previous`, or year differences of `pair`), and should be
run with and without editions flagged unreliable in `DATA_INTEGRITY_FINDINGS.md` and events flagged `source_edition_issue`.

1. **Stocks and flows; punctuated equilibrium (Jennings Figs 1-2).** Units in force (Laws, units, characters) per edition vs births, revisions
   and removals per step, per year of gap. Mark recodification editions. Question: do contractions in the count of Laws coincide with codes and
   is text also cut? Files: `law_identity/law_nodes.csv` (`edition`, `canonical_id`, `units`, `chars`), `law_identity/law_pivot.csv`,
   `final/substantive_changes.csv` (`pair`, `event_type`, `category`), `editions.csv`. Existing figure `figures/07_growth_vs_change.png` is a
   starting point. Fully feasible now (after cleaning early-edition law counts).
2. **Births vs revisions over time and at recodifications (Jennings; Copeland & Babiak).** Ratio of `new_law` + `new_provision` to `revision` +
   `numeric_change` (+ `rewording`) by pair and era, recodification vs ordinary steps. Files: `final/substantive_changes.csv` (`event_type`,
   `pair`, `semantic_only`). Fully feasible.
3. **Schulz density dependence and recycling at aspect level.** For each aspect, births per step = `changes.csv` rows with `change_type` add;
   local density = `provisions` in `metrics_by_edition.csv` at the earlier edition; recycling = removes (`change_type` remove) at the previous step;
   global density = total provisions or Laws (`law_nodes.csv`). Poisson / negative binomial with log(gap) offset, pooled with aspect fixed effects
   and separate slopes (Schulz's local-vs-global and turbulence tests; classify aspects as turbulent or calm by share of NOVEL_EVENT/ENJOYMENT
   causes in their `event_ids`). Files: `data/aspects/<a>/changes.csv`, `metrics_by_edition.csv`, `tree_by_edition.csv`. Feasible now; small
   counts per aspect (lbw changes.csv has 90 rows), so pool.
4. **Revision hazard per Law (Jennings Model 2; March et al. 2000; Copeland & Babiak mixed logit).** One row per canonical Law per edition step
   at risk; outcome = any substantive non-relocation change; covariates: prior revision (0/1 or count), Law age, Law length (`chars`), era /
   recodification dummy, causal-event density in the previous step; random intercept per Law. Files: `law_identity/law_lineage.csv`
   (`canonical_id`, `first_edition`, `last_edition`), `law_nodes.csv`, `final/substantive_changes.csv` (`canonical_law`, `pair`). Feasible; the
   main work is joining events to `canonical_id` and handling Laws whose identity changes.
5. **Sorting by recurrence in the trees (Schulz Table 6, made quantitative).** Depth of each node at first appearance and whether it is an
   exception/proviso (child of a provision) vs a new concept, regressed on edition year. Prediction: later births are deeper and more
   exception-like. Files: `data/aspects/<a>/tree_by_edition.csv` (`edition`, `node_id`, `parent_id`, `status`), `nodes.csv` (`kind`,
   `first_edition`). Feasible now with a small script (depth from `parent_id`).
6. **Functional differentiation and redundancy (Jennings Fig. 3; Simon).** Per edition and aspect: provisions per concept, `printed_locations`
   (how dispersed an aspect is across the book), depth, mean and max branching; cross-references and `depends_on`/`interacts` links per
   provision as interdependence (structural equivalence). Do recodifications reduce printed dispersion and links (modularisation)? Files:
   `metrics_by_edition.csv`, `branching_distribution.csv`, `links.csv` (`relation`), `figures/aspects/aspects_growth_dispersion.png`. Feasible now.
7. **Consolidation and migration (Jennings's recombination / migration).** Counts of RELOCATION `merge`/`split`/`pure_relocation` and
   `relocation_secondary` tags, and Law renumberings (`law_renumbered` rows; `law_lineage.csv` `n_renumberings`), by step, concentrated at
   codes or not. Files: `categories/event_labels_all.csv` (`category`, `subtype`, `relocation_secondary`), `final/changes_all_records_labelled.csv`
   (`op`, `label_level`), `law_lineage.csv`. Feasible now.
8. **Cause-specific birth vs revision (Copeland & Babiak's births-follow-novelty claim).** Cross-tabulate causal `category`/`subtype` by
   `event_type`; test whether NOVEL_EVENT and EXTERNAL_FORCE are over-represented among births and ENJOYMENT / `clarification_umpire_workability`
   among revisions. Files: `categories/event_labels_all.csv`, `final/stated_cause_changes.csv`, aspect `changes.csv` (`effect_basis`). Feasible,
   but n is small (73 causal events; 86 stated-cause rows), so descriptive or exact tests only; restrict to `basis` stated/derived for a robust
   version.
9. **Wave structure: functional vs attention interdependence.** For steps with many changes, are co-changed provisions linked (`links.csv`,
   same aspect concept) more than chance? Files: aspect `changes.csv`, `links.csv`, `tree_by_edition.csv`. Feasible with a permutation test;
   limited to the five aspects.
10. **Edition lag.** Years between Rait Kerr's decision date and the first dataset edition printing it; by era and by whether the change was
    at a recodification. Files: `gold/raitkerr_chronology.csv` (`serial`, `date`, `date_printed`), `categories/raitkerr_drafts.csv`,
    `event_labels_all.csv` (`date_evidence`, free text), aspect `changes.csv` (`notes`). Medium: needs parsing of free-text dates and matching
    serials to events; ends in 1947.
11. **Shock events (Jennings H4).** War dummies (the dataset has 1914, 1918, 1920 and 1939, 1947 editions) and their effect on births vs
    revisions. Files: `substantive_changes.csv`, `editions.csv`. Easy to compute but very low power with edition-level data; treat as descriptive.
12. **Performance feedback proper (Copeland & Babiak H1-H7 analogues).** Batting/bowling balance (runs per wicket), draw share, dismissal-type
    shares (L.B.W. share for the L.B.W. aspect), no-ball/wide counts, over rates, before each change. **Needs external data** (first-class and Test
    aggregates by season), only realistic from the late 19th century, and must be aligned to irregular editions. Lowest feasibility; the
    in-repo proxy is the ENJOYMENT `bowler_batsman_balance` / `avoid_draws` labels.
