# H1 - Adversarial verification of the L.B.W. aspect tree (`rule_changes/data/aspects/lbw/`)

Reviewer: independent, read-only. Date: 2026-12-04. Files reviewed: nodes.csv (33 nodes), tree_by_edition.csv (618 rows, 42 editions 1774-2019),
changes.csv (95 rows), links.csv (116 rows). `check_aspect.py` reports PROBLEMS: 0 (quotes are verbatim; format is valid).
Sources opened: processed and raw edition texts, Rait Kerr 1950 (S16) text and gold chronology, ACS S08/S10 local texts, Wikipedia S13 (fetched).

## Verdict table

| Check | Items checked | Correct | Problems |
|---|---|---|---|
| 1. Blind rebuild, provisions (10 editions: 1774, 1823, 1884, 1902, 1939, 1947, 1962, 1980, 2000, 2017) | 119 provision-instances (117 in dataset + 2 found only by me) | 117 present in both; 0 dataset provisions unsupported by the text | 2 missing (1947, 1962: Law 36 Note 1 "hand holding the bat ... part of it for ... Law 39"; same in 1968) |
| 1. Blind rebuild, parent assignment | 117 | 101 agree | 16 rows disagree, all from 5 recurring policy choices (P23, P11/P12, P08, P03 after 1980, P04 after 2000) |
| 2. Completeness, all 44 editions | 9 search patterns over all texts | Main Law, Notes 1902-1939, 1932 notes, Law 31/34/30 notes, Appendix D/A, Law 6.3/5.6 all represented | 1 missing provision (1947-1968), 3 missing interactions/links (no-ball exclusion pre-1884 and 1947-1968; wicket-keeper "not out except" rule; leg-bye link after 1939) |
| 3. changes.csv random sample (30 rows, seed 7: X003 006 012 013 014 016 018 019 021 023 027 031 034 037 038 041 050 051 052 059 060 063 065 067 072 075 083 089 092 093) | 30 | text 30/30, edition steps and lag notes 30/30, effect support 29/30 | 1 minor overreach (X050); 4 status-policy issues (X018, X089, X093 'modified' with no change in play; X024 likewise outside sample) |
| 3b. Targeted extra rows (X005, X007, X017, X022, X035, X036, X046, X058, X062, X069, X074, X077, X094) | 13 | 10 | X005, X007 'stated' overclaim; X017 quotes facsimile wording instead of the dataset 1820 text (noted, minor) |
| 4. Policy consistency | 33 nodes, all editions | rule 1 mostly applied; definitions under concepts (rule 4) OK | 2 padded concepts (C03, C04); 0 'reparented' rows although P03's meaning changes; 18 'modify' rows that the dataset itself says have no change in play |
| 5. Event labels vs changes.csv | 24 L.B.W. events from `aspect_grep --labels` + keyword search of event_labels_all.csv | 22 represented | 1939_1947_E050 and 1947_1952_E014 not cited (the latter is the event for X056, whose event_ids is blank); 2010_2017_E002 (Appendix A off-side definition) not cited for P10 |

## Blind rebuild detail (check 1)

My provision lists were made from the texts before opening tree_by_edition.csv.

- 1774 (4): out (P01), leg (P02), "with a design to stop the ball" (P23), "actually prevents the ball from hitting his wicket" (P16). Agree.
- 1823 (5): P01, "any Part of his Person" (P02), "in the opinion of the Umpire at the Bowler's Wicket" (P21), "delivered in a straight line" (P07), "would have hit it" (P16). Agree.
- 1884 (5): same five, "pitched"; name "Leg before Wicket". Agree.
- 1902 (8): the five + Notes: round the wicket (P11), three considerations (P22), "immaterial whether the ball breaks" (P12). Agree.
- 1939 (14): P01 P02 P03 P05 P06 P07 P08 P11 P12 P13 P16 P18 P21 P22. Agree. (The checklist (iii) "which first intercepted the ball" is folded into P22; X072 notes it. Acceptable.)
- 1947 (13): I first missed P05 (Law 31 Note 5 "the term 'person' includes a player's dress and equipment as normally worn"); the dataset has it correctly. **Dataset lacks** Law 36 (Handled the ball) Note 1: "A hand holding the bat is regarded as part of it for the purposes of Laws 36, 37 and 39" (1947 processed l.348-349; also 1952 l.351, 1962 l.383, 1968 l.672; ACS S08 l.715, S10 l.658). Law 39 is L.B.W.
- 1962 (15): agree, plus the same missing Law 36 Note 1.
- 1980 (16): agree.
- 2000 (18): agree (Law 6.3, Appendix D person, Law 30.2 included).
- 2017 (19): agree. Law 18.11.1.5 ("LBW": not-out batsman returns to his original end) is recorded only as a link; acceptable, but it is the one L.B.W.-specific consequence rule printed outside Law 36 that is not a node.

