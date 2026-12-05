# WIDE tree: parent rules

Applies the parent policy of `ASPECT_TREES_SPEC.md` (rules 1-5). Built 2026-12-05. Scope: the wide-ball rule only; the no-ball is a
separate aspect (NOBALL) and is recorded only as links (shared sentences, no-ball precedence, ball coming to rest).

Coverage: 36 dataset editions (1806, 1816-2019). The aspect is absent 1752-1803 (Rait Kerr serial 17: "Wides were not recognised") and in
the dataset's 1809 text (edition artefact, see below). The 1902-1932 Instructions to Umpires (Code of Signalling), the 1939-1968 Notes for
Scorers and Umpires, and the Notes printed under the Wide, Over and Scoring Laws are all covered. No one-day or single-wicket section in any
edition has a wide provision.

## Concepts

| Node | Label | Parent | Rule / justification |
|---|---|---|---|
| WIDE.C01 | What is a wide | 1806-2019: WIDE | The definition and the "not a wide" cases. Single direct child (P01) in 1806-1902 except where P09 sits beside it; kept because it carries 2-4 direct children from 1906 (rule 3). |
| WIDE.C02 | The call, signal and revocation | 1823-1828, 1835-2019: WIDE | Who decides, when the call is made, the signal, revocation, and the ball staying in play after the call (as NOBALL.C09 holds 'Ball not dead on the call'). Single child 1823-1828 and 1884-1900; gains the signal in 1902. |
| WIDE.C03 | Penalty and runs | 1806-1830, 1835-2019: WIDE | The run(s) for a wide and runs run off it. Single child 1806-1830 (P20); two from 1835. |
| WIDE.C06 | Recording and the bowler's analysis | 1835-1857, 1902-1968, 2000-2019: WIDE | Parallel to NOBALL.C12. Unary in most editions (two children only in 1939); kept as a natural scoring grouping and for comparability with the no-ball tree. Absent 1884-1900 and 1980-1992 (no such provision printed). |

