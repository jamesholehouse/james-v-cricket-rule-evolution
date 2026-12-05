# NO-BALL tree: parent rules

Applies the parent policy of `ASPECT_TREES_SPEC.md` (rules 1-5). One line per node: the rule applied and the parent by edition range (`edition: parent`).
Revised 2026-12-04 after verification `rule_changes/verification/H2_noball_tree.md`.

## Concepts

| Node | Label | Parent | Rule / justification |
|---|---|---|---|
| NOBALL.C01 | Fair delivery: the arm | 1806-2019: NOBALL | Concept under the root; the arm-action rules (always >=2 direct children from 1816 except 1830 artefact). |
| NOBALL.C02 | Fair delivery: the feet | 1752-2019: NOBALL | Concept under the root. Before 1980 its only direct child is P13 (the foot rule; the call and Notes hang below P13 by rule 1); kept because it gains siblings in 1980 (front-foot rule, the call) and 2010 (same-side condition) and keeps the scaffold stable (rule 3/5). |
| NOBALL.C03 | Mode of delivery | 1902-2019: NOBALL | Concept under the root. Single child (P09) 1902-1992; kept because it gains the underarm rule (P11) in 2000 and is a natural grouping in the Laws ('Mode of delivery'). |
| NOBALL.C04 | Bowler's throw before delivery | 1884-2019: NOBALL | Concept under the root. Two children 1939-1992; single child 1884-1932 (P25) and 2000-2019 (P27); kept because it had/gains more (rule 5). |
| NOBALL.C05 | Other deliveries called no-ball | 1980-2019: NOBALL | Concept grouping the sub-concepts C06-C08 and two direct provisions. |
| NOBALL.C06 | Fielding-side positions | 1980-2019: NOBALL.C05 | Sub-concept of C05; 3-4 provisions. |
| NOBALL.C07 | Dangerous and unfair bowling | 1980-2019: NOBALL.C05 | Sub-concept of C05; >=2 provisions. |
| NOBALL.C08 | Irregular path of the ball | 2000-2019: NOBALL.C05 | Sub-concept of C05; 2 provisions 2000-2010 (P40, P42), 3 from 2017. |
| NOBALL.C09 | The call and signal | 1835-2019: NOBALL | Concept under the root. Single child 1835-1900 (P43); kept because it gains signal/revoke in 1902. |
| NOBALL.C10 | Runs and penalty | 1806-2019: NOBALL | Concept under the root. Single child 1806-1830 (P48); gains the penalty in 1835. |
| NOBALL.C12 | Recording and bowler's analysis | 1835-2019: NOBALL | Concept under the root. Single child 1835-1857 and 2000-2019 (P59); kept because it carries 2-3 provisions 1902-1968 and is a natural grouping (scoring/analysis). |

Concept ids are stable across revisions: C11 ('No-ball and the over') and C13 ('Dismissals off a no-ball') were removed because each only ever had one direct child (Q-1); their numbers are not reused.

## Provisions

