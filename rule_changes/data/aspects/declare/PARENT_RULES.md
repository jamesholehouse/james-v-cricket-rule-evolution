# Declaration and forfeiture tree: parent rules

These rules decide each provision's parent so that the tree can be rebuilt the same way. They apply the general policy in
`rule_changes/ASPECT_TREES_SPEC.md`: a qualification, proviso or consequence of a provision is its child; otherwise a
provision sits under the most specific concept. The aspect exists from the dataset's 1890 edition (Law 54, 1 May 1889) to
2019: 27 editions. No edition before 1890 mentions declaring, closing or forfeiting an innings (checked in processed and
raw texts from 1752 to 1884). The Law is headed 'Declarations' from 1939, 'Declaration and forfeiture' from 2000, and its
wording changes from 'declare the innings at an end' to 'declare an innings closed' in 1947.

## Concepts (children of the root DECLARE)
- **C01 Time of declaration**: when in a match a declaration may be made. The figures depend on match length until 1957,
  then it is 'at any time' (the 1980 Code's own heading is 'Time of Declaration').
- **C02 Who declares and notification**: who holds the right (the in-side, later the batting captain) and how a decision is
  communicated (from 2000).
- **C03 Start delayed or days lost**: Law 55 (1914-1939) and Law 16 (1947-1952) apply the declaration rule of a shorter match.
- **C04 Status of a declared innings**: what a declared innings counts as (1902-1939 Notes; 2000 on, completed innings).
- **C05 Forfeiture of an innings**: from the 1968 Note.
- **C06 Late declarations: rolling and interval time**: the opponents' rolling and the 10 minutes between innings when a
  side declares (later also forfeits) during or just before a break.

## Provisions
| Node | Parent | Reason |
|---|---|---|
| P01 last day of a match (1890-1900) | C01 | Timing rule. |
| P02 three-day / 3+ day match (1902-1952) | C01 | Timing figure by match length (one node per match length, as the follow-on margins). |
| P03 two-day match (1902-1952) | C01 | Timing figure by match length. |
| P04 first-day cut-off 1h40 (1906-1952) | P03 | A proviso ('but such declaration may not be made ...') on the two-day clause (rule 1). |
| P05 one-day match at any time (1890-1952) | C01 | Timing figure by match length, printed inside the declaration Law throughout. |
| P06 any time during the match / innings (1962-2019) | C01 | Single timing rule from 1957. |
| P07 only when the ball is dead (2000-2019) | P06 | A qualification of the time rule (rule 1). |
| P08 holder of the right (1890-2019) | C02 | 'the in-side' / 'the Captain of the batting side'. Quoted as a separate fragment of the same sentence as the timing clauses. |
| P09 notification (2000-2019) | C02 | Covers declaration and forfeiture alike, so it goes under the concept, not under P06 or P18. |
| P10 decision cannot be changed (2017-2019) | P09 | Qualifies the notification (rule 1), as FOLLOWON.P10. |
| P11, P12, P13 Law 55 cases (1914-1939) | C03 | Case-by-case lost-day rules. |
| P14 general delayed-start rule (1947-1952) | C03 | |
| P15 first-innings declaration keeps the second innings (1902-1939) | C04 | Clarifies what a declaration does. |
| P16 declared innings counts as completed (1902-1939; 2000-2019) | C04 | One node for the 1902 Note, the 2000-2017 completed-innings item (Law 12.3(c)/13.3.3) and the 2019 Law 15.1 sentence. Status 'new' in 2000 = re-appearance. |
| P17 win stated in runs, not wickets (1902-1939) | P16 | Consequence of P16 in the same Note (rule 1). |
| P18 right to forfeit (1968-2019) | C05 | Second innings 1968-1992, either innings from 2000. |
| P19 forfeit only before the innings starts (2010-2019) | P18 | Qualification (rule 1). |
| P20 forfeited innings counts as completed (2000-2019) | P18 | Consequence of forfeiting (rule 1). It is not under C04 because that concept is about declared innings. |
| P21 forfeit notified in time for 7 minutes' rolling (1968-1992) | P18 | Condition on the forfeiture (rule 1). |
| P22 10-minute interval after a forfeiture (1968-1992) | P18 | Consequence (rule 1). |
| P23 luncheon-interval declaration (1902-1968) | C06 | Instruction / Note / Law 10 Note. |
| P24 morning declaration before play (1902-1968) | C06 | As P23. |
| P25 general late-declaration rolling rule (1980-2010) | C06 | Merges P23 and P24 in 1980. |
| P26 declaration during an interruption (2000-2019) | C06 | Law 15.4(b) / 11.3.2. |
| P27 under 10 minutes of interruption left (2017-2019) | P26 | Qualification added to P26's clause (rule 1). |
| P28 declaration during an interval (2000-2019) | C06 | Law 15.4(c) / 11.3.3. |
| P29 under 10 minutes of interval left (2017-2019) | P28 | Qualification (rule 1). |

## Judgement calls that affect the branching structure
1. **One printed sentence gives several provisions.** Law 54 (1890-1939) and Law 15 (1947-1952) are each one sentence,
   but each match-length clause (P01/P02/P03/P05) and the holder of the right (P08) are separate provisions. This lets
   the 1900, 1906, 1910, 1927 and 1947 changes be followed one at a time. C01's fan-out (3 to 4 children 1902-1952) therefore
   grows with the number of match lengths named, not with new kinds of rule. P02-P05 merge into P06 in 1962 (1957 change).
2. **Rolling and interval consequences are in scope** (C06): the Laws attach them to declaring or forfeiting, even though
   they are printed in the umpires' instructions (1902-1923), the declaration Notes (1932-1939), the rolling Law (1947-2010)
   or the intervals Law (2000-2019). The 1980 Law 10.1 rule is a new node (P25) formed by merging P23 and P24, because
   it generalises both. The 1947 single Note with (a)/(b) is kept as two nodes and quotes only each case, not the shared
   lead-in (the follow-on convention).
3. **Parallel restatements are links, not nodes**: Law 21.1 'A forfeited innings is to count as a completed innings'
   (2000-2008), Law 12.3(d)/13.3.4 'the captain forfeits the innings', Law 3.12 'See Law 14.2', and the 2000-2010 pointers
   'Law 10.1(e) ... shall apply' in Laws 14.3 and 15.4 are in links.csv. For a declared innings the Law 12.3(c)/13.3.3
   item *is* the node (P16), because before 2019 it was the only place the rule was stated.
4. **Forfeiture is a separate concept (C05)**, not a child of the declaration timing rule. Its notification (P21) and
   interval (P22) rules are children of P18 until 2000. From 2000 notification is a shared rule (P09 under C02), and P21/P22
   are recorded as removed rather than re-parented, because the 2000 text changes them (no rolling-time notice, no own
   interval rule).
5. **Lost-day rules (C03)** are modelled as in the follow-on tree, from the declaration side. The same Law 55/16 sentences
   are FOLLOWON.P12-P15 (links.csv 'interacts'). From 1962 Law 16 names only the follow-on, so C03 ends in 1952. The
   1968_1980_E012 label still mentions 'declaration rules', but by then the Law no longer applied to declarations.
6. **Status conventions**: 'modified' only when the reading changes. Pure renumbering (1980, 2017), Note -> Law (1980
   forfeiture) are 'moved'. The 1920 re-layout of the umpires' section is NOT a move (H5 review: the raw OCR keeps a
   margin side-heading 'Declaring. See Law 54.' in the same Instructions to Umpires section; 1920 P23/P24 'unchanged'). 1947 P23/P24 are 'modified' (reworded
   consequence plus move to Law 10). 2019 P16 is 'moved' (the sentence added to Law 15.1 restates the existing Law 13.3.3).
   2010 P20 is 'moved' because its restatement in Law 21.1 was replaced by a cross-reference.