Parent disagreements (my placement under the spec's rule 1 vs dataset):
- 1774-1786 P23 "with a design to stop the ball": a qualification of P01, so child of P01 (dataset: root). 3 rows.
- 1902-1939 P11 "may be out L.B.W. although the bowler is bowling round the wicket": a clarification of the pitch-line condition, so child of P07 (dataset: C02). Its sibling note P12 ("immaterial whether the ball breaks") is placed as child of P11, although its first sentence clarifies P07 generally. Inconsistent: P11 is treated as a free provision, P12 as a clarification.
- 1939 on P08 "or shall have been pitched on the off side": an alternative qualifying condition (extension), not an exception/proviso of P07; better a sibling under C02. Arguable; recorded as disagreement.
- 1980 on P03: from 1980 the quote is "touched his bat or a hand holding the bat" and from 2000 Law 6.3 "shall be regarded as the ball striking or touching the bat". This is a rule about the bat-first condition (C05/P18, as links.csv itself says: "P18 depends_on ... LBW.P03"), no longer an exclusion from the person. It stays under P02 with no 'reparented' status.
- 2000 on P04 "A hand ... not holding the bat is part of the batsman's person": a clarification of the person definition (P05), not of P03.

## Problems (one line each: evidence, recommended fix)

1. MISSING PROVISION 1947-1968: Law 36 Note 1 "A hand holding the bat is regarded as part of it for the purposes of Laws 36, 37 and 39" (1947 l.348) applies to L.B.W. and is the direct predecessor of 2000 Law 6.3 (P03). Fix: add as a provision (or as P03/P18 child) for 1947, 1952, 1962, 1968, with changes rows add 1939->1947 (event 1939_1947_E050) and remove/merge 1968->1980; update X061 ("already so by the 1955/56 note": it was also so by this 1947 note).
2. MISSING INTERACTION pre-1884: the no-ball rule "shall not be put out, except by running out" (1806 l.31, 1816 l.54, 1828 l.27, 1857 l.75) excludes L.B.W. from a no-ball; links.csv records it only from 1884, and not for 1947-1968 (1947 l.219 "The Striker shall be out from a 'No Ball' ..."). Fix: add the link for every edition where the clause is printed (check 1774/1788 too); or, better, treat it as P24 from its first appearance and make the 1980 row a move/modify rather than "add".
3. MISSING INTERACTION: wicket-keeper rule (1884 Law 42 "the Striker shall not be out, excepting under Laws 26, 27, 28, 29, and 30"; 1947 l.439 "except under Laws 36, 37, 40 and 41") excludes L.B.W. when the keeper offends. Fix: add links for the editions where printed.
4. Leg-bye link (person "hand excepted" / "hand holding the bat") stops at 1939; 1947-2019 bye/leg-bye laws still carry it (1952 Law 30, 1992 l.1022 "except a hand holding the bat"). Fix: extend links.
5. X005 (1774 P02) effect_basis 'stated': "other parts of the body did not" count is not in S16 serial 32, which only remarks on "the use of the word 'leg' instead of 'person'". Fix: 'inferred'.
6. X007 (1774 P23) effect_basis 'stated': S16 serial 32 says only that the Law "placed a very heavy premium on good umpiring"; "an accidental leg in the way was not out" is reasoning. Fix: split the claim or mark 'inferred'.
7. X050 (1947 P14) 'stated': S16 u4 says the Law "is more closely defined in respect of a ball hitting the striker either full-pitch or above the level of the bails"; the example "the ball keeps low then rises" is unsupported and odd. Fix: drop the example or mark that part inferred.
8. X017 what_changed quotes the old wording "shall have pitched" from the facsimile (S32-02), while the dataset 1820 text reads "shall pitch" (AI clean-up artefact). The note on X015 explains this, but X017 should also say the quote is the facsimile's.
9. X056 (1947->1952 P05) has blank event_ids although 1947_1952_E014 describes exactly this change. Fix: cite it.
10. P10 (2017/2019) "See Appendix A.13": event 2010_2017_E002 (Appendix A adds off side/on side definitions) not cited; consider a changes row or note for P10 2017 (the definition becomes an Appendix entry).
11. STATUS POLICY: 18 'modify' rows have practical_effect "No change in play" or "None" (X015, X018, X019, X020, X021, X023, X024, X052, X053, X056, X061, X073, X079, X080, X085, X088, X089, X093). Several are pure tense/word-order/cross-reference renumbering (X015 1816 'has pitched'; X018 1828 'stops'; X024 1902 'part' for 'any part', confirmed in raw 1902 l.248; X088 2010 word order; X093 2017 cross-reference). The spec reserves 'modified' for a changed substance or reading. Fix: decide one rule (e.g. 'unchanged' for wording-only, 'moved' for cross-reference renumbering) and apply it; otherwise branching/change counts are inflated, especially before 1835.
12. PADDING (rule 5): C04 has exactly one direct child (P16) in every edition, and for 1774-1999 no other provision under it at all; C03 has only P13 directly (P14, P15 hang under P13). Fix: either hang P16/P13 directly under the root, or justify C03/C04 in nodes.csv as "natural groupings a cricketer would recognise" (rule 3) and say so.
13. NO RE-PARENTING EVER: 0 'reparented' rows. P03 changes meaning (1980: hand holding the bat treated with the bat; 2000: Law 6.3) and P04 (2000: definition of person) should move (see parent disagreements). Fix: reparent P03 to C05/P18 from 1980 or 2000, and P04 to P05 from 2000, with 'reparent' rows in changes.csv.
14. P23 under root, P11 under C02 vs P12 under P11, P08 under P07: apply rule 1 consistently (see parent disagreements above).
15. P24 'new' in 1980 conflicts with problem 2: the content (no L.B.W. off a no-ball) has existed since at least 1806. X075 says so in its effect but the tree records it as a new provision. Tree-shape statistics for 1980 therefore count an old rule as new.

Verified correct (selection): Rait Kerr serials 20, 32, 43, 67, 87, 99, u6, 128, u4 match the dates and quotes used; S16 p.50-51 confirms the 1888 proposal, the failed 1902 vote (X027), Lyttelton's 1928 formula (X036) and the snick rule "abandoned after the 1933 season" (X037); S16 p.60 ("several of the old Notes to be dropped") supports X043/X047/X048; S16 "three changes ... all directed towards limiting its effect" supports X022; ACS S08 "late 1955 or early 1956" supports X058; ACS S10 (1970) has the hand note but not the four questions (X062, X074); 1932 raw OCR l.383-389 carries the 1937 slip (X031); 1992 text "or was intercepted full pitch" (X077); "simultaneously" absent from 2000/2008/2010 texts (X094); Wikipedia S13 does state the 1972 change "after long controversy over 'pad play'" to penalise a batter who "played no stroke" (X069 'stated' acceptable, but tertiary).

## Overall assessment

The dataset is accurate at the level of text: every quote is verbatim (checker plus my spot checks), every provision in the 10 blind-rebuilt editions is supported by the text, edition dating and edition-lag notes agree with Rait Kerr and the ACS, and the large majority of practical-effect claims are supported or honestly marked 'inferred'. The edition artefacts (1774, 1820, 1830, 1835, 1900) are handled carefully.

The weaker parts are structural, and they matter for the stated goal (branching-factor distribution):
- Do not yet trust the tree shape (parent assignments and branching counts): two concepts are padded, rule 1 is applied inconsistently (P23, P11/P12, P08), and no node is ever re-parented even where meaning changes (P03, P04).
- Do not yet trust 'modified' counts or per-step change counts: 18 'modify' rows are self-described as having no change in play.
- 1947-1968 trees are incomplete by one provision (the Law 36 hand-holding-the-bat note), and the no-ball exclusion is shown as new in 1980 although it is roughly 175 years older.
- The 'stated' label is slightly too generous for the 1774 rows (X005, X007) and X050.

The provision inventory, quotes, dates and most changes rows can be used now. Fix items 1-2 and 11-15 before computing branching or change-rate statistics from this aspect.