| Node | Label | Parent by edition | Rule applied |
|---|---|---|---|
| NOBALL.P01 | Arm-height limit (underhand, then shoulder) | 1806-1857: NOBALL.C01 | Rule 2: a rule about the arm action -> concept C01. |
| NOBALL.P02 | Ball must be bowled, not thrown | 1816-2019: NOBALL.C01 | Rule 2: the basic arm rule -> C01. |
| NOBALL.P03 | Umpire calls no-ball for unfair arm | 1816-2019: NOBALL.P02 | Rule 1: the call is the consequence of the arm rule -> child of P02 (bowled, not thrown). 1816-1857 it also enforces P01 (arm height); a single parent cannot show both, so P02 is chosen as the rule that persists after 1884 and an `interacts` link P03 -> P01 records the second dependence. |
| NOBALL.P04 | Call unless satisfied of absolute fairness | 1884-1939: NOBALL.C01 | Rule 2: a general benefit-of-doubt rule on fairness of the arm, not a consequence of one sentence -> C01 (merged into P03 in 1947). |
| NOBALL.P05 | Instruction: special attention to Law 48 | 1900-1939: NOBALL.P04 | Rule 1: an instruction stressing P04 -> child of P04. |
| NOBALL.P06 | Striker's-end umpire primarily judges throws | 2000-2019: NOBALL.P03 | Rule 1: qualifies who makes the arm call -> child of P03. |
| NOBALL.P07 | Definition of a throw | 1980-2019: NOBALL.C01 | Rule 4: definition of 'thrown', relied on by P02/P03 -> child of C01; reliance recorded as a `depends_on` link. |
| NOBALL.P08 | Caution, warning and suspension for throwing | 2000-2019: NOBALL.P03 | Rule 1: penalty procedure following the call -> child of P03. |
| NOBALL.P09 | Striker entitled to know mode of delivery | 1902-2019: NOBALL.C03 | Rule 2 -> C03. |
| NOBALL.P10 | No-ball for failing to notify a change | 1939-2019: NOBALL.P09 | Rule 1: the sanction of P09 -> child of P09. |
| NOBALL.P11 | Underarm only by special agreement | 2000-2019: NOBALL.C03 | Rule 2 -> C03 (printed under 'Mode of delivery'). |
| NOBALL.P12 | Underarm delivery called no-ball | 2017-2019: NOBALL.P11 | Rule 1: sanction of P11 -> child of P11. |
| NOBALL.P13 | Delivery foot behind crease / within return crease | 1752-2019: NOBALL.C02 | Rule 2 -> C02. |
| NOBALL.P14 | Umpire calls no-ball for a foot fault | 1752-1968: NOBALL.P13; 1980-2019: NOBALL.C02 | Rule 1 while it enforces one rule: child of P13 (1752-1968). From 1980 the call enforces several sibling conditions (back foot P13, front foot P16, from 2010 same side P17); rule 1 cannot pick one, so it is re-parented to C02 (status `reparented` 1980). |
| NOBALL.P15 | Call made unasked (no appeal needed) | 1752-1857: NOBALL.P14 | Rule 1: qualifies the call -> child of P14. |
| NOBALL.P16 | Front foot behind popping crease | 1980-2019: NOBALL.C02 | Rule 2 -> C02. |
| NOBALL.P17 | Front foot on same side as return crease | 2010-2019: NOBALL.C02 | Rule 2 -> C02 (a third condition, sibling of P13/P16). |
| NOBALL.P18 | Deliberate front-foot no-ball sanctioned | 2017-2019: NOBALL.P16 | Rule 1: penalty for deliberately breaking the front-foot rule -> child of P16. |
| NOBALL.P19 | Both feet behind crease permitted | 1902-1968: NOBALL.P13 | Rule 1: clarification of P13 -> child of P13. |
| NOBALL.P20 | Foot on or outside return crease is no-ball | 1902-1939: NOBALL.P13 | Rule 1: clarification of P13. |
| NOBALL.P21 | Heel over the return crease | 1902-1939: NOBALL.P13 | Rule 1: clarification of P13. |
| NOBALL.P22 | One foot must be grounded | 1902-1939: NOBALL.P13 | Rule 1: clarification of P13. |
| NOBALL.P23 | Foot rule judged at bowler's end | 1913-1939: NOBALL.P14 | Rule 1: says which umpire makes the call P14 -> child of P14. |
| NOBALL.P24 | Breaking the wicket in delivery not a no-ball | 1902-1968: NOBALL.P13 | Rule 1: clarification of the foot rule (printed as its Note) -> child of P13. Its 2017 reversal P30 is a separate node under C05 (opposite content); linked. |
| NOBALL.P25 | Runs from bowler's throw before delivery scored no-balls | 1884-1992: NOBALL.C04 | Rule 2 -> C04. |
| NOBALL.P26 | That throw is not itself a no-ball | 1939-1992: NOBALL.P25 | Rule 1: qualification of P25 -> child of P25. |
| NOBALL.P27 | Throw at striker's end before delivery is no-ball | 1939-2019: NOBALL.C04 | Rule 2 -> C04. |
| NOBALL.P28 | No throwing sanctions for that throw | 2000-2019: NOBALL.P27 | Rule 1: exception to the throwing procedure for P27 -> child of P27. |
| NOBALL.P29 | List of other Laws requiring a no-ball call | 1980-2019: NOBALL.C05 | Rule 2: the No ball Law's general cross-reference to other no-ball triggers -> C05 directly. |
| NOBALL.P30 | Bowler breaking wicket in delivery is no-ball | 2017-2019: NOBALL.C05 | Rule 2 -> C05 (no narrower concept fits; it is not a foot-position rule). |
| NOBALL.P31 | Wicket-keeper in front of wicket | 1980-2019: NOBALL.C06 | Rule 2 -> C06. |
| NOBALL.P32 | More than two on-side fielders behind popping crease | 1980-2019: NOBALL.C06 | Rule 2 -> C06. |
| NOBALL.P33 | Fielder on or over the pitch | 1980-2019: NOBALL.C06 | Rule 2 -> C06. |
| NOBALL.P34 | Fielder intercepting a delivery | 2017-2019: NOBALL.C06 | Rule 2 -> C06. |
| NOBALL.P35 | Short-pitched bowling called no-ball | 1980-2019: NOBALL.C07 | Rule 2 -> C07. |
| NOBALL.P36 | Ball bouncing over head height | 2000-2010: NOBALL.P35; 2017-2019: NOBALL.C07 | Rule 1 while it is part of the short-pitched sequence (2000-2010: child of P35); from 2017 an independent no-ball in Law 21.10 -> C07 (status `reparented` 2017). |
| NOBALL.P37 | Full-pitched (beamer) deliveries | 1980-2019: NOBALL.C07 | Rule 2 -> C07. |
| NOBALL.P38 | Guide: deliberate head-high full pitch | 1980-1992: NOBALL.P37 | Rule 4/1: guide defining the offence of P37 -> child of P37. |
| NOBALL.P39 | Deliberate beamer: immediate suspension | 2000-2019: NOBALL.P37 | Rule 1: aggravated case/penalty of P37 -> child of P37. |
| NOBALL.P40 | Ball bouncing repeatedly or rolling | 2000-2019: NOBALL.C08 | Rule 2 -> C08. |
| NOBALL.P41 | Ball pitching off the pitch | 2017-2019: NOBALL.C08 | Rule 2 -> C08. |
| NOBALL.P42 | Ball coming to rest in front of striker | 2000-2019: NOBALL.C08 | Rule 2 -> C08. |
| NOBALL.P43 | Call no-ball instantly upon delivery | 1835-1992: NOBALL.C09 | Rule 2 -> C09. |
| NOBALL.P44 | Signal: one arm extended horizontally | 1902-2019: NOBALL.C09 | Rule 2 -> C09. |
| NOBALL.P45 | Revoking the call | 1902-2019: NOBALL.C09 | Rule 2 -> C09. |
| NOBALL.P46 | No-ball overrides wide | 2000-2019: NOBALL.C09 | Rule 2 -> C09. |
| NOBALL.P47 | Ball not dead on the call | 1947-2019: NOBALL.C09 | Rule 2 -> C09. |
| NOBALL.P48 | Striker may hit a no-ball and keep the runs | 1806-2019: NOBALL.C10 | Rule 2 -> C10. |
| NOBALL.P49 | Runs count though ball caught off no-ball | 1908-1939: NOBALL.P48 | Rule 1: clarification of P48 -> child of P48. |
| NOBALL.P50 | One-run penalty | 1835-2019: NOBALL.C10 | Rule 2 -> C10. |
| NOBALL.P51 | Runs off the bat replace the penalty | 1902-1939: NOBALL.P50 | Rule 1: clarification of P50. |
| NOBALL.P52 | Penalty stands if a batsman is out | 1902-2019: NOBALL.P50 | Rule 1: qualification of P50. |
| NOBALL.P53 | Other runs from a no-ball scored as no-balls | 1884-2019: NOBALL.C10 | Rule 2 -> C10. |
| NOBALL.P54 | Byes and leg-byes scored off a no-ball | 2017-2019: NOBALL.P53 | Rule 1: from 2017 the bye Law changes how runs off a no-ball are scored -> child of P53. Before 2017 the bye Law only excluded no-balls (a definition elsewhere): recorded as `depends_on` links from P53, not as a provision (verifier T-3). |
| NOBALL.P55 | Leg-byes off a no-ball scored as no-ball extras | 2000-2010: NOBALL.P53 | Rule 1: clarification of P53 for leg-byes -> child of P53. |
| NOBALL.P56 | No-ball not counted in the over | 1884-2019: NOBALL | Rule 2/5: a consequence of the call that fits no concept with other provisions -> directly under the root (former single-child concept 'No-ball and the over', C11, removed). |
| NOBALL.P57 | Note: runs off no-ball, still not in over | 1902-1939: NOBALL.P56 | Rule 1: clarification of P56. |
| NOBALL.P58 | Bowler allowed another delivery | 1902-1939: NOBALL.P56 | Rule 1: consequence of P56. |
| NOBALL.P59 | No-balls charged to the bowler | 1835-2019: NOBALL.C12 | Rule 2 -> C12. |
| NOBALL.P60 | No-balls recorded on the score sheet | 1902-1939: NOBALL.C12 | Rule 2 -> C12. |
| NOBALL.P61 | Recommended scoring method for no-balls | 1939-1968: NOBALL.C12 | Rule 2 -> C12. |
| NOBALL.P62 | Call stands though struck or bowled | 1752-1755: NOBALL.P14 | Rule 1: in 1752/1755 it qualifies the call in the same sentence ('the umpire shall call no ball, though she be struck, or the player is bowled out') -> child of P14 (verifier T-1 accepted; this removed a single-child concept). |
| NOBALL.P63 | Out only run out (and listed Laws) | 1806-2019: NOBALL | Rule 5: the dismissal rule directly under the root; all other dismissal provisions are its exceptions/clarifications (rule 1), so the former concept 'Dismissals off a no-ball' (C13) only ever had this one child and was removed. |
| NOBALL.P64 | Not stumped off a no-ball | 1908-2019: NOBALL.P63 | Rule 1: clarification of P63. |
| NOBALL.P65 | Umpire decides stumping vs run out | 1908-1939: NOBALL.P64 | Rule 1: clarification of P64. |
| NOBALL.P66 | No run out by keeper off no-ball unless running | 1913-2019: NOBALL.P63 | Rule 1: exception to P63 (run out remains possible). |
| NOBALL.P67 | Striker may guard wicket off a no-ball | 2019: NOBALL.P63 | Rule 1: clarification of P63. |
| NOBALL.P68 | Obstructing a catch off a no-ball | 2019: NOBALL.P63 | Rule 1: clarification of P63. |
| NOBALL.P69 | Guide: what is a fast short-pitched ball | 1980-1992: NOBALL.P35 | Rule 4/1: guide defining the offence of P35 (parallel to P38) -> child of P35. |
| NOBALL.P70 | Definition of waist height | 2019: NOBALL.C07 | Rule 4: definition used by P37 -> child of C07; `depends_on` link from P37. |