7. **Single-child concepts**: C02 has only P08 from 1890 to 1992. C03 has only P14 in 1947-1952. C04 has only P16 in 2000-2019.
   Rule 5 allows this because each had or will have more. Branching statistics should also be computed with unary
   concepts contracted.

## Editions to flag or exclude from pooled statistics (this aspect)
- **1890** (pocket reprint): its Law 54 follows the wording of the 1889 proposal ('may declare their innings at any end',
  misprinting 'an end'), not the official 'shall be empowered to declare the innings at an end' (ACS S35-02). The content
  (last day; one-day at any time) is right, so the tree is usable but the wording is not the official text.
- **1900** (Wright & Co. pamphlet): prints the 1889 Law (as '1.-' after Law 53) and omits the official 2 May 1900
  revision (three-day matches from lunch on the second day; S36-02). The 1900 tree describes what was printed, not the Laws
  in force. Exclude it.
- **1902-1923 instructions**: P23/P24 come from the unsegmented 'Instructions to Umpires' section (no change events). They
  were found by direct search of the processed texts and checked against the raw OCR.
- **1968**: the forfeiture Note is printed in the 4th edition of 1 June 1968, while ACS dates it 'late 1968 or early 1969'.
  The tree follows the printed text.
- Edition lag (not unreliable printings): 1900 revision first shows in 1902; 1927 (match of three days or more) and 1931
  (seven minutes' rolling) first show in 1932; 1957 (any time) first shows in 1962. The 1955/56 two-day Note (ACS S08) falls between
  editions and is not in the tree.