Concept id C04 was never used; C05 ('Dismissals off a wide') was dropped before release because it had one child in all but the 1908-1932
editions (same decision as the no-ball tree's removed C13); its provisions sit directly under the root.

## Provisions

| Node | Label | Parent by edition | Rule applied |
|---|---|---|---|
| WIDE.P01 | Out-of-reach test (main definition) | 1806-2019: C01 | Rule 2. One node across all wordings ('cannot play at it' 1806; 'out of distance' 1823; 'not fairly within the reach ... in the opinion of the umpire' 1845; 'so high over or so wide of the wicket' 1884; 'passes out of reach' 1947; two-part test 2000) because each wording replaces the previous test (status `modified`). |
| WIDE.P02 | Normal guard position test | 1947-2019: P01 | Rule 1: a qualification of the reach test (where the striker's reach is judged). |
| WIDE.P03 | Wide stands though striker attempts to hit | 1823-1828: P01 | Rule 1: clarification of the test. |
| WIDE.P04 | Striker moving into reach: not a wide | 1835-1857, 1980-2019: P01 | Rule 1: exception. Same node for the 1845 clause and the 1980 clause (same content); absent 1884-1968. |
| WIDE.P05 | Striker moving out of reach: not a wide | 1980-2019: P01 | Rule 1: exception. |
| WIDE.P06 | Definition: within reach of a normal stroke | 2000-2019: C01 | Rule 4: definition of 'passing wide' relied on by P01/P04/P05 -> child of C01; reliance as a `depends_on` link from P01. |
| WIDE.P07 | Ball touching bat or person: not a wide | 2000-2019: P01 | Rule 1: exception. |
| WIDE.P08 | Note: the test is reach | 1902-1939: P01 | Rule 1: clarification of P01. |
| WIDE.P09 | Ball at rest before the striker: not a wide | 1906-1992: C01 | Rule 2: a separate 'not a wide' case printed in the Wide Law's Notes / 25.3 (not a qualification of the reach sentence). In scope because it is printed in the Wide Law and from 1947 says 'Wide should not be called'. Leaves the aspect in 2000 when it becomes a no-ball (link to NOBALL.P42). |
| WIDE.P10 | Striker's right to hit a ball at rest | 1906-1992: P09 | Rule 1: consequence of P09. |
| WIDE.P11 | Fielding interference: ball replaced | 1962-1992: P10 | Rule 1: sanction protecting P10. |
| WIDE.P12 | Dead ball after one attempt | 1980-1992: P09 | Rule 1: consequence of P09. |
| WIDE.P13 | Umpire adjudges, with or without appeal | 1823-1828, 1835-1857: C02 | Rule 2. |
| WIDE.P14 | Call as soon as the ball passes the striker | 1835-2019: C02 | Rule 2. |
| WIDE.P15 | Wide from the instant of delivery | 2000-2019: P14 | Rule 1: qualifies the timing of P14. |
| WIDE.P16 | Signal: both arms horizontal | 1902-2019: C02 | Rule 2. 1947-1968 printed twice (signal code and Law 28 Note 2); the signal code is quoted, the Note is a link. |
| WIDE.P17 | Call ignored/revoked if striker hits the ball | 1902-2019: P14 | Rule 1: qualification of the call. |
| WIDE.P18 | Call revoked if the delivery is a no-ball | 2000-2019: P14 | Rule 1: qualification of the call. |
| WIDE.P19 | Ball not dead on the call | 1908-2019: C02 | Rule 2 (as NOBALL.P47 under the no-ball call concept). |
| WIDE.P20 | One-run penalty | 1806-2019: C03 | Rule 2. How the run is entered (bye until 1828, then wide) and whether it is additional (from 2000) are modifications of this node, not separate nodes. |
| WIDE.P21 | Penalty stands if a batsman is out | 1980-2019: P20 | Rule 1. |
| WIDE.P22 | All runs from a wide count as wides | 1835-2019: C03 | Rule 2. |
| WIDE.P23 | Note: byes/overthrows off a wide are wides | 1902-1939: P22 | Rule 1. |
| WIDE.P24 | Note: batsmen keep ends after one run | 1902-1939: P22 | Rule 1 (reading of the note is inferred). |
| WIDE.P25 | Wide not counted in the over | 1806-2019: WIDE | Rule 5: a consequence that fits no concept with other provisions -> directly under the root (as NOBALL.P56). |
| WIDE.P26 | Ways of being out off a wide | 1835-1857, 1939-2019: WIDE | Rule 5 directly under the root (former concept C05 removed). One node for the 1835-1857 'run out only' rule and the 1939-2019 lists: both say which dismissals stand. |
| WIDE.P27 | Note: hit wicket off a wide | 1902-1932: WIDE | Rule 5 (no P26 in those editions). Merged into P26 in 1939. |
| WIDE.P28 | Note: stumped or run out off a wide | 1908-1932: WIDE | Rule 5. Merged into P26 in 1939. |
| WIDE.P29 | Bowlers' names entered for wides | 1835-1857: C06 | Rule 2. |
| WIDE.P30 | Wides recorded on the score sheet | 1902-1939: C06 | Rule 2. |
| WIDE.P31 | Scoring method: extras and bowler's analysis | 1939-1968: C06 | Rule 2. |
| WIDE.P32 | Wide runs debited against the bowler | 2000-2019: C06 | Rule 2. |

No node ever changes parent (no `reparented` status).

## Judgement calls that affect branching

1. **Splitting printed sentences.** The 1908 and 1939 notes ('ball not dead ... and the batsman may be out ...') are split into P19 (state of
   the ball, C02) and P28/P26 (dismissals). The 1835 Law 13 sentence shared with the no-ball yields P22 (runs) and P26 (run out only). The
   1884-1939 Law 16 sentence yields P22 (runs run count) and P20 (one run if none run).
2. **One evolving definition node (P01)** rather than a new node per wording: the definition is always one test that each revision replaces;
   the qualifications that are added (guard position, moving in/out, contact, definition of 'wide') get their own nodes. This keeps P01 with
   3-5 children from 1980 and makes C01 the widest branch.
3. **Ball at rest (P09-P12)** is in scope 1906-1992 because it is printed in the Wide Law and decides that such a ball is not a wide; from
   2000 it is a no-ball and is only a link.
4. **'Ball not dead' sits under the call concept (C02)**, consistent with the no-ball tree, not under runs or dismissals.
5. **Concept C05 removed**: dismissal provisions hang from the root (rule 5), as in the no-ball tree.
6. **No-ball precedence**: modelled as P18 (revocation, 2000-2019) plus the 'not being a No ball' words in P01's quote; the 1980-1992
   'which is not a no ball' clause stays inside P22 and is linked to NOBALL.P46.
7. **Status conventions**: `moved` = printed under a different Law or a different numbered clause heading (e.g. 2017 renumbering 25 -> 22);
   pure renumbering of the same clause within the same Law (signals 3.13 -> 3.14) is `unchanged`; Law-number differences that are printing
   or segmentation artefacts (1884 Pile 'Law 49' = official 48B; 1890 48a; 1892/1896 48; 1900 48b; 1823 lost numbers) are `unchanged`.
   `modified` is used only when the reading changes, with 'none' effect rows for modal wording changes that the event pipeline flagged
   (1910 P19, 1914 P30, 1939 P17/P30).

## Branching (all 36 editions pooled, from tree_by_edition.csv)

| Children per internal node | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| As built | 113 | 71 | 32 | 12 | 2 | 14 | 9 |
| Unary concepts contracted | 64 | 71 | 32 | 12 | 2 | 14 | 9 |
| As built, excluding 1806, 1816, 1830, 1857, 1890, 1900 | 100 | 67 | 29 | 10 | 2 | 13 | 9 |

Remaining unary concept-editions: C01 (1820-1835, 1884-1902 in part), C02 (1823-1828, 1884-1896), C03 (1820-1828), C06 (most editions).

## Editions to flag or exclude (for this aspect)

| Dataset edition | Problem | Effect on this tree | Recommendation |
|---|---|---|---|
| 1806 | J. Bailey printing c.1809-11, later than the dataset's 1809 | The Wide Law 'appears' in 1806, 'disappears' in 1809, 're-appears' 1816 (rows tagged EDITION_ARTEFACT_1806_1809) | Exclude 1806 and 1809 from change counts; true first appearance c.1810-11 (S16 serial 56, Lambert 1810) |
| 1809 | Baxter (Lewes) booklet | No wide provision (aspect absent) | Exclude |
| 1816 | AI clean-up invented 'to be put down to them' (raw OCR 'to the/') | P20 quote stops before the invented word; status unchanged | Use with care (wording only) |
| 1828 | Reprint stopping before the 19 May 1828 amendments | Still 'put down to the byes'; the 1828 wide-as-wide change (serial 71) first shows in 1830 | Flag (dating) |
| 1830 | Unofficial booklet repeating 1819/1820 wording | P01 reverts, P03/P13/C02 vanish, but P20 shows 'as a wide ball' | Exclude from change counts (rows tagged EDITION_ARTEFACT_1830) |
| "1835" | 1835 Code as amended to c.1845 | Shows the 1844 'all runs' rule (serial 89), the 1845 definition and moving-into-reach rule (serial 91), and the c.1844 bowlers' names clause; not the 1835 'ball dead on the call' rule (serial 80) | Treat as c.1845 in any dating |
| 1857 | Toronto reprint, pages 10-11 missing | Laws 12-13 are in the raw OCR (genuine); Law 45 (call timing, P14) is imputed from 1835 | Flag P14 only |
| 1884, 1890, 1892, 1896, 1900 | Pile numbering; pocket reprint; Wright pamphlet | Wide content agrees with the ACS 1884 text (S35-01); only Law numbers of the call Law differ | Usable; location labels only |

## Label events not cited in changes.csv (checked)

- 1823_1828_E008 ('even although' -> 'even though', Law 12 numbering): wording, and the 1823 numbers were lost in clean-up; P01/P03/P20 unchanged.
- 1835_1857_E002 ('parties' -> 'party receiving the innings'): wording; P20 unchanged.
- 1900_1902_E053 ('special care' -> 'especial care', 'The Umpires'): wording (1900 is the Wright pamphlet); P14 unchanged.
- 1939_1947_E072 (scorers' note re-pointed to Laws 27 and 29; 'Whatever runs' -> 'All runs'): wording; P31 unchanged.
- 1830_1835_E057 (booklet bowling sentences leave a block): segmentation; the wide content is covered by 1830_1835_E006/E007.
- 1857_1884_E021, 1939_1947_E040, 2008_2010_E057 (bye definitions excluding wides) and 2008_2010_E029/E034/E089, 2010_2017_E026/E041
  (penalty lists, short runs, boundaries, fielding, valid ball): recorded as links, not tree nodes.
- Over-length events (1884_1890_E011, 1896_1900_E017, 1968_1980_E020, 1992_2000_E021 except as cited for P25) do not change the wide rule.
- 2010 P04 ('with his bat' dropped) and the 1947 removal of the Law 13 score-sheet note have no event id.
- Label 1992_2000_E024 says 'metric figures introduced for the wide guidelines': the 2000 Law text has no wide guidelines (they are playing
  conditions); the label is wrong on that point.