## Single-child (unary) concepts and branching statistics

Rule 5 allows a concept with one provision when it gains more later or had more before; the remaining unary concept-editions are all of that kind
(C02 Feet before 1980, C03 Mode 1902-1992, C04 Throw before delivery 1884-1932 and 2000-2019, C12 Recording 1835-1857 and 2000-2019,
C09 Call 1835-1900, C10 Runs 1806-1830, C01 Arm 1806-1809 and 1830). Two concepts that were unary in every edition (C11 'No-ball and the over',
C13 'Dismissals off a no-ball') were removed; their provisions now sit directly under the root.

Because unary concepts reflect the scaffold, not the Laws, report branching both ways (all 44 editions pooled, check_aspect.py metrics after this revision):

| Children per internal node | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| As built | 285 | 104 | 59 | 27 | 2 | 14 | 5 | 18 | 5 |
| Unary concept nodes contracted (child attached to the grandparent) | 172 | 104 | 59 | 27 | 2 | 14 | 5 | 18 | 5 |

The remaining 172 branching-1 nodes are provisions with one qualification below them (e.g. the call below the foot rule), which is content, not scaffold.

## Editions to flag or exclude from pooled statistics

| Dataset edition | Problem | Effect on this tree | Recommendation |
|---|---|---|---|
| 1806 | J. Bailey's undated printing, c.1809-11 in content, i.e. later than the dataset's 1809 | P01 (underhand), P48 (may play at a no-ball), P63 (out only run out) 'appear' in 1806, 'disappear' in 1809 and 're-appear' in 1816: an add/remove/re-add cycle produced by edition order (rows note EDITION_ARTEFACT_1806_1809) | Flag 1806 and 1809; drop the 1809 removes and 1816 re-adds from change counts; true first appearance 1809-11 (Rait Kerr serials 54-55 'Before 1811') |
| 1809 | Baxter's Lewes booklet (unreliable, Rait Kerr) | as above | Flag |
| 1830 | Unofficial booklet repeating 1819/1820 wording, page missing | P02, P03 removed and P01 'modified' in 1830, then back in 1835 | Exclude 1830 from change counts (artefact rows say so) |
| 1828 | Reprint stopping before the 19 May 1828 no-ball Law (Rait Kerr serial 70) | the simplified 1828 no-ball Law is not captured | Flag |
| 1835 | The 1835 Code as amended to c.1845 | P03 'so closely infringe' clause is 1845 (serial 90); P59 bowler names is c.1844 (Denison); P50 penalty is 1829 | Treat as 'c.1845', not 1835, in any dating |
| 1857 | Toronto reprint (Rowsell) printed before May 1858, pages filled from 1835 | the 1858 reinforcement (serial 97) is not captured; 1857 = 1835/45 text | Flag; no independent evidence for 1857 |
| 1884 | Pile printing (numbering 48/49 instead of 48A/48B) | location labels only | none |
| 1968 | still prints the back-foot law although the front-foot law was in the 1970 4th edition (S10) | front-foot rule first shows in 1980 | Edition lag noted in rows |
| 1902-1932 | Instruction sections unsegmented in the event pipeline | P05, P09, P44 have no event ids | none (tree covers them) |

