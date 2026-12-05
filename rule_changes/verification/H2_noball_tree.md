# H2: Adversarial review of the no-ball aspect tree (`rule_changes/data/aspects/noball/`)

Reviewer: independent, read-only (only this file was written). Date: 2026-12-04.
Inputs: `ASPECT_TREES_SPEC.md`, `DATA_INTEGRITY_FINDINGS.md`, processed and raw texts, `nodes.csv` (82 nodes), `tree_by_edition.csv` (1252 rows),
`changes.csv` (272 rows), `links.csv` (317 rows), Rait Kerr 1950 (S16) text and chronology, the local evidence texts (S01-S05, S09-S11), and a fresh
fetch of the Wikipedia "No-ball" page (to test the S52-01 claims). `check_aspect.py` reports PROBLEMS: 0 (quotes, ids and structure are mechanically valid).

## Verdict table

| Check | Items checked | Correct | Problems |
|---|---|---|---|
| 1. Blind rebuild: provision presence (1752, 1806, 1835, 1884, 1902, 1939, 1947, 1962, 1980 in full; 2000 by section list) | 217 provision-edition instances (179 in the 9 full editions + 38 in 2000) | 217 present and text-supported; 0 unsupported | 3 provisions I would add (P-1 to P-3) |
| 1. Blind rebuild: parent assignment (same 9 editions) | 179 | 170 (95%) | 9 instances, 4 distinct judgements (T-1 to T-4) |
| 2. Completeness over 44 editions (regex sweep of every paragraph against tree quotes) | all no-ball passages in all editions | Every passage that sets a no-ball rule (Laws, Notes, Instructions, Signals, Scorers' notes) is in the tree, except the items listed | 3 missing provisions + 4 missing or wrong links (C-1 to C-6) |
| 3. Changes sample (41 rows: 5 merge, 6 move, 6 remove, 24 others, stratified 1752-2019) | 41 | 35 | 6 (S-1 to S-6) |
| 3b. All 46 `effect_basis = stated` rows checked against the cited source | 46 | 33 | 13 'stated' claims go beyond the source (E-1 to E-10) |
| 3c. edition_from / edition_to / lag notes (all 272 rows, by script and spot check) | 272 | 272 consistent with the spec (re-appearances use the previous dataset edition, which the spec allows) | 3 lag notes missing or wrong (L-1 to L-3) |
| 4. Policy consistency | 13 concepts, all parent changes, single-child chains | scaffold stable (no concept ever re-parented; only P36 changes parent) | 5 policy issues (Q-1 to Q-5) |
| 5. Label events not in changes.csv | 127 non-NOT_A_CHANGE events matching no-ball patterns | 85 covered; 35 of the 42 uncovered are out of scope (creases, LBW, boundaries, runner etc.) | 7 in-scope events not cited (V-1) |
| 5. S52-01 registration | 1 source, 15 citing rows | format valid | weak, not checkable offline, cited as 'stated' beyond its content (R-1) |

## 1. Blind rebuild

I listed each edition's no-ball provisions from the processed text before opening `tree_by_edition.csv` for that edition.

| Edition | My count | Dataset | Presence disagreements |
|---|---|---|---|
| 1752 | 4 (foot behind crease; call; unasked; "though she be struck, or the player is bowled out") | 4 | none |
| 1806 | 6 | 6 | none |
| 1835 | 11 (incl. Law 45 "call No Ball instantly upon delivery") | 11 | none |
| 1884 | 13 | 13 | none |
| 1902 | 27 (Laws 10, 11, 13, 16, 17, 35, 48, 48a, their Notes, Instructions on Law 48, the bowlers' instruction, signalling) | 27 | none |
| 1939 | 36 | 37 | dataset also has P59 ("Such runs count against the bowler in his analysis", scorers' note 1(d)): it is right, I had folded it into P61 |
| 1947 / 1962 | 25 / 25 | 25 / 25 | none (1962 Law 26-27 is the 1947 text) |
| 1980 | 31 | 31 | none; plus one missing note (P-1) |
| 2000 | 38 (Law 24.1-24.15, 40.3, 41.5-41.6, 42.6-42.8, 26.1-26.2, 3 signals, 38, 39) | 38 | none |

Provisions I would add:
- **P-1 (1980, 1992) missing provision.** Law 42 Note (d) defines the fast short-pitched ball that 42.8 penalises: "As a guide, a fast short pitched ball is one which pitches short and passes, or would have passed, above the shoulder height of the Striker". Its full-pitch counterpart, Note (e), is in the tree as P38 under P37. Fix: add it as a child of P35 (a parallel to P38) for 1980-1992, with a remove row at 2000.
- **P-2 (2019) missing definition.** Appendix A.6.7: "For the purposes of these Laws, waist height is defined as ..." (event 2017_2019_E001; S04: "MCC has for the first time put into the Laws a definition of the waist"). Law 41.7.1 depends on it. Fix: add a definition node under C07 (policy 4) or at least a `depends_on` link from P37 in 2019. Neither exists now.
- **P-3 (1939, borderline).** Law 11 Note (d): "If the bowler in running up to deliver the ball allows it to slip from his hand before delivery, the umpire, at his discretion, may allow him to bowl again without penalty"; also Law 13 Note (c)(ii). This is the forerunner of the 1947 "revoke the call if the ball does not leave the bowler's hand" (P45). Fix: decide whether it is in scope. If not, add a link from P45, and say so in a note.

Parent disagreements, with the policy rule each relies on:
- **T-1 (1752, 1755) P62 "though she be struck, or the player is bowled out" sits under C13.** By rule 1 it qualifies the call (P14), the same sentence: "the umpire shall call no ball, though she be struck, or the player is bowled out". It would then be P13 > P14 > {P15, P62}. This is defensible either way, but it creates the 1752 single-child concept C13. Fix: put it under P14, or record the choice in a note.
- **T-2 (1835-1857) P03 (the call for an unfair arm) sits under P02 (not thrown/jerked) only.** The text calls no-ball for infringing "this rule in either of the above particulars", which covers both P02 and P01 (shoulder height). A single parent cannot show both; P01 therefore never has its sanction below it. The same applies in 1816-1828 ("arm extended from the body horizontally" enforces the underhand rule P01). Fix: add an `interacts`/`exception_to` link from P03 to P01, or explain the choice in nodes.csv.
- **T-3 (1884-2019, 6 of my editions) P54 "If the ball, not having been called wide or no-ball, pass the striker ... bye" sits under P53 as a provision.** It is the bye/leg-bye definition in another Law. It only excludes no-balls until 2017. By rule 4 it is a definition and should be a link, not a tree node. It adds a node and a depth level to every tree from 1884. Fix: turn it into a link (`depends_on`/`interacts`) except from 2017, where Law 23.1 really changes no-ball scoring. That 2017 change could sit under P53 as now.
- **T-4 (1980-2019) P14 (the umpire's foot-fault call) sits under P13 (back foot) only.** From 1980 the call covers "(a) the back foot ... or (b) some part of the front foot". From 2010 it covers "all of these three conditions" (P13, P16, P17). The front-foot rule P16, the most important no-ball rule since 1969, therefore has no consequence below it. Fix: from 1980, make P14 a child of C02 with the conditions as siblings, or add explicit links P14 → P16/P17.

## 2. Completeness (all 44 editions)

Method: every paragraph of every processed text matching `no.?ball`, and separately `jerk|thrown|straighten|underarm|elbow|return crease|delivery stride|full pitch|short pitch|bounce|slip|drops the ball|mode of delivery`, was located in the normalised text. It was flagged when no tree quote for that edition fell within 100 characters. Before 1947, every no-ball passage is covered, including the 1902-1932 Instructions, Signalling and Scorers' sections. That is better than the event pipeline, which does not segment them. Uncovered passages after 1947 are mostly cross-references in other Laws: dismissal Laws excluding a no-ball, "the penalty for a No ball ... shall stand" in Laws 18/19/20/28/34/37/38, the runner Law, dead-ball "valid ball" clauses, and signalling-to-scorers bullets. These are adequately summarised by the existing `interacts` links on P50/P63/P64. Real gaps:

- **C-1** P-1 above (1980/1992 short-pitch guide).
- **C-2** P-2 above (2019 waist definition).
- **C-3 (1980, 1992) earliest no-ball-over-wide precedence missing.** Law 25.6: "All runs which are run or result from a wide ball which is not a no ball shall be scored wide balls". P46 ("No ball shall over-ride Wide") starts in 2000, and NB194 calls it "New" with no note. Fix: add a link (or an earlier P46 instance), and add to NB194: "precedence already implicit in 1980/1992 Law 25.6".
- **C-4 (1980, 1992) explicit no-ball exclusions are not linked.** Law 42.10(b) and 42.11(b) apply "the procedures, other than the calling of 'no-ball'" (time-wasting bowler, bowler running on the pitch). Fix: add `interacts` links from P35.
- **C-5 (2017, 2019) wrong Law numbers in a link.** links.csv for P63 says "Bowled (Law 30), Caught (Law 32), LBW (Law 36), Hit wicket (Law 35)". That is right for 2000/2010, but in the 2017 Code Bowled is Law 32 and Caught Law 33 (text: "32.1.1 The striker is out Bowled ...", "33.1 Out Caught"). Fix: correct the 2017 and 2019 rows.
- **C-6 (2017, 2019) obstructing off a no-ball has no link.** Law 37.1.3 "This Law will apply whether or not No ball is called" (2017) is the forerunner of P68 (2019). Fix: add a link, or start a P68-like node in 2017.
- Not gaps (checked): the return-crease "deemed unlimited in length" note (1902-1947) is covered by the P13 `depends_on` crease link. The 1939-1968 short-pitched procedure calls "dead ball", not no-ball, so it is correctly out of scope before 1980. The single-wicket "No hit" (1835-1884) is not a no-ball.

## 3. Status and changes

### Sample of 41 rows (seeded, stratified by period; all 5 merges, 6 moves, 6 removes)
Correct as checked against old/new text and source: NB005, NB020, NB024, NB027, NB044, NB053 (1884 has no bowler-name clause), NB056 (S16 serial 113: "Either umpire may call 'No ball' if not satisfied with the absolute fairness of any delivery"), NB060, NB067, NB080, NB083 (1932 "should call"; 1939 "shall call ... unless the other foot"), NB097, NB104, NB107, NB108, NB119, NB127, NB129, NB146 (properly 'inferred', low), NB154, NB155, NB159, NB160, NB161, NB162, NB175, NB192 (2000 has no "instantly upon delivery"; only "awarded instantly on the call"), NB194, NB196, NB213, NB225, NB227, NB234, NB259, NB264, NB269 (S04: "The feedback ... was, almost universally, negative ... MCC has listened to that feedback").

Problems:
- **S-1 NB014/NB015/NB016 contradict each other.** NB014 says the 1809 absence is "an artefact of the unreliable Baxter (Lewes) 1809 printing; the authentic 1809 Wallis text also lacks the rule ... so the dataset's 1806 is really later than 1809". If Wallis 1809 also lacks it, the absence is not a Baxter artefact. The artefact is the order of the editions: the dataset's 1806 = c.1809-11 per DATA_INTEGRITY_FINDINGS. NB015/NB016 say "Baxter printing artefact" without checking that. The adds at 1803→1806 (NB011-NB013), the removes at 1809 and the re-adds at 1816 (NB017, NB020, NB021) are all products of that ordering. Fix: one consistent note on all eight rows ("dataset 1806 printing post-dates 1809; true first appearance between 1809 and 1811, S16 serials 54-55 'Before 1811'"), and mark the 1809 removes as artefacts in a filterable way. S31-03/S31-04 have no local text, so this reviewer could not check the Wallis claim.
- **S-2 NB029 overclaims a stated effect.** "a large gain in pace and bounce for bowlers" is not in S16 serial 74 or ch.2 p.29-30. The legalisation of round-arm is stated. Fix: drop the clause, or split it out as inferred.
- **S-3 NB136 rests on a weak source.** It is 'stated' from S52-01 (Wikipedia, which says "Bowlers also became skilled in dragging their back foot") plus S10/S11, which give only the text. That is acceptable but tertiary. See R-1.
- **S-4 NB151 has a garbled what_changed.** "Kept in Law 24.2; positional no-balls are called 'at the instant of delivery or as soon as possible thereafter'" mixes in Law 40/41 timing, which is not P43. Fix: say only "Law 26 → Law 24.2 (renumbering), wording kept".
- **S-5 NB182 "Wording only" is doubtful.** 2000 Law 40.3 makes the keeper stay behind "from the moment the ball comes into play", which is a defined start point not in 1980/1992 Law 40.1. That is at least a clarification. Fix: modify with effect 'inferred', or justify 'none' in notes.
- **S-6 NB040 status `moved` is wrong.** P02 is "Law 10 → Law 10" (the notes admit it). Moving out of a shared sentence is not a move to a different Law. Fix: status `modified` (the shoulder clause was dropped from the same sentence) or `unchanged`.

### All 46 'stated' rows against the cited source
Supported: NB001, NB002, NB004 (S16 serial 16: "entailed no penalty, and it would seem that the ball was regarded as dead"), NB007, NB008, NB013, NB017-NB019 (S16 p.26-27: "tactical blunder ... assisted the agitators"), NB030, NB031, NB037, NB039-NB042 (S16 p.40-41: Lord Harris "secured a last-minute addition ... really nothing more than a return to the 1845 formula"), NB056, NB057, NB075 (S16 p.60: the obscure 1912 amendment "was directly responsible for the decision to revise the code"), NB101, NB106 (serial 133), NB138 (Wikipedia: "The change in the Law led to an increase in no-balls", 5 → 25 no-balls), NB242 (S03 "Reason for the change": "removes any doubt over whether the striker may have been distracted ..."), NB249, NB268, NB269, NB270-NB272 (S04 explanations quoted correctly).

Overclaims ('stated' where the source states only the rule, or less):
- **E-1 NB012:** "a deterrent against round-arm". S16 serial 54 says only "The striker is allowed to play at a 'No ball,' and to count any resulting runs". Fix: move that clause to inferred.
- **E-2 NB035:** "An immediate call lets the striker know he may hit freely (and not be out bowled or caught)". Serial 80 says only "specially enjoined to call 'No ball' immediately on delivery". Fix: inferred.
- **E-3 NB038:** "a disciplinary measure". S16 p.33 says the purpose was "to show the parties by whom either score is made". It also says Denison obtained it as an instruction to scorers c.1844, which "appeared quite improperly as part of the Law until the revision of 1884". Fix: correct the effect, add a lag note (c.1844, not 1835), and use the same passage as stated evidence for NB053, which currently says "None stated".
- **E-4 NB055:** "who sees the arm side-on" is not in S16 serial 113 or ch.4 p.49. Fix: drop it or mark it inferred.
- **E-5 NB011:** "protecting the batsman against the new round-arm style". Serial 55 states only the rule. Fix: inferred, or cite ch.2 explicitly for Willes.
- **E-6 NB190:** "Outlawed grubbers/rollers (e.g. the 1981 underarm incident type of delivery)". Neither S01 nor the Wikipedia page mentions the 1981 incident (fresh fetch: not mentioned). Fix: drop the example, inferred.
- **E-7 NB185, NB186, NB187, NB247:** the 2000/2017 dangerous-bowling effects are 'stated' from "S52-01 History". In the page fetched now, the History text verbatim covers only up to the 1980 Code. The 2000-2017 changes appear only as undated present-tense rules. S01/S02 give the rule, not its effect. Fix: inferred, unless a dated source is registered (an MCC 2000 Code preface or explanation).
- **E-8 NB238:** "(e.g. to give away runs or for spot-fixing)". S05 lists the change "without a reason" (its own note), S02 gives the rule, and Wikipedia says only that deliberate overstepping "is no longer available" as a resort. "Spot-fixing" is unsupported. Fix: inferred.
- **E-9 NB251:** "(often a slow bowler's slipped delivery)". S05 item 3 only lists "Delivery bounces more than once". Fix: inferred.
- **E-10 NB252:** "Ends bowlers' use of wide deliveries pitching off the strip". S05 only lists "Delivery pitches off edge of pitch". Fix: inferred.

### Dating and edition lag
- **L-1** NB038 has no lag note (bowler-name clause c.1844, Denison; S16 p.33). The dataset 1835 is the 1835 Code as amended to c.1845, so this should be said, as NB031 does.
- **L-2** NB194 has no note on C-3 (1980 Law 25.6 precedence).
- **L-3** The 1806 group (S-1): the lag note says "Before 1811", but the direction of the artefact (the dataset's 1806 is later than its 1809) is not stated consistently.
- Correct: front-foot rule lag (NB136/NB138: in the 1947 Code 4th edition, 1970, S10, which I confirmed: "if, in the delivery stride, the bowler's front foot lands clear beyond the popping crease"; the dataset 1968 still prints the back-foot law). 1864 over-arm (NB039). 1829 penalty (NB037). 1899 either umpire (NB055). 1912 proviso (NB075). 2013 Finn Law (NB242). 1845 wording in the "1835" text (NB031). 1858 serial 97 noted as not captured.

## 4. Policy consistency

- **Q-1 Many single-child concepts depress the branching factors.** The scaffold is stable: no concept ever changes parent, and C06/C07/C08 sit under C05 consistently from first appearance. But single-child concepts are pervasive. C11 (No-ball and the over) has P56 as its only direct child in every edition 1884-2019. In 1884-1900 and 1947-2019, P56 has no children, so root → C11 → P56 is a pure chain. C02 is the only concept 1774-1803 and 1809, and C13 is single in 1752-1755. C04 is single in 2000-2019, C12 in most editions, and C03 in 1902-1932. The checker shows 4-6 internal nodes with branching 1 in nearly every edition (e.g. 1774-1803: branching {1: 4}). Rule 5 allows a concept that "will gain more or already had more", so this is formally compliant. For the branching-factor analysis it adds a large mass of 1s that reflect the scaffold, not the Laws. Fix: report branching both with and without unary concept nodes (contracting them), or collapse C11 into C10, since a no-ball not counting in the over is a consequence of the call.
- **Q-2 The 1752 depth-4 chain is justified.** root → C02 → P13 (foot rule) → P14 (call) → P15 (unasked). Each step is a consequence or qualification (rule 1). The 7 nodes are not padding, except the extra unary C13 (T-1).
- **Q-3 No 'reparented' status is ever used.** The only parent change in the dataset (P36: P35 → C07 in 2017) is coded `modified`. The spec has no precedence rule for modified+reparented, and NB248 explains it, but the branching analysis cannot find re-parentings by status. Fix: use `reparented`, or add the precedence rule to the spec.
- **Q-4 Related rules sit in different branches.** P24 "Breaking the wicket in delivery not a no-ball" (1902-1968, under P13 in C02) and its reversal P30 (2017, under C05) are not linked. The 1980/1992 Law 23.4(d) "The wicket is broken accidentally ... by the Bowler during his delivery" (ball not dead) continues the P24 line and is not represented. Fix: add a link P30 ↔ P24, and either keep both in one concept or note the deliberate split.
- **Q-5 Rule 1 is applied unevenly where one sanction covers several rules.** See T-2 and T-4.

## 5. Labels and S52-01

- **V-1 In-scope events not cited in changes.csv.** 1911_1913_E002 (Law 10 "either Umpires" → "either Umpire", wording; P03 should carry a 'none' row or the event id). 1932_1939_E023 (Law 28 "No-ball" wording and 1912 tag; P66). 1932_1939_E045 (Law 48 revision tag). 1939_1947_E072 (scorers' note for no-balls moved, "(Law 16)" → "(Laws 27 and 29)"; P61 is `unchanged` in 1947 with no row). 1962_1968_E008 (Law 26 Notes reordered; mode-of-delivery note moved; P09/P10). 2017_2019_E001 (waist definition, P-2). 2010_2017_E026 (deliberate short runs: "signals No ball or Wide if applicable", link level). The other 35 uncovered hits are out of scope (crease Laws, LBW, boundaries, lost ball, runner, pitch damage, bats).
- **R-1 S52-01 is validly registered but a weak source.** It is in `data/evidence/new_sources_aspNOBALL.csv` with the sources.csv header, and the id follows the `S5<n>-NN` pattern. No other aspect uses S52, and every evidence id in changes.csv resolves. Weaknesses: tertiary (Wikipedia); no `local_text`, so it cannot be checked offline; its own note says "Fetched via a summarising fetch tool, not transcribed by hand"; 15 rows cite it, 10 as 'stated'. A fresh fetch confirms the 1963 front-foot passage, the dragging/tall-bowler reasons and the rise in no-balls. It does not confirm, in dated History text, the 2000/2017 claims attributed to it, or the 1981 example (E-6, E-7). Fix: save a local snapshot (revision id) under `data/evidence/text/`, and downgrade the rows in E-6/E-7 to inferred unless an MCC source is found.

## Overall assessment

- **Reliable:** the presence of provisions in every edition and the verbatim quotes. The blind rebuild matched every provision in 9 editions, and the sweep found only three missing provisions in 44 editions. The coverage of the unsegmented 1902-1932 instruction sections is a real strength. Dating of the major milestones agrees with Rait Kerr and the MCC change documents, with lags noted. The 2013-2019 'stated' effects that cite S03/S04 are well supported.
- **Usable with care:** parent structure (95% agreement; the four judgement calls T-1 to T-4 should be fixed or documented). Branching-factor statistics: unary concept chains (Q-1) inflate the count of branching-1 nodes in every edition; compute them both ways before drawing conclusions.
- **Do not trust yet:**
  1. `effect_basis = stated` on the 13 rows in E-1 to E-10 (and S-2). Treat them as inferred.
  2. Any claim resting only on S52-01.
  3. The 1806/1809/1816 add/remove/re-add cycle, and the 1828/1830 removals, as evidence of real rule change. They are edition artefacts and must be filtered before any time-series use.
  4. The 1835 tree as a picture of the 1835 Code (it shows c.1845 wording: P03 1845, P59 c.1844).