## Label events not cited in changes.csv (verifier V-1)

- 1911_1913_E002 ('either Umpires' -> 'either Umpire'): a misprint correction; P03 is 'unchanged' in 1913, so no change row.
- 1932_1939_E023 and 1932_1939_E045: '(Revised ...)' date tags and quote marks only; P66/P04 unchanged.
- 1962_1968_E008 (Law 26 Notes reordered): not confirmed - in both processed texts Note 2 (mode of delivery) already precedes Note 3; looks like a segmentation artefact.
- 1939_1947_E072 now cited (P61 1947, wording); 2017_2019_E001 cited (new P70 waist definition); 2010_2017_E026 recorded as a link from P50.

## Verifier points not adopted

- T-2: P03 keeps one parent (P02); the dependence on P01 is a link (a tree cannot hold two parents).
- E-7 in part: the Wikipedia revision 1387739919 (local copy `S52-01_wikipedia_No-ball_rev1387739919.txt`) does contain dated '2000s' History paragraphs for the 2000/2017 changes; the rows were nevertheless downgraded to 'inferred' because the page states the rule change, not its effect in play.
- P-3 (1939 'ball slips from his hand' notes): out of scope (no no-ball call; the umpire lets the bowler bowl again and the ball does not count); recorded as a link from P45.
